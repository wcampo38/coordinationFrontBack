'use client';

import { useState, useCallback } from 'react';
import { useMutation, useQuery } from '@apollo/client';
import { GET_PRODUCTS_BY_COMPANY, CREATE_PRODUCT, UPDATE_PRODUCT, DELETE_PRODUCT, SUBSCRIBE_PRODUCTS } from '@/lib/queries';

export interface Product {
  id: number;
  name: string;
  comment?: string;
  quantity: number;
  company_id: number;
  created_at: string;
  updated_at: string;
}

interface ProductComponentProps {
  companyId: number;
}

export default function ProductComponent({ companyId }: ProductComponentProps) {
  const [products, setProducts] = useState<Product[]>([]);
  const [editingId, setEditingId] = useState<number | null>(null);
  const [formData, setFormData] = useState({
    name: '',
    comment: '',
    quantity: 1,
  });

  // Query products
  const { loading, error, data, subscribeToMore } = useQuery(GET_PRODUCTS_BY_COMPANY, {
    variables: { company_id: companyId },
    onCompleted: (data) => {
      setProducts(data.product);
    },
  });

  // Mutations
  const [createProduct] = useMutation(CREATE_PRODUCT, {
    refetchQueries: [{ query: GET_PRODUCTS_BY_COMPANY, variables: { company_id: companyId } }],
  });

  const [updateProduct] = useMutation(UPDATE_PRODUCT, {
    refetchQueries: [{ query: GET_PRODUCTS_BY_COMPANY, variables: { company_id: companyId } }],
  });

  const [deleteProduct] = useMutation(DELETE_PRODUCT, {
    refetchQueries: [{ query: GET_PRODUCTS_BY_COMPANY, variables: { company_id: companyId } }],
  });

  // Subscribe to real-time updates
  const subscribeToProducts = useCallback(() => {
    subscribeToMore({
      document: SUBSCRIBE_PRODUCTS,
      updateQuery: (prev, { subscriptionData }) => {
        if (!subscriptionData.data) return prev;
        return {
          product: subscriptionData.data.product,
        };
      },
    });
  }, [subscribeToMore]);

  const handleCreate = async () => {
    if (!formData.name.trim()) return;

    try {
      await createProduct({
        variables: {
          name: formData.name,
          comment: formData.comment,
          quantity: parseInt(formData.quantity.toString()),
          company_id: companyId,
        },
      });

      setFormData({ name: '', comment: '', quantity: 1 });
    } catch (err) {
      console.error('Create error:', err);
    }
  };

  const handleUpdate = async (id: number) => {
    try {
      await updateProduct({
        variables: {
          id,
          name: formData.name,
          comment: formData.comment,
          quantity: parseInt(formData.quantity.toString()),
        },
      });

      setEditingId(null);
      setFormData({ name: '', comment: '', quantity: 1 });
    } catch (err) { 
      console.error('Update error:', err);
    }
  };

  const handleDelete = async (id: number) => {
    try {
      await deleteProduct({ variables: { id } });
    } catch (err) {
      console.error('Delete error:', err);
    }
  };

  const startEdit = (product: Product) => {
    setEditingId(product.id);
    setFormData({
      name: product.name,
      comment: product.comment || '',
      quantity: product.quantity,
    });
  };

  if (loading) return <div>Loading products...</div>;
  if (error) return <div>Error loading products: {error.message}</div>;

  return (
    <div className="p-6">
      <h2 className="text-2xl font-bold mb-4">Products</h2>

      {/* Form */}
      <div className="bg-gray-100 p-4 rounded-lg mb-6">
        <h3 className="text-xl font-semibold mb-3">
          {editingId ? 'Edit Product' : 'Add Product'}
        </h3>
        <div className="space-y-3">
          <input
            type="text"
            placeholder="Product name"
            value={formData.name}
            onChange={(e) => setFormData({ ...formData, name: e.target.value })}
            className="w-full px-3 py-2 border border-gray-300 rounded"
          />
          <textarea
            placeholder="Comment"
            value={formData.comment}
            onChange={(e) => setFormData({ ...formData, comment: e.target.value })}
            className="w-full px-3 py-2 border border-gray-300 rounded"
          />
          <input
            type="number"
            placeholder="Quantity"
            value={formData.quantity}
            onChange={(e) => setFormData({ ...formData, quantity: parseInt(e.target.value) })}
            className="w-full px-3 py-2 border border-gray-300 rounded"
          />
          <div className="flex gap-2">
            {editingId ? (
              <>
                <button
                  onClick={() => handleUpdate(editingId)}
                  className="px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600"
                >
                  Update
                </button>
                <button
                  onClick={() => {
                    setEditingId(null);
                    setFormData({ name: '', comment: '', quantity: 1 });
                  }}
                  className="px-4 py-2 bg-gray-500 text-white rounded hover:bg-gray-600"
                >
                  Cancel
                </button>
              </>
            ) : (
              <button
                onClick={handleCreate}
                className="px-4 py-2 bg-green-500 text-white rounded hover:bg-green-600"
              >
                Add Product
              </button>
            )}
          </div>
        </div>
      </div>

      {/* Products List */}
      <div className="space-y-3">
        {products.map((product) => (
          <div key={product.id} className="border border-gray-300 p-4 rounded-lg">
            <h4 className="font-bold text-lg">{product.name}</h4>
            <p className="text-gray-600">{product.comment}</p>
            <p className="text-sm">Quantity: {product.quantity}</p>
            <div className="flex gap-2 mt-3">
              <button
                onClick={() => startEdit(product)}
                className="px-3 py-1 bg-yellow-500 text-white rounded hover:bg-yellow-600 text-sm"
              >
                Edit
              </button>
              <button
                onClick={() => handleDelete(product.id)}
                className="px-3 py-1 bg-red-500 text-white rounded hover:bg-red-600 text-sm"
              >
                Delete
              </button>
            </div>
          </div>
        ))}
      </div>

      <button
        onClick={subscribeToProducts}
        className="mt-6 px-4 py-2 bg-purple-500 text-white rounded hover:bg-purple-600"
      >
        Subscribe to Real-time Updates
      </button>
    </div>
  );
}
