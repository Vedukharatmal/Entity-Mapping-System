# Entity Mapping System API

## Overview

This project implements a backend system to manage relationships between Vendors, Products, Courses, and Certifications.

The system is designed using Django and Django REST Framework with mapping tables to handle many-to-many relationships and additional metadata.

---

## Tech Stack

- Python
- Django
- Django REST Framework
- PostgreSQL
- Swagger (drf-yasg)

---

## System Architecture

Vendor
↓
VendorProductMapping
↓
Product
↓
ProductCourseMapping
↓
Course
↓
CourseCertificationMapping
↓
Certification

---

## Features

- CRUD APIs for all entities
- Mapping tables for relational data
- Filtering APIs for hierarchical navigation
- Validation rules to prevent duplicate mappings
- Swagger API documentation
- Modular Django app structure

---

## API Endpoints

### Vendors
GET /api/vendors/
POST /api/vendors/
GET /api/vendor/{id}/
PUT /api/vendor/{id}/
DELETE /api/vendor/{id}/

### Products
GET /api/products/
GET /api/products/?vendor_id=1

### Courses
GET /api/courses/
GET /api/courses/?product_id=1

### Certifications
GET /api/certifications/
GET /api/certifications/?course_id=1

---

## Mapping APIs

VendorProductMapping  
ProductCourseMapping  
CourseCertificationMapping  

Each mapping supports full CRUD operations.

---

## API Documentation

Swagger UI:

Redoc:

---

## Installation

Clone repository

Create virtual environment

Activate environment

Install dependencies

Run migrations

Start server

---

## Author

Vedant Kharatmal