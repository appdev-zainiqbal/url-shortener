FROM node:18

WORKDIR /app

# Copy package files first
COPY package.json package-lock.json* yarn.lock* ./

# Install dependencies locally
RUN npm install

# Copy the rest of the app
COPY . .

# Ensure node_modules/.bin is in PATH
ENV PATH /app/node_modules/.bin:$PATH

EXPOSE 3000

# Run the dev script
CMD ["npm", "run", "dev"]
