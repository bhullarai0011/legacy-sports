{% extends 'base.html' %}
{% block title %} – Coach Register{% endblock %}
{% block content %}
<div class="container py-5">
<div class="row justify-content-center">
<div class="col-lg-7">
<div class="card shadow-lg border-0">
  <div class="card-header ls-card-header-green text-white text-center py-3">
    <i class="bi bi-person-badge-fill me-2" style="font-size:1.5rem;"></i>
    <span class="fs-4 fw-bold">Coach Registration</span>
    <p class="mb-0 small opacity-75">Pending admin approval after submission</p>
  </div>
  <div class="card-body p-4">
    <form method="POST">
      <div class="row g-3">
        <div class="col-md-6">
          <label class="form-label fw-semibold">Full Name *</label>
          <input type="text" name="name" class="form-control" placeholder="Full name" required/>
        </div>
        <div class="col-md-6">
          <label class="form-label fw-semibold">Phone *</label>
          <input type="text" name="phone" class="form-control" placeholder="Phone number" required/>
        </div>
        <div class="col-12">
          <label class="form-label fw-semibold">Address</label>
          <input type="text" name="address" class="form-control" placeholder="Full address"/>
        </div>
        <div class="col-md-6">
          <label class="form-label fw-semibold">Email</label>
          <input type="email" name="email" class="form-control" placeholder="Email address"/>
        </div>
        <div class="col-md-6">
          <label class="form-label fw-semibold">School *</label>
          <select name="school_code" class="form-select" required>
            <option value="">-- Select School --</option>
            {% for s in schools %}
            <option value="{{ s.code }}">{{ s.name }} ({{ s.code }})</option>
            {% endfor %}
          </select>
        </div>
        <div class="col-md-6">
          <label class="form-label fw-semibold">Sport *</label>
          <select name="sport" class="form-select" required>
            <option value="">-- Select One Sport --</option>
            <option>Cricket</option>
            <option>Basketball</option>
            <option>Volleyball</option>
            <option>Football</option>
            <option>Swimming</option>
          </select>
          <div class="form-text">You can only coach one sport.</div>
        </div>
        <div class="col-md-6">
          <label class="form-label fw-semibold">Username *</label>
          <input type="text" name="username" class="form-control" placeholder="Choose username" required/>
        </div>
        <div class="col-md-6">
          <label class="form-label fw-semibold">Password *</label>
          <div class="input-group">
            <input type="password" name="password" id="pw1" class="form-control" placeholder="Create password" required/>
            <button class="btn btn-outline-secondary" type="button" onclick="togglePw('pw1',this)"><i class="bi bi-eye"></i></button>
          </div>
        </div>
        <div class="col-md-6">
          <label class="form-label fw-semibold">Confirm Password *</label>
          <div class="input-group">
            <input type="password" id="pw2" class="form-control" placeholder="Repeat password" required/>
            <button class="btn btn-outline-secondary" type="button" onclick="togglePw('pw2',this)"><i class="bi bi-eye"></i></button>
          </div>
        </div>
        <div class="col-12">
          <div class="alert alert-warning py-2 mb-0">
            <i class="bi bi-clock-history me-2"></i>
            Account status will be <strong>Pending</strong> until approved by Admin.
          </div>
        </div>
        <div class="col-12">
          <button type="submit" class="btn btn-info btn-lg w-100 fw-bold text-dark">
            <i class="bi bi-check-circle-fill me-2"></i>Register as Coach
          </button>
        </div>
      </div>
    </form>
  </div>
</div>
</div>
</div>
</div>
{% endblock %}
