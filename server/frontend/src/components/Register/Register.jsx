import React, { useState } from 'react';

import "./Register.css";
import person_icon from '../assets/person.png';

const Register = () => {

  const [userName, setUserName] = useState("");
  const [firstName, setFirstName] = useState("");
  const [lastName, setLastName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  let register_url = window.location.origin + "/djangoapp/register";

  const register = async (e) => {
    e.preventDefault();

    const res = await fetch(register_url, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        userName: userName,
        firstName: firstName,
        lastName: lastName,
        email: email,
        password: password,
      }),
    });

    const json = await res.json();
    if (json.status === 200) {
      sessionStorage.setItem('username', json.userName);
      sessionStorage.setItem('firstname', json.firstName || "");
      sessionStorage.setItem('lastname', json.lastName || "");
      window.location.href = "/";
    } else {
      alert(json.message || "The user could not be registered.");
    }
  };

  return (
    <div className="register_container">
      <div className="header">
        <img src={person_icon} className="img_icon" alt="Register" />
        Register
      </div>
      <form className="inputs" onSubmit={register}>
        <div className="input">
          <span className="input_field">Username </span>
          <input type="text" name="username" placeholder="Username" className="input_field" onChange={(e) => setUserName(e.target.value)} />
        </div>
        <div className="input">
          <span className="input_field">First Name </span>
          <input type="text" name="firstname" placeholder="First Name" className="input_field" onChange={(e) => setFirstName(e.target.value)} />
        </div>
        <div className="input">
          <span className="input_field">Last Name </span>
          <input type="text" name="lastname" placeholder="Last Name" className="input_field" onChange={(e) => setLastName(e.target.value)} />
        </div>
        <div className="input">
          <span className="input_field">Email </span>
          <input type="email" name="email" placeholder="Email" className="input_field" onChange={(e) => setEmail(e.target.value)} />
        </div>
        <div className="input">
          <span className="input_field">Password </span>
          <input type="password" name="psw" placeholder="Password" className="input_field" onChange={(e) => setPassword(e.target.value)} />
        </div>
        <div className="submit_panel">
          <input className="submit" type="submit" value="Register" />
        </div>
      </form>
    </div>
  );
};

export default Register;
