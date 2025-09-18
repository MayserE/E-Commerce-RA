CREATE
EXTENSION IF NOT EXISTS "uuid-ossp";


CREATE TABLE permissions
(
    id          UUID         NOT NULL DEFAULT uuid_generate_v4(),
    code        VARCHAR(128) NOT NULL UNIQUE,
    description VARCHAR(128) NOT NULL,
    PRIMARY KEY (id)
);

CREATE TABLE roles
(
    id         UUID         NOT NULL DEFAULT uuid_generate_v4(),
    created_at TIMESTAMP    NOT NULL,
    updated_at TIMESTAMP    NOT NULL,
    name       VARCHAR(128) NOT NULL,
    status     VARCHAR(128) NOT NULL,
    PRIMARY KEY (id)
);

CREATE TABLE role_permissions
(
    id            UUID      NOT NULL DEFAULT uuid_generate_v4(),
    role_id       UUID      NOT NULL,
    permission_id UUID      NOT NULL,
    created_at    TIMESTAMP NOT NULL,
    PRIMARY KEY (id),
    FOREIGN KEY (role_id) REFERENCES roles (id),
    FOREIGN KEY (permission_id) REFERENCES permissions (id)
);

CREATE TABLE users
(
    id           UUID         NOT NULL DEFAULT uuid_generate_v4(),
    role_id      UUID         NOT NULL,
    created_at   TIMESTAMP    NOT NULL,
    updated_at   TIMESTAMP    NOT NULL,
    email        VARCHAR(256) NOT NULL UNIQUE,
    password     TEXT         NOT NULL,
    status       VARCHAR(32)  NOT NULL,
    name         VARCHAR(128) NOT NULL,
    last_name    VARCHAR(128) NOT NULL,
    birthdate    DATE         NOT NULL,
    phone_number VARCHAR(32)  NOT NULL,
    PRIMARY KEY (id),
    FOREIGN KEY (role_id) REFERENCES roles (id)
);

CREATE TABLE branch_offices
(
    id         UUID         NOT NULL DEFAULT uuid_generate_v4(),
    created_at TIMESTAMP    NOT NULL,
    updated_at TIMESTAMP    NOT NULL,
    name       VARCHAR(128) NOT NULL,
    city       VARCHAR(128) NOT NULL,
    location   TEXT         NOT NULL,
    status     VARCHAR(32)  NOT NULL,
    PRIMARY KEY (id)
);

CREATE TABLE branch_office_users
(
    id               UUID        NOT NULL DEFAULT uuid_generate_v4(),
    user_id          UUID        NOT NULL,
    branch_office_id UUID        NOT NULL,
    created_at       TIMESTAMP   NOT NULL,
    updated_at       TIMESTAMP   NOT NULL,
    is_manager       BOOLEAN     NOT NULL,
    status           VARCHAR(32) NOT NULL,
    PRIMARY KEY (id),
    FOREIGN KEY (user_id) REFERENCES users (id),
    FOREIGN KEY (branch_office_id) REFERENCES branch_offices (id)
);

CREATE TABLE categories
(
    id                 UUID         NOT NULL DEFAULT uuid_generate_v4(),
    parent_category_id UUID         NOT NULL,
    created_at         TIMESTAMP    NOT NULL,
    updated_at         TIMESTAMP    NOT NULL,
    name               VARCHAR(128) NOT NULL,
    image_url          TEXT,
    PRIMARY KEY (id),
    FOREIGN KEY (parent_category_id) REFERENCES categories (id)
);

CREATE TABLE products
(
    id          UUID           NOT NULL DEFAULT uuid_generate_v4(),
    category_id UUID           NOT NULL,
    created_at  TIMESTAMP      NOT NULL,
    updated_at  TIMESTAMP      NOT NULL,
    name        VARCHAR(128)   NOT NULL,
    detail      TEXT           NOT NULL,
    price       NUMERIC(10, 2) NOT NULL CHECK (price >= 0),
    PRIMARY KEY (id),
    FOREIGN KEY (category_id) REFERENCES categories (id)
);

CREATE TABLE product_images
(
    id         UUID      NOT NULL DEFAULT uuid_generate_v4(),
    product_id UUID      NOT NULL,
    created_at TIMESTAMP NOT NULL,
    url        TEXT      NOT NULL,
    PRIMARY KEY (id),
    FOREIGN KEY (product_id) REFERENCES products (id)
);

CREATE TABLE branch_office_products
(
    id               UUID      NOT NULL DEFAULT uuid_generate_v4(),
    branch_office_id UUID      NOT NULL,
    product_id       UUID      NOT NULL,
    created_at       TIMESTAMP NOT NULL,
    updated_at       TIMESTAMP NOT NULL,
    stock            INTEGER   NOT NULL CHECK (stock >= 0),
    PRIMARY KEY (id),
    FOREIGN KEY (branch_office_id) REFERENCES branch_offices (id),
    FOREIGN KEY (product_id) REFERENCES products (id)
);

CREATE TABLE shopping_carts
(
    id         UUID      NOT NULL DEFAULT uuid_generate_v4(),
    user_id    UUID      NOT NULL,
    created_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP NOT NULL,
    PRIMARY KEY (id),
    FOREIGN KEY (user_id) REFERENCES users (id)
);

CREATE TABLE shopping_cart_products
(
    id               UUID      NOT NULL DEFAULT uuid_generate_v4(),
    shopping_cart_id UUID      NOT NULL,
    product_id       UUID      NOT NULL,
    created_at       TIMESTAMP NOT NULL,
    updated_at       TIMESTAMP NOT NULL,
    quantity         INTEGER   NOT NULL CHECK (quantity >= 0),
    PRIMARY KEY (id),
    FOREIGN KEY (shopping_cart_id) REFERENCES shopping_carts (id),
    FOREIGN KEY (product_id) REFERENCES products (id)
);
