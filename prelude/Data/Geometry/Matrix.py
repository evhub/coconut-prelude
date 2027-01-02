#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x56e9c392

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/Matrix.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.Matrix: matrices of any size, with exact numbers.

    inverse_(Matrix([[1, 2], [3, 4]]))
    # Matrix(((-2, 1), (Fraction(3, 2), Fraction(-1, 2))))
    det(Matrix([[1, 2], [3, 4]]))
    # -2
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.foldable import toList  #12 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #13 (line in Coconut source)
from prelude.Data.Geometry.Vector import simplified  #13 (line in Coconut source)
from prelude.Data.Geometry.Vector import vectorFromList  #13 (line in Coconut source)


class Matrix(_coconut.NamedTuple("Matrix", [("rows", 'T.Tuple[T.Tuple[T.Any, ...], ...]')])):  #16 (line in Coconut source)
    """
    newtype Matrix n m r = Matrix (Vector n (Vector m r))
    -- a matrix, from its rows
    """  #20 (line in Coconut source)

    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('rows',)  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        rows: T.Tuple[T.Tuple[T.Any, ...], ...]  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rows,) = _coconut.data_field_getters(1)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

    def __new__(cls, rows: _coconut.typing.Iterable[T.Any]) -> Matrix:  #22 (line in Coconut source)
        return makedata(cls, tuple((tuple(toList(row)) for row in rows)))  # type: ignore  #23 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Matrix:  #25 (line in Coconut source)
        return Matrix(  #25 (line in Coconut source)
            ([func(x) for x in row] for row in self.rows))  #26 (line in Coconut source)


    def __repr__(self) -> str:  #29 (line in Coconut source)
        return f"Matrix({self.rows!r})"  #29 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rows',))  #29 (line in Coconut source)

def multM(a: Matrix, b: Matrix) -> Matrix:  #32 (line in Coconut source)
    """
    multM :: (Arity r, Arity c, Arity c', Num a) => Matrix r c a -> Matrix c c' a -> Matrix r c' a
    """  #35 (line in Coconut source)
    _coconut_where_columns_0 = list(zip(*b.rows))  #37 (line in Coconut source)


    return Matrix(([_product(row, column) for column in _coconut_where_columns_0] for row in a.rows))  #36 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(multM)  #32 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def _product(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #40 (line in Coconut source)
    return _coconut_tail_call_of(simplified)(  #40 (line in Coconut source)
        sum((x * y for x, y in zip(xs, ys))))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_product)  #40 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def mult(m: Matrix, v: T.Any) -> T.Any:  #45 (line in Coconut source)
    """
    mult :: (Arity m, Arity n, Num r) => Matrix n m r -> Vector m r -> Vector n r
    """  #48 (line in Coconut source)
    _coconut_where_xs_0 = list(toList(v))  #50 (line in Coconut source)


    return _coconut_tail_call_of(vectorFromList)([_product(row, _coconut_where_xs_0) for row in m.rows])  #49 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mult)  #45 (line in Coconut source)


def identityMatrix(size: int) -> Matrix:  #53 (line in Coconut source)
    """
    identityMatrix :: (Arity d, Num r) => Matrix d d r
    """  #56 (line in Coconut source)
    return Matrix(([int(i == j) for j in range(size)] for i in range(size)))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(identityMatrix)  #53 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    _Rows = _coconut.TypeAliasType("_Rows", 'T.List[_coconut.typing.Sequence[T.Any]]')  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    _Rows = _coconut_type_alias('_Rows', 'T.List[_coconut.typing.Sequence[T.Any]]', _coconut.globals())  #60 (line in Coconut source)



def _eliminated(rows: _Rows, i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_Rows, T.Any])]:  #63 (line in Coconut source)
    """
    Rows after making a column 0 in all of them but the one with its largest number, which
    is made 1 there and goes to its place, and that number, with the swap's sign.
    """  #67 (line in Coconut source)
    found = max(range(i, len(rows)), key=(lambda j: abs(rows[j][i])))  #68 (line in Coconut source)
    pivot = rows[found][i]  #69 (line in Coconut source)
    if pivot == 0:  #70 (line in Coconut source)
        return None  #71 (line in Coconut source)
    first = [quotient(x, pivot) for x in rows[found]]  #72 (line in Coconut source)
    swapped = [rows[i] if j == found else row for j, row in enumerate(rows)]  #73 (line in Coconut source)
    return ([  #74 (line in Coconut source)
            first if j == i else [simplified(x - row[i] * y) for x, y in zip(row, first)]  #76 (line in Coconut source)
            for j, row in enumerate(swapped)],  #77 (line in Coconut source)
        pivot if found == i else -pivot)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_eliminated)  #63 (line in Coconut source)


if TYPE_CHECKING:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def _reduced(rows: _Rows, i: int, size: int, product: T.Any) -> (_coconut.typing.Tuple[_Rows, T.Any]):  #83 (line in Coconut source)

        _coconut_case_product_0 = product  #85 (line in Coconut source)
        if i == size:  #85 (line in Coconut source)
            return (rows, _coconut_case_product_0)  #85 (line in Coconut source)
        step = _eliminated(rows, i)  #87 (line in Coconut source)
        return (  #88 (line in Coconut source)
            (rows, 0)  #89 (line in Coconut source)
            if step is None  #90 (line in Coconut source)
            else _reduced(step[0], i + 1, size, simplified(product * step[1])))  #91 (line in Coconut source)


else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('0 rows, i, size, product', {"rows": '_Rows', "i": 'int', "size": 'int', "product": 'T.Any', "return": '(_coconut.typing.Tuple[_Rows, T.Any])'})  #83 (line in Coconut source)
    def _reduced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)

        while True:  #83 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #83 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #83 (line in Coconut source)
            if not _coconut_match_check_0:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("rows" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("product" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rows")  #85 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #85 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("size")  #85 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("product")  #85 (line in Coconut source)
                    _coconut_match_set_name_rows = _coconut_match_temp_0  #85 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_1  #85 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_2  #85 (line in Coconut source)
                    _coconut_match_set_name_product = _coconut_match_temp_3  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_0 = True  #85 (line in Coconut source)
                if _coconut_match_check_0:  #85 (line in Coconut source)
                    rows = _coconut_match_set_name_rows  #85 (line in Coconut source)
                    i = _coconut_match_set_name_i  #85 (line in Coconut source)
                    size = _coconut_match_set_name_size  #85 (line in Coconut source)
                    product = _coconut_match_set_name_product  #85 (line in Coconut source)
                    if i == size:  #85 (line in Coconut source)

                        return (rows, product)  #85 (line in Coconut source)
                    else:  #85 (line in Coconut source)
                        _coconut_match_check_0 = False  #85 (line in Coconut source)

            if not _coconut_match_check_0:  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("rows" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("product" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rows")  #86 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #86 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("size")  #86 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("product")  #86 (line in Coconut source)
                    _coconut_match_set_name_rows = _coconut_match_temp_4  #86 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_5  #86 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_6  #86 (line in Coconut source)
                    _coconut_match_set_name_product = _coconut_match_temp_7  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_0 = True  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    rows = _coconut_match_set_name_rows  #86 (line in Coconut source)
                    i = _coconut_match_set_name_i  #86 (line in Coconut source)
                    size = _coconut_match_set_name_size  #86 (line in Coconut source)
                    product = _coconut_match_set_name_product  #86 (line in Coconut source)

                    step = _eliminated(rows, i)  #87 (line in Coconut source)
                    if step is None:  #90 (line in Coconut source)
                        return (rows, 0)  #89 (line in Coconut source)
                    try:  #91 (line in Coconut source)
                        _coconut_tre_check_0 = _reduced is _coconut_recursive_func_0  #91 (line in Coconut source)
                    except _coconut.NameError:  #91 (line in Coconut source)
                        _coconut_tre_check_0 = False  #91 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #91 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #88 (line in Coconut source)
                            step[0], i + 1, size, simplified(product * step[1]),), {}  #91 (line in Coconut source)
                        continue  #88 (line in Coconut source)
                    else:  #91 (line in Coconut source)
                        return _coconut_tail_call_of(_reduced)(step[0], i + 1, size, simplified(product * step[1]))  #91 (line in Coconut source)




            if _coconut_match_check_0 is False:  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _reduced', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)
            return None  #83 (line in Coconut source)

    _coconut_recursive_func_0 = _reduced  #83 (line in Coconut source)



def inverse_(m: Matrix) -> Matrix:  #95 (line in Coconut source)
    """
    inverse' :: Invertible n r => Matrix n n r -> Matrix n n r
    """  #98 (line in Coconut source)
    size = len(m.rows)  #99 (line in Coconut source)
    rows, determinant = _reduced(  #100 (line in Coconut source)
        [[*row, *ones] for row, ones in zip(m.rows, identityMatrix(size).rows)],  #101 (line in Coconut source)
        0,  #102 (line in Coconut source)
        size,  #103 (line in Coconut source)
        1)  #104 (line in Coconut source)
    if determinant == 0:  #106 (line in Coconut source)
        raise ZeroDivisionError("the matrix has no inverse")  #107 (line in Coconut source)
    return Matrix((row[size:] for row in rows))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inverse_)  #95 (line in Coconut source)


def det(m: Matrix) -> T.Any:  #111 (line in Coconut source)
    """
    det :: (HasDeterminant d, Num r) => Matrix d d r -> r
    """  #114 (line in Coconut source)
    return _reduced([list(row) for row in m.rows], 0, len(m.rows), 1)[1]  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(det)  #111 (line in Coconut source)


__all__ = [  #118 (line in Coconut source)
    "Matrix",  #119 (line in Coconut source)
    "multM",  #120 (line in Coconut source)
    "mult",  #121 (line in Coconut source)
    "identityMatrix",  #122 (line in Coconut source)
    "inverse_",  #123 (line in Coconut source)
    "det"]  #124 (line in Coconut source)
