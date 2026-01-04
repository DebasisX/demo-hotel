import React from 'react';

const Location = () => {
  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-primary-600 text-white py-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h1 className="text-4xl font-bold mb-4">Our Location</h1>
          <p className="text-xl">Find us in the heart of the city</p>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-start">

          {/* Map */}
          <div className="bg-white rounded-lg shadow-lg overflow-hidden">
            <div className="h-96 w-full relative group cursor-pointer m-0 p-0">
              <a
                href="https://maps.app.goo.gl/o3PDXgR7HBezfn9v7"
                target="_blank"
                rel="noopener noreferrer"
                className="block w-full h-full m-0 p-0"
              >
                <iframe
                  src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3022.184132194576!2d-73.98819468459418!3d40.75889597932681!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x0%3A0x0!2zNDDCsDQ1JzMyLjAiTiA3M8KwNTknMTkuNSJX!5e0!3m2!1sen!2sus!4v1234567890123!5m2!1sen!2sus"
                  width="100%"
                  height="100%"
                  style={{ border: 0, pointerEvents: 'none', margin: 0, padding: 0, display: 'block' }}
                  allowFullScreen=""
                  loading="lazy"
                  referrerPolicy="no-referrer-when-downgrade"
                  title="Hotel Location"
                  className="w-full h-full m-0 p-0"
                ></iframe>
                <div className="absolute inset-0 bg-black/0 group-hover:bg-black/5 transition-all duration-300 flex items-center justify-center">
                  <div className="bg-white/95 backdrop-blur-sm px-6 py-3 rounded-lg shadow-xl transform group-hover:scale-105 transition-transform duration-300 flex items-center gap-3">
                    <svg className="w-6 h-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                    </svg>
                    <span className="text-primary-600 font-semibold">Click to open in Google Maps</span>
                    <svg className="w-5 h-5 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
                    </svg>
                  </div>
                </div>
              </a>
            </div>
          </div>

          {/* Location Information */}
          <div>
            <h2 className="text-3xl font-bold mb-6">Visit Us</h2>
            <div className="space-y-6">
              <div className="bg-white rounded-lg shadow-lg p-6">
                <h3 className="text-xl font-semibold mb-4">Address</h3>
                <p className="text-gray-600 mb-4">
                  123 Hotel Street<br />
                  Downtown District<br />
                  City, State 12345<br />
                  United States
                </p>
              </div>

              <div className="bg-white rounded-lg shadow-lg p-6">
                <h3 className="text-xl font-semibold mb-4">Getting Here</h3>
                <div className="space-y-4">
                  <div>
                    <h4 className="font-semibold mb-2">By Air</h4>
                    <p className="text-gray-600">
                      The nearest airport is City International Airport, located 15 miles away. 
                      Taxi and shuttle services are available.
                    </p>
                  </div>
                  <div>
                    <h4 className="font-semibold mb-2">By Train</h4>
                    <p className="text-gray-600">
                      The hotel is a 5-minute walk from the Central Station. 
                      Direct connections to major cities.
                    </p>
                  </div>
                  <div>
                    <h4 className="font-semibold mb-2">By Car</h4>
                    <p className="text-gray-600">
                      Free parking available for guests. Easy access from Highway 101, 
                      exit 15 towards Downtown.
                    </p>
                  </div>
                </div>
              </div>

              <div className="bg-white rounded-lg shadow-lg p-6">
                <h3 className="text-xl font-semibold mb-4">Nearby Attractions</h3>
                <ul className="space-y-2 text-gray-600">
                  <li className="flex items-center">
                    <svg className="w-5 h-5 text-primary-600 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                    </svg>
                    City Museum - 0.5 miles
                  </li>
                  <li className="flex items-center">
                    <svg className="w-5 h-5 text-primary-600 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                    </svg>
                    Shopping District - 0.3 miles
                  </li>
                  <li className="flex items-center">
                    <svg className="w-5 h-5 text-primary-600 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                    </svg>
                    Central Park - 1.2 miles
                  </li>
                  <li className="flex items-center">
                    <svg className="w-5 h-5 text-primary-600 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                    </svg>
                    Beach - 2.5 miles
                  </li>
                </ul>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Location;

