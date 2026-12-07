// Dia chi goc cua backend Flask
const API_BASE_URL = "http://127.0.0.1:5000";

/**
 * Goi API toi backend va tra ve ket qua thong nhat:
 * { ok: boolean, status: number, data: object }
 */
async function apiRequest(endpoint, method = "GET", body = null) {
  const options = {
    method,
    headers: {
      "Content-Type": "application/json",
    },
    // Bat buoc de trinh duyet gui kem cookie session cua Flask
    credentials: "include",
  };

  if (body !== null) {
    options.body = JSON.stringify(body);
  }

  try {
    const response = await fetch(`${API_BASE_URL}${endpoint}`, options);

    let data = {};
    try {
      data = await response.json(); 
    } catch (_) {
      data = {};
    }

    return {
      ok: response.ok,
      status: response.status,
      data,
    };
  } catch (err) {
    return {
      ok: false,
      status: 0,
      data: { error: "Khong the ket noi den server Flask." },
    };
  }
}
