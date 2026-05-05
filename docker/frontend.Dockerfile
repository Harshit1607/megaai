FROM node:20-slim

WORKDIR /app

# We will initialize the frontend in Wave 4
# For now, this is just a placeholder
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
