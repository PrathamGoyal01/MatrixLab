
const API = "http://127.0.0.1:8000";

const category = document.getElementById("category");
const operation = document.getElementById("operation");
const parameters = document.getElementById("parameters");
const matrixContainer = document.getElementById("matrix-container");
const calculateButton = document.getElementById("calculate");
const clearButton = document.getElementById("clear-result");
const result = document.getElementById("result");

const workspacePage = document.getElementById("workspace-page");
const overviewPage = document.getElementById("overview-page");
const pageTitle = document.getElementById("page-title");
const breadcrumb = document.getElementById("breadcrumb-current");

const operations = {
    arithmetic: {
        add: "Addition",
        subtract: "Subtraction",
        multiply: "Matrix Multiplication",
        scalar_multiply: "Scalar Multiplication",
        kronecker: "Kronecker Product"
    },
    properties: {
        rank: "Rank",
        determinant: "Determinant",
        inverse: "Inverse",
        trace: "Trace",
        transpose: "Transpose",
        adjoint: "Adjoint",
        symmetric: "Symmetric",
        skew_symmetric: "Skew Symmetric",
        identity: "Identity",
        diagonal: "Diagonal",
        upper_triangular: "Upper Triangular",
        lower_triangular: "Lower Triangular",
        orthogonal: "Orthogonal",
        frobenius_norm: "Frobenius Norm",
        one_norm: "One Norm",
        infinity_norm: "Infinity Norm"
    },
    rref: {
        rref: "Reduced Row Echelon Form"
    },
    decompositions: {
        lu: "LU Decomposition",
        qr: "QR Decomposition",
        svd: "Singular Value Decomposition"
    },
    eigen: {
        symmetric_eigen: "Symmetric Eigenvalues",
        general_eigen: "General Eigenvalues",
        characteristic_polynomial: "Characteristic Polynomial",
        eigenspace: "Eigenspace",
        eigenvector_check: "Verify Eigenvector",
        diagonalize_symmetric: "Diagonalize Symmetric Matrix"
    },
    subspaces: {
        null_space: "Null Space",
        column_space: "Column Space",
        orthogonal_complement: "Orthogonal Complement",
        gram_schmidt: "Gram-Schmidt"
    },
    projections: {
        projection: "Projection onto Basis",
        orthogonal_projection: "Orthogonal Projection"
    },
    transformations: {
        reflection: "Reflection",
        rotation: "Rotation",
        horizontal_concat: "Horizontal Concatenation",
        vertical_concat: "Vertical Concatenation",
        submatrix: "Extract Submatrix",
        partition: "Partition Matrix",
        minor: "Minor",
        cofactor: "Cofactor Matrix"
    }
};

const binaryOperations = [
    "add",
    "subtract",
    "multiply",
    "kronecker",
    "horizontal_concat",
    "vertical_concat"
];

const noMatrixOperations = [
    "projection",
    "orthogonal_projection",
    "gram_schmidt",
    "orthogonal_complement"
];

const parameterDefinitions = {
    scalar_multiply: [
        { name: "scalar", label: "Scalar", type: "number" }
    ],
    eigenspace: [
        { name: "eigenvalue", label: "Eigenvalue", type: "number" }
    ],
    eigenvector_check: [
        { name: "vector", label: "Vector (comma separated)", type: "text" },
        { name: "eigenvalue", label: "Eigenvalue", type: "number" }
    ],
    orthogonal_complement: [
        { name: "vectors", label: "Vectors (separate rows with semicolons)", type: "text" },
        { name: "dimension", label: "Dimension", type: "number" }
    ],
    gram_schmidt: [
        { name: "vectors", label: "Vectors (separate rows with semicolons)", type: "text" }
    ],
    projection: [
        { name: "vector", label: "Vector (comma separated)", type: "text" },
        { name: "basis", label: "Basis vectors (separate rows with semicolons)", type: "text" }
    ],
    orthogonal_projection: [
        { name: "vector", label: "Vector (comma separated)", type: "text" },
        { name: "basis", label: "Basis vectors (separate rows with semicolons)", type: "text" }
    ],
    reflection: [
        { name: "axis", label: "Axis (x, y, or origin)", type: "text" }
    ],
    rotation: [
        { name: "angle", label: "Angle in radians", type: "number" }
    ],
    minor: [
        { name: "row", label: "Row to remove (0-based)", type: "number" },
        { name: "col", label: "Column to remove (0-based)", type: "number" }
    ],
    partition: [
        { name: "row_split", label: "Row split", type: "number" },
        { name: "col_split", label: "Column split", type: "number" }
    ],
    submatrix: [
        { name: "row_start", label: "Starting row (0-based)", type: "number" },
        { name: "row_end", label: "Ending row (exclusive)", type: "number" },
        { name: "col_start", label: "Starting column (0-based)", type: "number" },
        { name: "col_end", label: "Ending column (exclusive)", type: "number" }
    ]
};

function showResultPlaceholder(message) {
    result.className = "result-area";
    result.innerHTML = `
        <div class="result-placeholder">
            <span>∑</span>
            <p>${message}</p>
        </div>
    `;
}

function showPage(page) {
    const isWorkspace = page === "workspace";

    workspacePage.classList.toggle("hidden", !isWorkspace);
    overviewPage.classList.toggle("hidden", isWorkspace);

    pageTitle.textContent = isWorkspace ? "Matrix Workspace" : "Overview";
    breadcrumb.textContent = isWorkspace ? "Workspace" : "Overview";

    document.querySelectorAll(".nav-item").forEach(button => {
        button.classList.toggle(
            "active",
            button.dataset.page === page
        );
    });
}

function createMatrixCard(name) {
    const card = document.createElement("div");
    card.className = "matrix-card";

    card.innerHTML = `
        <h3>Matrix ${name}</h3>

        <div class="matrix-settings">
            <label>Rows
                <input type="number" class="rows" min="1" max="15" value="2">
            </label>

            <label>Columns
                <input type="number" class="cols" min="1" max="15" value="2">
            </label>

            <button type="button" class="update-matrix">Update</button>
        </div>

        <div class="matrix-actions">
            <button type="button" class="clear-matrix secondary-button">Clear</button>
            <button type="button" class="zero-matrix secondary-button">Zeros</button>
            <button type="button" class="identity-matrix secondary-button">Identity</button>
        </div>

        <div class="matrix-grid"></div>
    `;

    card.querySelector(".update-matrix").addEventListener("click", () => {
        renderMatrixInputs(card);
    });

    card.querySelector(".clear-matrix").addEventListener("click", () => {
        card.querySelectorAll(".matrix-value").forEach(input => {
            input.value = "";
        });
    });

    card.querySelector(".zero-matrix").addEventListener("click", () => {
        card.querySelectorAll(".matrix-value").forEach(input => {
            input.value = "0";
        });
    });

    card.querySelector(".identity-matrix").addEventListener("click", () => {
        const rows = Number(card.querySelector(".rows").value);
        const cols = Number(card.querySelector(".cols").value);
        const inputs = [...card.querySelectorAll(".matrix-value")];

        if (rows !== cols) {
            alert("Identity matrix requires equal rows and columns.");
            return;
        }

        if (inputs.length !== rows * cols) {
            alert("Update the matrix dimensions first.");
            return;
        }

        inputs.forEach((input, index) => {
            const row = Math.floor(index / cols);
            const col = index % cols;
            input.value = row === col ? "1" : "0";
        });
    });

    renderMatrixInputs(card);
    return card;
}

function renderMatrixInputs(card) {
    const rowsInput = card.querySelector(".rows");
    const colsInput = card.querySelector(".cols");

    const rows = Math.min(15, Math.max(1, Number(rowsInput.value) || 1));
    const cols = Math.min(15, Math.max(1, Number(colsInput.value) || 1));

    const oldRows = Number(card.dataset.rows || 0);
    const oldCols = Number(card.dataset.cols || 0);
    const oldValues = [...card.querySelectorAll(".matrix-value")].map(input => input.value);

    rowsInput.value = rows;
    colsInput.value = cols;

    const grid = card.querySelector(".matrix-grid");
    grid.innerHTML = "";
    grid.style.gridTemplateColumns = `repeat(${cols}, minmax(0, 1fr))`;

    for (let i = 0; i < rows; i++) {
        for (let j = 0; j < cols; j++) {
            const input = document.createElement("input");

            input.type = "number";
            input.step = "any";
            input.className = "matrix-value";
            input.placeholder = "0";

            if (i < oldRows && j < oldCols) {
                input.value = oldValues[i * oldCols + j];
            } else {
                input.value = "0";
            }

            grid.appendChild(input);
        }
    }

    card.dataset.rows = rows;
    card.dataset.cols = cols;
}

function readMatrix(card) {
    const rows = Number(card.querySelector(".rows").value);
    const cols = Number(card.querySelector(".cols").value);
    const inputs = [...card.querySelectorAll(".matrix-value")];

    if (inputs.length !== rows * cols) {
        throw new Error("Update the matrix dimensions first.");
    }

    const values = inputs.map(input => {
        if (input.value.trim() === "") {
            throw new Error("Fill in every matrix entry.");
        }

        const value = Number(input.value);

        if (!Number.isFinite(value)) {
            throw new Error("Enter valid matrix values.");
        }

        return value;
    });

    return Array.from(
        { length: rows },
        (_, i) => values.slice(i * cols, (i + 1) * cols)
    );
}

function parseVector(value) {
    const parts = value.split(",");

    if (parts.some(part => part.trim() === "")) {
        throw new Error("Enter a valid vector.");
    }

    const vector = parts.map(part => Number(part.trim()));

    if (vector.some(value => !Number.isFinite(value))) {
        throw new Error("Enter a valid vector.");
    }

    return vector;
}

function parseVectors(value) {
    const rows = value.split(";");

    if (rows.some(row => row.trim() === "")) {
        throw new Error("Enter valid vectors separated by semicolons.");
    }

    const vectors = rows.map(row => parseVector(row.trim()));

    if (vectors.some(vector => vector.length !== vectors[0].length)) {
        throw new Error("All vectors must have the same dimension.");
    }

    return vectors;
}

function renderParameters() {
    parameters.innerHTML = "";

    const definitions = parameterDefinitions[operation.value] || [];

    definitions.forEach(definition => {
        const label = document.createElement("label");
        label.textContent = definition.label;

        const input = document.createElement("input");
        input.type = definition.type;
        input.id = `param-${definition.name}`;

        if (definition.type === "number") {
            input.step = "any";
        }

        label.appendChild(input);
        parameters.appendChild(label);
    });
}

function renderMatrices() {
    matrixContainer.innerHTML = "";

    if (!operation.value || noMatrixOperations.includes(operation.value)) {
        return;
    }

    const names = binaryOperations.includes(operation.value)
        ? ["A", "B"]
        : ["A"];

    names.forEach(name => {
        matrixContainer.appendChild(createMatrixCard(name));
    });
}

function formatValue(value) {
    if (typeof value === "number") {
        return Number(value.toFixed(6)).toString();
    }

    if (value === null || value === undefined) {
        return String(value);
    }

    if (
        typeof value === "object" &&
        "real" in value &&
        "imaginary" in value
    ) {
        const real = formatValue(value.real);
        const imaginary = formatValue(Math.abs(value.imaginary));
        const sign = value.imaginary < 0 ? "-" : "+";

        return `${real} ${sign} ${imaginary}i`;
    }

    return String(value);
}

function renderResult(value, parent) {
    if (Array.isArray(value)) {
        if (value.length === 0) {
            parent.textContent = "Empty result";
            return;
        }

        if (Array.isArray(value[0])) {
            const table = document.createElement("table");
            table.className = "result-matrix";

            value.forEach(row => {
                const tr = document.createElement("tr");

                row.forEach(item => {
                    const td = document.createElement("td");
                    td.textContent = formatValue(item);
                    tr.appendChild(td);
                });

                table.appendChild(tr);
            });

            parent.appendChild(table);
            return;
        }

        const vector = document.createElement("div");
        vector.className = "result-vector";

        value.forEach(item => {
            const cell = document.createElement("span");
            cell.className = "vector-value";
            cell.textContent = formatValue(item);
            vector.appendChild(cell);
        });

        parent.appendChild(vector);
        return;
    }

    if (value !== null && typeof value === "object") {
        Object.entries(value).forEach(([key, item]) => {
            const section = document.createElement("div");
            section.className = "result-item";

            const heading = document.createElement("h3");
            heading.textContent = key.replaceAll("_", " ");

            section.appendChild(heading);
            renderResult(item, section);
            parent.appendChild(section);
        });

        return;
    }

    const paragraph = document.createElement("p");
    paragraph.className = "result-scalar";
    paragraph.textContent = formatValue(value);
    parent.appendChild(paragraph);
}

function getRequestData() {
    const selected = operation.value;
    const cards = [...matrixContainer.querySelectorAll(".matrix-card")];

    const data = {
        operation: selected
    };

    if (!noMatrixOperations.includes(selected)) {
        data.A = readMatrix(cards[0]);
    }

    if (binaryOperations.includes(selected)) {
        data.B = readMatrix(cards[1]);
    }

    const definitions = parameterDefinitions[selected] || [];

    definitions.forEach(definition => {
        const input = document.getElementById(`param-${definition.name}`);

        if (!input || input.value.trim() === "") {
            throw new Error(`Enter ${definition.label}.`);
        }

        if (definition.name === "vector") {
            data.vector = parseVector(input.value);
        } else if (
            definition.name === "basis" ||
            definition.name === "vectors"
        ) {
            data[definition.name] = parseVectors(input.value);
        } else if (definition.type === "number") {
            data[definition.name] = Number(input.value);
        } else {
            data[definition.name] = input.value.trim();
        }
    });

    return data;
}

function selectCategory(value) {
    category.value = value;
    category.dispatchEvent(new Event("change"));
    showPage("workspace");
}

category.addEventListener("change", () => {
    operation.innerHTML = '<option value="">Select operation</option>';

    const selected = operations[category.value];

    operation.disabled = !selected;
    calculateButton.disabled = true;
    matrixContainer.innerHTML = `
        <div class="empty-state">
            <div class="empty-icon">▦</div>
            <p>Select an operation to create your matrix.</p>
        </div>
    `;
    parameters.innerHTML = "";

    if (!selected) {
        showResultPlaceholder("Your calculation result will appear here.");
        return;
    }

    Object.entries(selected).forEach(([value, label]) => {
        const option = document.createElement("option");
        option.value = value;
        option.textContent = label;
        operation.appendChild(option);
    });

    showResultPlaceholder("Select an operation to begin.");
});

operation.addEventListener("change", () => {
    calculateButton.disabled = !operation.value;

    renderParameters();
    renderMatrices();

    showResultPlaceholder("Enter your values and click Calculate.");
});

document.querySelectorAll(".category-link").forEach(button => {
    button.addEventListener("click", () => {
        selectCategory(button.dataset.category);
    });
});

document.querySelectorAll(".nav-item[data-page]").forEach(button => {
    button.addEventListener("click", () => {
        showPage(button.dataset.page);
    });
});

document.getElementById("open-workspace").addEventListener("click", () => {
    showPage("workspace");
});

clearButton.addEventListener("click", () => {
    showResultPlaceholder("Your calculation result will appear here.");
});

calculateButton.addEventListener("click", async () => {
    try {
        const data = getRequestData();
        const selectedCategory = category.value;

        const endpoint = selectedCategory === "rref"
            ? "/rref"
            : `/${selectedCategory}`;

        result.className = "result-area";
        result.textContent = "Calculating...";

        const response = await fetch(API + endpoint, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const output = await response.json();

        if (!response.ok) {
            throw new Error(output.detail || "Calculation failed.");
        }

        result.innerHTML = "";
        renderResult(output.result, result);

    } catch (error) {
        result.className = "result-area error";
        result.textContent = error.message;
    }
});

showPage("workspace");
showResultPlaceholder("Your calculation result will appear here.");
