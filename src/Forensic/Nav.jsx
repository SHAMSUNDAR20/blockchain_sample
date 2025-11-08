import axios from "axios";
import { NavLink, useNavigate } from "react-router-dom";

const Nav = () => {
  const nav=useNavigate();
  const role=JSON.parse(window.localStorage.getItem("data"))[6]
  console.log(role)
  return (
    <>
      <nav className="navbar navbar-expand-sm bg-light">
        <div className="container-fluid">
          <ul className="navbar-nav">
            {role==="admin"?<li className="nav-item">
              <NavLink className="nav-link" to="/viewdata">
                View File
              </NavLink>
            </li>:""}
            <li className="nav-item">
              <NavLink className="nav-link" to="/adddata">
                Upload Data
              </NavLink>
            </li>
            {role==="admin"?<li className="nav-item">
              <NavLink className="nav-link" to="/viewusers">
                View Users
              </NavLink>
            </li>:""}
            {role==="admin"? <li className="nav-item">
              {/* <NavLink className="nav-link" to="/viewtransactiondata">
                View Transaction history
              </NavLink> */}
            </li>:""}
            {role==="admin"?<li className="nav-item">
              <NavLink className="nav-link" to="/viewcase">
                View case
              </NavLink>
            </li>:""}
            {role==="user"?<li className="nav-item">
              <NavLink className="nav-link" to="/viewdatabyid">
                View File
              </NavLink> 
            </li>:""}
            <li className="nav-item">
              <a className="nav-link" style={{cursor: "pointer"}} onClick={()=>{
                  axios.post("http://localhost:5000/forenics/endofall").then((res) => {
                    nav("/")
              })
                
              }}>
                Logout
              </a>
            </li>
          </ul>
        </div>
      </nav>
    </>
  );
};

export default Nav;
