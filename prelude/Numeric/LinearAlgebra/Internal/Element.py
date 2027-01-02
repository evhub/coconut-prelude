#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x80fde7b7

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Numeric/LinearAlgebra/Internal/Element.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
hmatrix's vectors and matrices: how they're made, taken apart, and put together,
and arithmetic with them.

A Vector is a tuple, and a Matrix holds its rows as tuples. Their elements are all
of one kind, as in Haskell: floats (R), complex numbers (C), ints (I and Z), or
anything else with arithmetic, such as Fractions and Mods, so a list of ints and
floats makes a Vector of floats.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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

if TYPE_CHECKING:
    _coconut_recursive_func_0 = None  # type: _coconut.typing.Any


import re  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
from math import atan2 as _atan2  #13 (line in Coconut source)

from prelude.base.elementwise import Elementwise  #15 (line in Coconut source)
from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.Text.Read import readMaybe  #17 (line in Coconut source)
from prelude.base.show import show  #18 (line in Coconut source)
from prelude.base.types import error  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.Data.Array import Array  #20 (line in Coconut source)
from prelude.Data.Array import bounds  #20 (line in Coconut source)
from prelude.Data.Array import elems  #20 (line in Coconut source)



if TYPE_CHECKING:  #28 (line in Coconut source)
    R = _coconut.TypeAliasType("R", 'float')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    R = _coconut_type_alias('R', 'float', _coconut.globals())  #28 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    C = _coconut.TypeAliasType("C", 'complex')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    C = _coconut_type_alias('C', 'complex', _coconut.globals())  #29 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    I = _coconut.TypeAliasType("I", 'int')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    I = _coconut_type_alias('I', 'int', _coconut.globals())  #30 (line in Coconut source)

if TYPE_CHECKING:  #31 (line in Coconut source)
    Z = _coconut.TypeAliasType("Z", 'int')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    Z = _coconut_type_alias('Z', 'int', _coconut.globals())  #31 (line in Coconut source)



# Kinds of elements:


def alike(xs: _coconut.typing.Iterable[T.Any]) -> T.Tuple[T.Any, ...]:  #37 (line in Coconut source)
    """xs, all of one kind: if there are floats or complex numbers, they all are."""  #38 (line in Coconut source)
    found = tuple(xs)  #39 (line in Coconut source)
    kinds = {*map(type, found)}  #40 (line in Coconut source)
    return (  #41 (line in Coconut source)
        found  #42 (line in Coconut source)
        if len(kinds) < 2  #43 (line in Coconut source)
        else tuple(_coconut.map(complex, found))  #44 (line in Coconut source)
        if complex in kinds  #45 (line in Coconut source)
        else tuple(_coconut.map(float, found))  #46 (line in Coconut source)
        if kinds <= {bool, int, float}  #47 (line in Coconut source)
        else found)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alike)  #37 (line in Coconut source)


def zero_like(xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #52 (line in Coconut source)
    """The zero of elements like xs."""  #53 (line in Coconut source)
    return (  #54 (line in Coconut source)
        0.0  #55 (line in Coconut source)
        if not xs or (_coconut.isinstance)(xs[0], float)  #56 (line in Coconut source)
        else 0j  #57 (line in Coconut source)
        if (_coconut.isinstance)(xs[0], complex)  #58 (line in Coconut source)
        else xs[0] - xs[0])  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zero_like)  #52 (line in Coconut source)


def one_like(xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #63 (line in Coconut source)
    """The one of elements like xs."""  #64 (line in Coconut source)
    return zero_like(xs) + 1  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(one_like)  #63 (line in Coconut source)


def _product(ys: _coconut.typing.Sequence[T.Any], cols: _coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]]) -> T.Tuple[T.Any, ...]:  #68 (line in Coconut source)
    """A row of a product: ys by each column."""  #69 (line in Coconut source)
    return tuple((sum(map((_coconut.operator.mul), ys, col)) for col in cols))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_product)  #68 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _arithmetic_of(other: T.Any) -> bool:  #73 (line in Coconut source)
    """Whether something is a number, to have arithmetic with every element."""  #74 (line in Coconut source)
    if (_coconut.isinstance)(other, (tuple, list, str)):  #75 (line in Coconut source)
        return False  #75 (line in Coconut source)
    return _coconut_tail_call_of((hasattr))(other, "__add__")  #75 (line in Coconut source)


# Vectors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arithmetic_of)  #73 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #131 (line in Coconut source)
class Vector(Elementwise, T.Tuple[_coconut_typevar_A_0, ...], _coconut.typing.Generic[_coconut_typevar_A_0]):  #81 (line in Coconut source)
    """
    data Vector a

    Numbers' functions work on each element, as with Haskell's, and a number by itself (or a
    Vector of one) is as long as it has to be: 2 * v + 1. v @ w is the dot product.
    """  #87 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)

    @_coconut_tco  #90 (line in Coconut source)
    def _arithmetic(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], other: T.Any) -> T.Any:  #90 (line in Coconut source)
        """func, of both vectors' elements."""  #91 (line in Coconut source)
        while True:  #90 (line in Coconut source)
            _coconut_case_match_to_0 = other  #91 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #93 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #93 (line in Coconut source)
                y = _coconut.unmatched  #93 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_0, Vector):  #93 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_0  #93 (line in Coconut source)
                _coconut_case_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_case_match_check_0:  #93 (line in Coconut source)
                y = _coconut_match_set_name_y  #93 (line in Coconut source)
            if _coconut_case_match_check_0 and not (len(y) == len(self)):  #93 (line in Coconut source)
                _coconut_case_match_check_0 = False  #93 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #93 (line in Coconut source)
                if TYPE_CHECKING:  #93 (line in Coconut source)
                    assert len(y) == len(self)  #93 (line in Coconut source)
                return Vector(  #93 (line in Coconut source)
                    map(func, self, y))  #94 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #96 (line in Coconut source)
                if TYPE_CHECKING:  #96 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #96 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #96 (line in Coconut source)
                    y = _coconut.unmatched  #96 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_case_match_to_0, Vector):  #96 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_case_match_to_0  #96 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #96 (line in Coconut source)
                if _coconut_case_match_check_0:  #96 (line in Coconut source)
                    y = _coconut_match_set_name_y  #96 (line in Coconut source)
                if _coconut_case_match_check_0 and not (len(y) == 1):  #96 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #96 (line in Coconut source)

                if _coconut_case_match_check_0 is True:  #96 (line in Coconut source)
                    if TYPE_CHECKING:  #96 (line in Coconut source)
                        assert len(y) == 1  #96 (line in Coconut source)
                    return Vector(  #96 (line in Coconut source)
                        [func(x, y[0]) for x in self])  #97 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #99 (line in Coconut source)
                if TYPE_CHECKING:  #99 (line in Coconut source)
                    y = _coconut_sentinel  #99 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #99 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #99 (line in Coconut source)
                    y = _coconut.unmatched  #99 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_case_match_to_0, Vector):  #99 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_case_match_to_0  #99 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #99 (line in Coconut source)
                if _coconut_case_match_check_0:  #99 (line in Coconut source)
                    y = _coconut_match_set_name_y  #99 (line in Coconut source)
                if _coconut_case_match_check_0 and not (len(self) == 1):  #99 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #99 (line in Coconut source)

                if _coconut_case_match_check_0 is True:  #99 (line in Coconut source)
                    if TYPE_CHECKING:  #99 (line in Coconut source)
                        assert len(self) == 1  #99 (line in Coconut source)
                    return Vector(  #99 (line in Coconut source)
                        [func(self[0], z) for z in y])  #100 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #102 (line in Coconut source)
                if TYPE_CHECKING:  #102 (line in Coconut source)
                    y = _coconut_sentinel  #102 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #102 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #102 (line in Coconut source)
                    y = _coconut.unmatched  #102 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_case_match_to_0, Vector):  #102 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_case_match_to_0  #102 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #102 (line in Coconut source)
                if _coconut_case_match_check_0:  #102 (line in Coconut source)
                    y = _coconut_match_set_name_y  #102 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #102 (line in Coconut source)
                    return _coconut_tail_call_of(error)(  #102 (line in Coconut source)
                        f"different dimensions {len(self)} and {len(y)} in arithmetic with vectors")  #103 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #105 (line in Coconut source)
                if TYPE_CHECKING:  #105 (line in Coconut source)
                    y = _coconut_sentinel  #105 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #105 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #105 (line in Coconut source)
                    y = _coconut.unmatched  #105 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_case_match_to_0, Matrix):  #105 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_case_match_to_0  #105 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #105 (line in Coconut source)
                if _coconut_case_match_check_0:  #105 (line in Coconut source)
                    y = _coconut_match_set_name_y  #105 (line in Coconut source)
                if _coconut_case_match_check_0 and not (size(y) == (1, 1)):  #105 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #105 (line in Coconut source)

                if _coconut_case_match_check_0 is True:  #105 (line in Coconut source)
                    if TYPE_CHECKING:  #105 (line in Coconut source)
                        assert size(y) == (1, 1)  #105 (line in Coconut source)
                    _coconut_tre_method_0 = self._arithmetic  #105 (line in Coconut source)
                    try:  #105 (line in Coconut source)
                        _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #105 (line in Coconut source)
                    except (_coconut.NameError, _coconut.AttributeError):  #106 (line in Coconut source)
                        _coconut_tre_check_0 = False  #106 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #106 (line in Coconut source)
                        (func, other,) = (func, y.elements[0][0],)  #106 (line in Coconut source)
                        continue  #106 (line in Coconut source)
                    else:  #106 (line in Coconut source)
                        return _coconut_tail_call_of(_coconut_tre_method_0)(func, y.elements[0][0])  #106 (line in Coconut source)

            if _coconut_case_match_check_0 is False:  #108 (line in Coconut source)
                if TYPE_CHECKING:  #108 (line in Coconut source)
                    y = _coconut_sentinel  #108 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #108 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #108 (line in Coconut source)
                    y = _coconut.unmatched  #108 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_0  #108 (line in Coconut source)
                _coconut_case_match_check_0 = True  #108 (line in Coconut source)
                if _coconut_case_match_check_0:  #108 (line in Coconut source)
                    y = _coconut_match_set_name_y  #108 (line in Coconut source)
                if _coconut_case_match_check_0 and not (_arithmetic_of(y) and not (_coconut.isinstance)(y, Matrix)):  #108 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #108 (line in Coconut source)

                if _coconut_case_match_check_0 is True:  #108 (line in Coconut source)
                    if TYPE_CHECKING:  #108 (line in Coconut source)
                        assert _arithmetic_of(y) and not (_coconut.isinstance)(y, Matrix)  #108 (line in Coconut source)
                    return Vector(  #108 (line in Coconut source)
                        alike([func(x, y) for x in self]))  #109 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                y = _coconut_sentinel  #111 (line in Coconut source)
            return NotImplemented  #111 (line in Coconut source)
            return None  #90 (line in Coconut source)

    if not TYPE_CHECKING:  #90 (line in Coconut source)
        global _coconut_recursive_func_0  #90 (line in Coconut source)
        _coconut_recursive_func_0 = _arithmetic  #90 (line in Coconut source)


    @_coconut_tco  #113 (line in Coconut source)
    def __matmul__(self, other: T.Any) -> T.Any:  #113 (line in Coconut source)
        _coconut_case_match_to_1 = other  #114 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #115 (line in Coconut source)
        if TYPE_CHECKING:  #115 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #115 (line in Coconut source)
            _coconut_match_set_name_v = _coconut.unmatched  #115 (line in Coconut source)
            v = _coconut.unmatched  #115 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_match_to_1, Vector):  #115 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_case_match_to_1  #115 (line in Coconut source)
            _coconut_case_match_check_1 = True  #115 (line in Coconut source)
        if _coconut_case_match_check_1:  #115 (line in Coconut source)
            v = _coconut_match_set_name_v  #115 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #115 (line in Coconut source)
            return _coconut_tail_call_of(dot)(self, v)  #115 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #116 (line in Coconut source)
                _coconut_match_set_name_m = _coconut.unmatched  #116 (line in Coconut source)
                m = _coconut.unmatched  #116 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_1, Matrix):  #116 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_case_match_to_1  #116 (line in Coconut source)
                _coconut_case_match_check_1 = True  #116 (line in Coconut source)
            if _coconut_case_match_check_1:  #116 (line in Coconut source)
                m = _coconut_match_set_name_m  #116 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #116 (line in Coconut source)
                return _coconut_tail_call_of(vXm)(self, m)  #116 (line in Coconut source)
        return NotImplemented  #117 (line in Coconut source)


    def _over(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #119 (line in Coconut source)
        return Vector(map(func, self))  #119 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def __bpZero__(self) -> T.Any:  #121 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(const(zero_like(self)))  #121 (line in Coconut source)


    @_coconut_tco  #123 (line in Coconut source)
    def __bpOne__(self) -> T.Any:  #123 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(const(one_like(self)))  #123 (line in Coconut source)


    def __bpAdd__(self, other: T.Any) -> T.Any:  #125 (line in Coconut source)
        return self + other  #125 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #127 (line in Coconut source)
        return Vector(alike(map(func, self)))  #127 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #129 (line in Coconut source)
        return self  #129 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def __mappend__(self, other: Vector[_coconut_typevar_B_0]) -> Vector[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #131 (line in Coconut source)
        return _coconut_tail_call_of(vjoin)([self, other])  #131 (line in Coconut source)


    def __mempty__(self) -> Vector[_coconut_typevar_A_0]:  #133 (line in Coconut source)
        return Vector()  #133 (line in Coconut source)


    @_coconut_tco  #135 (line in Coconut source)
    def __show__(self) -> str:  #135 (line in Coconut source)
        return _coconut_tail_call_of(show)([*self,])  #135 (line in Coconut source)


    def __repr__(self) -> str:  #137 (line in Coconut source)
        return f"Vector({[*self,]!r})"  #137 (line in Coconut source)


    @staticmethod  #139 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Vector[T.Any], str])]:  #140 (line in Coconut source)
        return ([(Vector((readElement(x) for x in found[1].split(",") if x.strip())),  #143 (line in Coconut source)
                    s[found.end():]),]  #144 (line in Coconut source)
            if (found := re.match(r"\s*(?:fromList\s*)?\[([^\[\]]*)\]", s))  #147 (line in Coconut source)
            else [])  #148 (line in Coconut source)


    # Matrices:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #140 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #140 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #155 (line in Coconut source)
if TYPE_CHECKING:  #155 (line in Coconut source)
    class _coconut_data_fields_Matrix(_coconut.data_own.contains, _coconut.data_own.getitem, _coconut.data_own.count, _coconut.data_own.index, _coconut.typing.Tuple['Vector[_coconut_typevar_A_1]', ...], _coconut.data_fields_of[_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_1]]', 'int']], _coconut.typing.Generic[_coconut_typevar_A_1]):  #155 (line in Coconut source)
        __match_args__ = ('elements', 'width')  #155 (line in Coconut source)
        def __new__(cls, elements: '_coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_1]]', width: 'int'):  #155 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #155 (line in Coconut source)
        @_coconut.property  #155 (line in Coconut source)
        def elements(self) -> '_coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_1]]':  #155 (line in Coconut source)
            raise _coconut.NotImplementedError()  #155 (line in Coconut source)
        @_coconut.property  #155 (line in Coconut source)
        def width(self) -> 'int':  #155 (line in Coconut source)
            raise _coconut.NotImplementedError()  #155 (line in Coconut source)
else:  #155 (line in Coconut source)
    class _coconut_data_fields_Matrix(_coconut.NamedTuple("Matrix", [("elements", '_coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_1]]'), ("width", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #155 (line in Coconut source)
        __slots__ = ()  #155 (line in Coconut source)
class Matrix(_coconut_data_fields_Matrix[_coconut_typevar_A_1], Elementwise, _coconut.typing.Generic[_coconut_typevar_A_1]):  #155 (line in Coconut source)
    """
    data Matrix t
    -- a matrix, as its rows, and how many columns it has

    Numbers' functions work on each element: m * n isn't the product of matrices, which is
    m <> n, or m @ n. A number by itself, and a matrix with one row or one column, is as big as
    it has to be.

    m[i] is a row, and m[i, j] an element; m[1:, :2] is a part of m, which an Extractor or a
    list of indices can say too: m[All(), [0, 2]].
    """  #166 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ('elements', 'width')  #155 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #155 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #155 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        elements: _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_1]]  #155 (line in Coconut source)
        width: int  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #155 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elements, width,) = _coconut.data_field_getters(2)  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #155 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #155 (line in Coconut source)
        __iter_getitem__ = None  #155 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)

    @_coconut_tco  #169 (line in Coconut source)
    def __texy__(self) -> T.Any:  #169 (line in Coconut source)
        """LaTeX, for prelude.Text.LaTeX.Base.Texy."""  #170 (line in Coconut source)
        from prelude.Text.LaTeX.Packages.AMSMath import pmatrix  #171 (line in Coconut source)
        return _coconut_tail_call_of(pmatrix)(Nothing(), self.elements)  #172 (line in Coconut source)


    @_coconut_tco  #174 (line in Coconut source)
    def _arithmetic(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], other: T.Any) -> T.Any:  #174 (line in Coconut source)
        """func, of both matrices' elements."""  #175 (line in Coconut source)
        _coconut_case_match_to_2 = other  #176 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #177 (line in Coconut source)
        if TYPE_CHECKING:  #177 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #177 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #177 (line in Coconut source)
            n = _coconut.unmatched  #177 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_match_to_2, Matrix):  #177 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_case_match_to_2  #177 (line in Coconut source)
            _coconut_case_match_check_2 = True  #177 (line in Coconut source)
        if _coconut_case_match_check_2:  #177 (line in Coconut source)
            n = _coconut_match_set_name_n  #177 (line in Coconut source)
        if _coconut_case_match_check_2 and not (size(n) == size(self)):  #177 (line in Coconut source)
            _coconut_case_match_check_2 = False  #177 (line in Coconut source)

        if _coconut_case_match_check_2 is True:  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                assert size(n) == size(self)  #177 (line in Coconut source)
            return Matrix(  #177 (line in Coconut source)
                tuple((tuple(map(func, x, y)) for x, y in zip(self.elements, n.elements))),  #178 (line in Coconut source)
                self.width)  #179 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #181 (line in Coconut source)
            if TYPE_CHECKING:  #181 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #181 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #181 (line in Coconut source)
                n = _coconut.unmatched  #181 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_2, Matrix):  #181 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_case_match_to_2  #181 (line in Coconut source)
                _coconut_case_match_check_2 = True  #181 (line in Coconut source)
            if _coconut_case_match_check_2:  #181 (line in Coconut source)
                n = _coconut_match_set_name_n  #181 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #181 (line in Coconut source)
                @_coconut_tco  #181 (line in Coconut source)
                def _coconut_lambda_0(x, y):  #182 (line in Coconut source)
                    return _coconut_tail_call_of(x._arithmetic)(func, y)  #182 (line in Coconut source)

                return _coconut_tail_call_of(((_coconut_lambda_0)))(*_conformed([self, n]))  #181 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #184 (line in Coconut source)
            if TYPE_CHECKING:  #184 (line in Coconut source)
                n = _coconut_sentinel  #184 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #184 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #184 (line in Coconut source)
                y = _coconut.unmatched  #184 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_case_match_to_2  #184 (line in Coconut source)
            _coconut_case_match_check_2 = True  #184 (line in Coconut source)
            if _coconut_case_match_check_2:  #184 (line in Coconut source)
                y = _coconut_match_set_name_y  #184 (line in Coconut source)
            if _coconut_case_match_check_2 and not (_arithmetic_of(y) and not (_coconut.isinstance)(y, Vector)):  #184 (line in Coconut source)
                _coconut_case_match_check_2 = False  #184 (line in Coconut source)

            if _coconut_case_match_check_2 is True:  #184 (line in Coconut source)
                if TYPE_CHECKING:  #184 (line in Coconut source)
                    assert _arithmetic_of(y) and not (_coconut.isinstance)(y, Vector)  #184 (line in Coconut source)
                return _coconut_tail_call_of(self._arithmetic)(  #184 (line in Coconut source)
                    func, scalar(y))  #185 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #187 (line in Coconut source)
            if TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #187 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #187 (line in Coconut source)
                y = _coconut.unmatched  #187 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_2, Vector):  #187 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_2  #187 (line in Coconut source)
                _coconut_case_match_check_2 = True  #187 (line in Coconut source)
            if _coconut_case_match_check_2:  #187 (line in Coconut source)
                y = _coconut_match_set_name_y  #187 (line in Coconut source)
            if _coconut_case_match_check_2 and not (size(self) == (1, 1)):  #187 (line in Coconut source)
                _coconut_case_match_check_2 = False  #187 (line in Coconut source)

            if _coconut_case_match_check_2 is True:  #187 (line in Coconut source)
                if TYPE_CHECKING:  #187 (line in Coconut source)
                    assert size(self) == (1, 1)  #187 (line in Coconut source)
                return Vector([  #187 (line in Coconut source)
                    func(self.elements[0][0], x) for x in y])  #188 (line in Coconut source)
        if TYPE_CHECKING:  #190 (line in Coconut source)
            y = _coconut_sentinel  #190 (line in Coconut source)
        return NotImplemented  #190 (line in Coconut source)


    @_coconut_tco  #192 (line in Coconut source)
    def __matmul__(self, other: T.Any) -> T.Any:  #192 (line in Coconut source)
        _coconut_case_match_to_3 = other  #193 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #194 (line in Coconut source)
        if TYPE_CHECKING:  #194 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #194 (line in Coconut source)
            _coconut_match_set_name_v = _coconut.unmatched  #194 (line in Coconut source)
            v = _coconut.unmatched  #194 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_match_to_3, Vector):  #194 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_case_match_to_3  #194 (line in Coconut source)
            _coconut_case_match_check_3 = True  #194 (line in Coconut source)
        if _coconut_case_match_check_3:  #194 (line in Coconut source)
            v = _coconut_match_set_name_v  #194 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #194 (line in Coconut source)
            return _coconut_tail_call_of(mXv)(self, v)  #194 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #195 (line in Coconut source)
                _coconut_match_set_name_m = _coconut.unmatched  #195 (line in Coconut source)
                m = _coconut.unmatched  #195 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_3, Matrix):  #195 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_case_match_to_3  #195 (line in Coconut source)
                _coconut_case_match_check_3 = True  #195 (line in Coconut source)
            if _coconut_case_match_check_3:  #195 (line in Coconut source)
                m = _coconut_match_set_name_m  #195 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #195 (line in Coconut source)
                return _coconut_tail_call_of(mXm)(self, m)  #195 (line in Coconut source)
        return NotImplemented  #196 (line in Coconut source)


    if TYPE_CHECKING:  # type: ignore[override]  #198 (line in Coconut source)
        @_coconut.typing.overload  # type: ignore[override]  #198 (line in Coconut source)
        @_coconut_tco  # type: ignore[override]  #198 (line in Coconut source)
        def __getitem__(self, where: (_coconut.typing.Tuple[int, int])) -> _coconut_typevar_A_1:  # type: ignore[override]  #198 (line in Coconut source)

            if _coconut.isinstance(where, tuple) and _coconut.isinstance(where, _coconut.abc.Sequence) and _coconut.len(where) == 2 and _coconut.bool():  #203 (line in Coconut source)
                _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                _coconut_case_item_0 = where[0]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, int)  #203 (line in Coconut source)
                _coconut_case_item_1 = where[1]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, int)  #203 (line in Coconut source)
                _coconut_case_i_0 = _coconut_case_item_0  #204 (line in Coconut source)
                j = _coconut_case_item_1  #204 (line in Coconut source)
                return (self.elements[_coconut_case_i_0][j])  #204 (line in Coconut source)
            if _coconut.isinstance(where, tuple) and _coconut.isinstance(where, _coconut.abc.Sequence) and _coconut.len(where) == 2 and _coconut.bool():  #206 (line in Coconut source)
                _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut_case_er_0 = where[0]  # pyright: ignore[reportGeneralTypeIssues]  #206 (line in Coconut source)
                ec = where[1]  # pyright: ignore[reportGeneralTypeIssues]  #206 (line in Coconut source)
                return extract(  #206 (line in Coconut source)
                    self, _extractor(_coconut_case_er_0, rows(self)), _extractor(ec, cols(self)))  #207 (line in Coconut source)
            if _coconut.isinstance(where, int):  #209 (line in Coconut source)
                raise _coconut.NotImplementedError  #209 (line in Coconut source)
            raise _coconut.NotImplementedError  #210 (line in Coconut source)
        @_coconut.typing.overload  # type: ignore[override]  #198 (line in Coconut source)
        @_coconut_tco  # type: ignore[override]  #198 (line in Coconut source)
        def __getitem__(self, where: (_coconut.typing.Tuple[T.Any, T.Any])) -> Matrix[_coconut_typevar_A_1]:  # type: ignore[override]  #198 (line in Coconut source)

            _coconut_case_item_2 = where  #203 (line in Coconut source)
            if _coconut.bool():  #203 (line in Coconut source)
                _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, tuple)  #203 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #203 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_2) == 2  #203 (line in Coconut source)
                _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_3, int)  #203 (line in Coconut source)
                _coconut_case_item_4 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_4, int)  #203 (line in Coconut source)
                _coconut_case_i_0 = _coconut_case_item_3  #204 (line in Coconut source)
                j = _coconut_case_item_4  #204 (line in Coconut source)
                return (self.elements[_coconut_case_i_0][j])  #204 (line in Coconut source)
            _coconut_case_item_5 = where  #206 (line in Coconut source)
            if _coconut.bool():  #206 (line in Coconut source)
                _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut_case_er_0 = ec = _coconut_sentinel  #206 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_5, tuple)  #206 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #206 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_5) == 2  #206 (line in Coconut source)
                return extract(  #206 (line in Coconut source)
                    self, _extractor(_coconut_case_er_0, rows(self)), _extractor(ec, cols(self)))  #207 (line in Coconut source)
            if _coconut.isinstance(where, int):  #209 (line in Coconut source)
                raise _coconut.NotImplementedError  #209 (line in Coconut source)
            raise _coconut.NotImplementedError  #210 (line in Coconut source)
        @_coconut.typing.overload  # type: ignore[override]  #198 (line in Coconut source)
        @_coconut_tco  # type: ignore[override]  #198 (line in Coconut source)
        def __getitem__(self, where: int) -> Vector[_coconut_typevar_A_1]:  # type: ignore[override]  #198 (line in Coconut source)

            if _coconut.isinstance(where, tuple) and _coconut.isinstance(where, _coconut.abc.Sequence) and _coconut.len(where) == 2 and _coconut.bool():  #203 (line in Coconut source)
                raise _coconut.NotImplementedError  #203 (line in Coconut source)
            if _coconut.isinstance(where, tuple) and _coconut.isinstance(where, _coconut.abc.Sequence) and _coconut.len(where) == 2 and _coconut.bool():  #206 (line in Coconut source)
                raise _coconut.NotImplementedError  #206 (line in Coconut source)
            if _coconut.isinstance(where, int):  #209 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.typing.cast(int, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #209 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), _coconut.typing.cast(int, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #209 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #209 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #209 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #209 (line in Coconut source)
                _coconut_case_i_1 = where  #209 (line in Coconut source)
                return Vector(self.elements[_coconut_case_i_1])  #209 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #210 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #210 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #210 (line in Coconut source)
            _coconut_case_er_1 = where  #210 (line in Coconut source)
            return extract(self, _extractor(_coconut_case_er_1, rows(self)), All())  #210 (line in Coconut source)

        @_coconut.typing.overload  # type: ignore[override]  #198 (line in Coconut source)
        @_coconut_tco  # type: ignore[override]  #198 (line in Coconut source)
        def __getitem__(self, where: T.Any) -> T.Any:  # type: ignore[override]  #198 (line in Coconut source)

            _coconut_case_item_6 = where  #203 (line in Coconut source)
            if _coconut.bool():  #203 (line in Coconut source)
                _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_6, tuple)  #203 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #203 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_6) == 2  #203 (line in Coconut source)
                _coconut_case_item_7 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_7, int)  #203 (line in Coconut source)
                _coconut_case_item_8 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_8, int)  #203 (line in Coconut source)
                _coconut_case_i_0 = _coconut_case_item_7  #204 (line in Coconut source)
                j = _coconut_case_item_8  #204 (line in Coconut source)
                return (self.elements[_coconut_case_i_0][j])  #204 (line in Coconut source)
            _coconut_case_item_9 = where  #206 (line in Coconut source)
            if _coconut.bool():  #206 (line in Coconut source)
                _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
                _coconut_case_er_0 = ec = _coconut_sentinel  #206 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_9, tuple)  #206 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #206 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_9) == 2  #206 (line in Coconut source)
                return extract(  #206 (line in Coconut source)
                    self, _extractor(_coconut_case_er_0, rows(self)), _extractor(ec, cols(self)))  #207 (line in Coconut source)
            if _coconut.isinstance(where, int):  #209 (line in Coconut source)
                raise _coconut.NotImplementedError  #209 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #210 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #210 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #210 (line in Coconut source)
            _coconut_case_er_1 = where  #210 (line in Coconut source)
            return extract(self, _extractor(_coconut_case_er_1, rows(self)), All())  #210 (line in Coconut source)

        @_coconut_tco  # type: ignore[override]  #198 (line in Coconut source)
        def __getitem__(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  # type: ignore[override]  #198 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  # type: ignore[override]  #198 (line in Coconut source)
    else:  # type: ignore[override]  #198 (line in Coconut source)
        @_coconut_tco  # type: ignore[override]  #198 (line in Coconut source)
        @_coconut_match_params(('2 self, _coconut_match_arg_1', '0 self, i', '0 self, er'))  # type: ignore[override]  #198 (line in Coconut source)
        def __getitem__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # type: ignore[override]  #198 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  # type: ignore[override]  #198 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  # type: ignore[override]  #198 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  # type: ignore[override]  #198 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  # type: ignore[override]  #198 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  # type: ignore[override]  #198 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  # type: ignore[override]  #198 (line in Coconut source)
            if not _coconut_match_check_0:  #203 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #203 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #203 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_args[1], tuple):  #203 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[1]  #203 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and ((_coconut.isinstance)(_coconut_match_temp_0[0], int)):  #203 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_temp_0[0]  #203 (line in Coconut source)
                            if (_coconut.isinstance)(_coconut_match_temp_0[1], int):  #203 (line in Coconut source)
                                _coconut_match_set_name_j = _coconut_match_temp_0[1]  #203 (line in Coconut source)
                                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                                    _coconut_match_check_0 = True  #203 (line in Coconut source)
                if _coconut_match_check_0:  #203 (line in Coconut source)
                    self = _coconut_match_set_name_self  #203 (line in Coconut source)
                    i = _coconut_match_set_name_i  #203 (line in Coconut source)
                    j = _coconut_match_set_name_j  #203 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #203 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(self, (i `isinstance` int, j `isinstance` int) `isinstance` tuple)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)

                    return (self.elements[i][j])  #204 (line in Coconut source)

            if not _coconut_match_check_0:  #206 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #206 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #206 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_args[1], tuple):  #206 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[1]  #206 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #206 (line in Coconut source)
                            _coconut_match_set_name_er = _coconut_match_temp_1[0]  #206 (line in Coconut source)
                            _coconut_match_set_name_ec = _coconut_match_temp_1[1]  #206 (line in Coconut source)
                            if not _coconut_match_kwargs:  #206 (line in Coconut source)
                                _coconut_match_check_0 = True  #206 (line in Coconut source)
                if _coconut_match_check_0:  #206 (line in Coconut source)
                    self = _coconut_match_set_name_self  #206 (line in Coconut source)
                    er = _coconut_match_set_name_er  #206 (line in Coconut source)
                    ec = _coconut_match_set_name_ec  #206 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #206 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(self, (er, ec) `isinstance` tuple)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #206 (line in Coconut source)

                    return _coconut_tail_call_of(extract)(  #206 (line in Coconut source)
                        self, _extractor(er, rows(self)), _extractor(ec, cols(self)))  #207 (line in Coconut source)

            if not _coconut_match_check_0:  #209 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #209 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #209 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #209 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_3, int):  #209 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_3  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_0 = True  #209 (line in Coconut source)
                if _coconut_match_check_0:  #209 (line in Coconut source)
                    self = _coconut_match_set_name_self  #209 (line in Coconut source)
                    i = _coconut_match_set_name_i  #209 (line in Coconut source)

                    return Vector(self.elements[i])  #209 (line in Coconut source)

            if not _coconut_match_check_0:  #210 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #210 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("er" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #210 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("er")  #210 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_4  #210 (line in Coconut source)
                    _coconut_match_set_name_er = _coconut_match_temp_5  #210 (line in Coconut source)
                    if not _coconut_match_kwargs:  #210 (line in Coconut source)
                        _coconut_match_check_0 = True  #210 (line in Coconut source)
                if _coconut_match_check_0:  #210 (line in Coconut source)
                    self = _coconut_match_set_name_self  #210 (line in Coconut source)
                    er = _coconut_match_set_name_er  #210 (line in Coconut source)

                    return _coconut_tail_call_of(extract)(self, _extractor(er, rows(self)), All())  #210 (line in Coconut source)


            if _coconut_match_check_0 is False:  # type: ignore[override]  #198 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __getitem__', _coconut_match_args, _coconut_match_kwargs)  # type: ignore[override]  #198 (line in Coconut source)




    def __iter__(self) -> T.Iterator[Vector[_coconut_typevar_A_1]]:  #212 (line in Coconut source)
        return iter(toRows(self))  #212 (line in Coconut source)


    @_coconut_tco  #214 (line in Coconut source)
    def __len__(self) -> int:  #214 (line in Coconut source)
        return _coconut_tail_call_of(rows)(self)  #214 (line in Coconut source)


    def __contains__(self, x: object) -> bool:  #216 (line in Coconut source)
        return x in toRows(self)  #216 (line in Coconut source)


    @_coconut_tco  #218 (line in Coconut source)
    def count(self, x: T.Any) -> int:  #218 (line in Coconut source)
        return _coconut_tail_call_of(toRows(self).count)(x)  #218 (line in Coconut source)


    @_coconut_tco  #220 (line in Coconut source)
    def index(self, x: T.Any, *args: int) -> int:  #220 (line in Coconut source)
        return _coconut_tail_call_of(toRows(self).index)(x, *args)  #220 (line in Coconut source)


    def _over(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #222 (line in Coconut source)
        return Matrix(  #222 (line in Coconut source)
            tuple((tuple(map(func, xs)) for xs in self.elements)), self.width)  #223 (line in Coconut source)


    @_coconut_tco  #226 (line in Coconut source)
    def __bpZero__(self) -> T.Any:  #226 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(const(zero_like(_first_row(self))))  #226 (line in Coconut source)


    @_coconut_tco  #228 (line in Coconut source)
    def __bpOne__(self) -> T.Any:  #228 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(const(one_like(_first_row(self))))  #228 (line in Coconut source)


    def __bpAdd__(self, other: T.Any) -> T.Any:  #230 (line in Coconut source)
        return self + other  #230 (line in Coconut source)


    @_coconut_tco  #232 (line in Coconut source)
    def __bpWith__(self, where: T.Any, d: T.Any) -> T.Any:  #232 (line in Coconut source)
        """This matrix with d in place of self[where]."""  #233 (line in Coconut source)
        _coconut_where_places_0 = reshape(self.width, Vector(range(rows(self) * self.width)))  #237 (line in Coconut source)
        _coconut_where_chosen_0 = _coconut_where_places_0[where]  #238 (line in Coconut source)
        _coconut_where_new_0 = (  #239 (line in Coconut source)
            {_coconut_where_chosen_0: d}  #240 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_where_chosen_0, int)  #241 (line in Coconut source)
            else dict(zip(_elements(_coconut_where_chosen_0), _elements(d))))  #242 (line in Coconut source)

        return _coconut_tail_call_of(reshape_like)(  #234 (line in Coconut source)
            self, tuple((_coconut_where_new_0.get(i, x) for i, x in enumerate(flatten_(self)))))  #235 (line in Coconut source)


    @_coconut_tco  #245 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #245 (line in Coconut source)
        return _coconut_tail_call_of(cmap)(func, self)  #245 (line in Coconut source)


    @_coconut_tco  #247 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_1]:  #247 (line in Coconut source)
        return _coconut_tail_call_of(flatten_)(self)  #247 (line in Coconut source)


    @_coconut_tco  #249 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> T.Any:  #249 (line in Coconut source)
        """The product of matrices, in which a scalar scales the other one."""  #250 (line in Coconut source)
        if (1, 1) in (size(self), size(other)):  #253 (line in Coconut source)
            return self * other  #252 (line in Coconut source)
        return _coconut_tail_call_of(mXm)(self, other)  #254 (line in Coconut source)


    @_coconut_tco  #257 (line in Coconut source)
    def __mempty__(self) -> T.Any:  #257 (line in Coconut source)
        return _coconut_tail_call_of(scalar)(one_like(flatten_(self)))  #257 (line in Coconut source)


    def __show__(self) -> str:  #259 (line in Coconut source)
        return (f"({rows(self)}><{cols(self)})\n []"  #260 (line in Coconut source)
            if not self.elements or not self.width  #261 (line in Coconut source)
            else f"({rows(self)}><{cols(self)})\n [ "  #262 (line in Coconut source)
            + "\n , ".join(table(", ", [[show(x) for x in xs] for xs in self.elements]))  #263 (line in Coconut source)
            + " ]")  #264 (line in Coconut source)


    def __repr__(self) -> str:  #267 (line in Coconut source)
        return (f"({rows(self)} >< {cols(self)})({[*flatten_(self),]!r})")  #268 (line in Coconut source)


    @staticmethod  #271 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Matrix[T.Any], str])]:  #272 (line in Coconut source)
        found = re.match(r"\s*\(\s*(\d+)\s*><\s*(\d+)\s*\)\s*\[([^\]]*)\]", s)  #273 (line in Coconut source)
        return ([(((_coconut_op_U3e_U3c)(int(found[1]), int(found[2])))(  #277 (line in Coconut source)
                        (readElement(x) for x in found[3].split(",") if x.strip())),  #278 (line in Coconut source)
                    s[found.end():]),]  #280 (line in Coconut source)
            if found  #283 (line in Coconut source)
            else [])  #284 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elements', 'width'))  #274 (line in Coconut source)

if TYPE_CHECKING:  #288 (line in Coconut source)
    @_coconut_tco  #288 (line in Coconut source)
    def readElement(s: str) -> T.Any:  #288 (line in Coconut source)
        """An element, as Haskell shows it."""  #288 (line in Coconut source)

        if ":+" in s:  #291 (line in Coconut source)
            re_part, im_part = s.strip().split(":+")  #292 (line in Coconut source)
            return complex(float(readElement(re_part)), float(readElement(im_part)))  #293 (line in Coconut source)
        if "(" in s:  #294 (line in Coconut source)
            return readElement(s.replace("(", "").replace(")", ""))  #294 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and int  #296 (line in Coconut source)
        found = readMaybe(s, _coconut.Annotated['int', _coconut_type_expr_0])  #296 (line in Coconut source)
        _coconut_case_match_to_4 = found  #297 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #298 (line in Coconut source)
        if TYPE_CHECKING:  #298 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #298 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #298 (line in Coconut source)
            n = _coconut.unmatched  #298 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #298 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #298 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_6[0]  #298 (line in Coconut source)
                _coconut_case_match_check_4 = True  #298 (line in Coconut source)
        if _coconut_case_match_check_4:  #298 (line in Coconut source)
            n = _coconut_match_set_name_n  #298 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #298 (line in Coconut source)
            return n  #298 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #299 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #299 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #299 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #299 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #299 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #299 (line in Coconut source)
                return float(s)  #299 (line in Coconut source)


        if _coconut_case_match_check_4 is False:  #297 (line in Coconut source)
            if TYPE_CHECKING:  #297 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #297 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #297 (line in Coconut source)
                    _coconut.match_already_handled()  #297 (line in Coconut source)
                else:  #297 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #297 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #297 (line in Coconut source)

        raise _coconut_MatchError('match found:', _coconut_case_match_to_4)  #297 (line in Coconut source)

else:  #288 (line in Coconut source)
    @_coconut_tco  #288 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": 'T.Any'})  #288 (line in Coconut source)
    def readElement(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #288 (line in Coconut source)
        """An element, as Haskell shows it."""  #288 (line in Coconut source)
        while True:  #288 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #288 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #288 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #288 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #288 (line in Coconut source)
            if not _coconut_match_check_1:  #291 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #291 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #291 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_8  #291 (line in Coconut source)
                    if not _coconut_match_kwargs:  #291 (line in Coconut source)
                        _coconut_match_check_1 = True  #291 (line in Coconut source)
                if _coconut_match_check_1:  #291 (line in Coconut source)
                    s = _coconut_match_set_name_s  #291 (line in Coconut source)
                    if ":+" in s:  #291 (line in Coconut source)

                        re_part, im_part = s.strip().split(":+")  #292 (line in Coconut source)
                        return _coconut_tail_call_of(complex)(float(readElement(re_part)), float(readElement(im_part)))  #293 (line in Coconut source)
                    else:  #291 (line in Coconut source)
                        _coconut_match_check_1 = False  #291 (line in Coconut source)

            if not _coconut_match_check_1:  #294 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #294 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #294 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_9  #294 (line in Coconut source)
                    if not _coconut_match_kwargs:  #294 (line in Coconut source)
                        _coconut_match_check_1 = True  #294 (line in Coconut source)
                if _coconut_match_check_1:  #294 (line in Coconut source)
                    s = _coconut_match_set_name_s  #294 (line in Coconut source)
                    if "(" in s:  #294 (line in Coconut source)

                        try:  #294 (line in Coconut source)
                            _coconut_tre_check_0 = readElement is _coconut_recursive_func_1  #294 (line in Coconut source)
                        except _coconut.NameError:  #294 (line in Coconut source)
                            _coconut_tre_check_0 = False  #294 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #294 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (s.replace("(", "").replace(")", ""),), {}  #294 (line in Coconut source)
                            continue  #294 (line in Coconut source)
                        else:  #294 (line in Coconut source)
                            return _coconut_tail_call_of(readElement)(s.replace("(", "").replace(")", ""))  #294 (line in Coconut source)

                    else:  #294 (line in Coconut source)
                        _coconut_match_check_1 = False  #294 (line in Coconut source)

            if not _coconut_match_check_1:  #295 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #295 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #295 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_10  #295 (line in Coconut source)
                    if not _coconut_match_kwargs:  #295 (line in Coconut source)
                        _coconut_match_check_1 = True  #295 (line in Coconut source)
                if _coconut_match_check_1:  #295 (line in Coconut source)
                    s = _coconut_match_set_name_s  #295 (line in Coconut source)

                    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and int  #296 (line in Coconut source)
                    found = readMaybe(s, _coconut.Annotated['int', _coconut_type_expr_0])  #296 (line in Coconut source)
                    _coconut_case_match_to_4 = found  #297 (line in Coconut source)
                    _coconut_case_match_check_4 = False  # type: _coconut.bool  #298 (line in Coconut source)
                    if TYPE_CHECKING:  #298 (line in Coconut source)
                        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #298 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut.unmatched  #298 (line in Coconut source)
                        n = _coconut.unmatched  #298 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #298 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #298 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_6[0]  #298 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #298 (line in Coconut source)
                    if _coconut_case_match_check_4:  #298 (line in Coconut source)
                        n = _coconut_match_set_name_n  #298 (line in Coconut source)
                    if _coconut_case_match_check_4 is True:  #298 (line in Coconut source)
                        return n  #298 (line in Coconut source)
                    if _coconut_case_match_check_4 is False:  #299 (line in Coconut source)
                        if TYPE_CHECKING:  #299 (line in Coconut source)
                            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #299 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #299 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #299 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #299 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #299 (line in Coconut source)
                        if _coconut_case_match_check_4 is True:  #299 (line in Coconut source)
                            return float(s)  #299 (line in Coconut source)


                    if _coconut_case_match_check_4 is False:  #297 (line in Coconut source)
                        if TYPE_CHECKING:  #297 (line in Coconut source)
                            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #297 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #297 (line in Coconut source)
                                _coconut.match_already_handled()  #297 (line in Coconut source)
                            else:  #297 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_4)  #297 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_4)  #297 (line in Coconut source)

                    raise _coconut_MatchError('match found:', _coconut_case_match_to_4)  #297 (line in Coconut source)


            if _coconut_match_check_1 is False:  #288 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def readElement', _coconut_match_args, _coconut_match_kwargs)  #288 (line in Coconut source)
            return None  #288 (line in Coconut source)

    _coconut_recursive_func_1 = readElement  #288 (line in Coconut source)



def table(sep: str, cells: _coconut.typing.Sequence[_coconut.typing.Sequence[str]]) -> T.List[str]:  #302 (line in Coconut source)
    """Lines with columns that end at the same place."""  #303 (line in Coconut source)
    _coconut_where_widths_0 = [max(_coconut.map(len, column)) for column in zip(*cells)]  #307 (line in Coconut source)


    # Sizes:


    return [  #304 (line in Coconut source)
        sep.join((cell.rjust(n) for cell, n in zip(line, _coconut_where_widths_0))) for line in cells]  #305 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #302 (line in Coconut source)


def _first_row(m: Matrix[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #313 (line in Coconut source)
    return m.elements[0] if m.elements else ()  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_row)  #313 (line in Coconut source)


def rows(m: Matrix[T.Any]) -> int:  #316 (line in Coconut source)
    """
    rows :: Matrix t -> Int
    """  #319 (line in Coconut source)
    return len(m.elements)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rows)  #316 (line in Coconut source)


def cols(m: Matrix[T.Any]) -> int:  #323 (line in Coconut source)
    """
    cols :: Matrix t -> Int
    """  #326 (line in Coconut source)
    return m.width  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cols)  #323 (line in Coconut source)


if TYPE_CHECKING:  #330 (line in Coconut source)
    @_coconut.typing.overload  #330 (line in Coconut source)
    def size(x: Matrix[T.Any]) -> (_coconut.typing.Tuple[int, int]):  #330 (line in Coconut source)
        """
    size :: Container c t => c t -> IndexOf c
    -- how many elements a Vector has, or (rows, cols)
    """  #330 (line in Coconut source)

        if _coconut.isinstance(x, Matrix):  #337 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Matrix[T.Any], None)), Matrix) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Matrix, None)), _coconut.typing.cast(Matrix[T.Any], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #337 (line in Coconut source)
            _coconut_case_x_0 = x  #337 (line in Coconut source)
            return (len(_coconut_case_x_0.elements), _coconut_case_x_0.width)  #337 (line in Coconut source)
        raise _coconut.NotImplementedError  #338 (line in Coconut source)
    @_coconut.typing.overload  #330 (line in Coconut source)
    def size(x: Vector[T.Any]) -> int:  #330 (line in Coconut source)
        """
    size :: Container c t => c t -> IndexOf c
    -- how many elements a Vector has, or (rows, cols)
    """  #330 (line in Coconut source)

        if _coconut.isinstance(x, Matrix):  #337 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Vector[T.Any], None)), Matrix) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Matrix, None)), _coconut.typing.cast(Vector[T.Any], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #337 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Matrix[T.Any], None)), Matrix) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(Matrix[T.Any], None)), _coconut.typing.cast(Matrix, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #337 (line in Coconut source)
            _coconut_case_x_0 = x  #337 (line in Coconut source)
            return (len(_coconut_case_x_0.elements), _coconut_case_x_0.width)  #337 (line in Coconut source)
        return len(x)  #338 (line in Coconut source)


    def size(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #330 (line in Coconut source)
        """
    size :: Container c t => c t -> IndexOf c
    -- how many elements a Vector has, or (rows, cols)
    """  #330 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #330 (line in Coconut source)
else:  #330 (line in Coconut source)
    @_coconut_match_params('0 x')  #330 (line in Coconut source)
    def size(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #330 (line in Coconut source)
        """
    size :: Container c t => c t -> IndexOf c
    -- how many elements a Vector has, or (rows, cols)
    """  #330 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #330 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #330 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #330 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #330 (line in Coconut source)
        if not _coconut_match_check_2:  #337 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #337 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #337 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #337 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_11, Matrix):  #337 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #337 (line in Coconut source)
                    if not _coconut_match_kwargs:  #337 (line in Coconut source)
                        _coconut_match_check_2 = True  #337 (line in Coconut source)
            if _coconut_match_check_2:  #337 (line in Coconut source)
                x = _coconut_match_set_name_x  #337 (line in Coconut source)

                return (len(x.elements), x.width)  #337 (line in Coconut source)

        if not _coconut_match_check_2:  #338 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #338 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #338 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #338 (line in Coconut source)
                if not _coconut_match_kwargs:  #338 (line in Coconut source)
                    _coconut_match_check_2 = True  #338 (line in Coconut source)
            if _coconut_match_check_2:  #338 (line in Coconut source)
                x = _coconut_match_set_name_x  #338 (line in Coconut source)

                return len(x)  #338 (line in Coconut source)



        if _coconut_match_check_2 is False:  #330 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def size', _coconut_match_args, _coconut_match_kwargs)  #330 (line in Coconut source)




def shSize(m: Matrix[T.Any]) -> str:  #341 (line in Coconut source)
    return f"({rows(m)}><{cols(m)})"  #341 (line in Coconut source)


# From and to lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shSize)  #341 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #347 (line in Coconut source)

def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> Vector[_coconut_typevar_A_2]:  #347 (line in Coconut source)
    """
    fromList :: Storable a => [a] -> Vector a
    """  #350 (line in Coconut source)
    return Vector(alike(xs))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #347 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def vector(xs: _coconut.typing.Iterable[float]) -> Vector[float]:  #354 (line in Coconut source)
    """
    vector :: [R] -> Vector R
    -- fromList, where ints become floats
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(fromList)((float(x) if (_coconut.isinstance)(x, int) else x for x in xs))  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #354 (line in Coconut source)


def _coconut_op_U3e_U3c(r: int, c: int) -> T.Any:  #362 (line in Coconut source)
    """
    (><) :: Storable a => Int -> Int -> [a] -> Matrix a
    -- (2 >< 3)([1, 2, 3, 4, 5, 6]), which can also take the elements from an infinite iterator
    """  #366 (line in Coconut source)
    return _coconut_partial(_filled, r, c)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3c)  #362 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def _filled(r: int, c: int, xs: _coconut.typing.Iterable[T.Any]) -> Matrix[T.Any]:  #370 (line in Coconut source)
    """A matrix from its elements, row by row."""  #371 (line in Coconut source)
    _coconut_where_found_0 = alike(_coconut_iter_getitem(iter(xs), _coconut.slice(None, r * c)))  #377 (line in Coconut source)


    if len(_coconut_where_found_0) == r * c:  #374 (line in Coconut source)
        return Matrix(_chunks(c, _coconut_where_found_0, r), c)  #373 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"inconsistent list size = {len(_coconut_where_found_0)} in ({r}><{c})")  #375 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #370 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #380 (line in Coconut source)

def _chunks(c: int, xs: T.Tuple[_coconut_typevar_A_3, ...], r: int) -> T.Tuple[T.Tuple[_coconut_typevar_A_3, ...], ...]:  #380 (line in Coconut source)
    """r rows, of c elements each."""  #381 (line in Coconut source)
    return tuple((xs[i * c:(i + 1) * c] for i in range(r)))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunks)  #380 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def matrix(c: int, xs: _coconut.typing.Iterable[float]) -> Matrix[float]:  #385 (line in Coconut source)
    """
    matrix :: Int -> [R] -> Matrix R
    -- a matrix of floats with c columns
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(reshape)(c, vector(xs))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matrix)  #385 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #393 (line in Coconut source)

@_coconut_tco  #397 (line in Coconut source)
def reshape(c: int, v: Vector[_coconut_typevar_A_4]) -> Matrix[_coconut_typevar_A_4]:  #393 (line in Coconut source)
    """
    reshape :: Storable t => Int -> Vector t -> Matrix t
    -- a matrix with c columns, from its elements, row by row
    """  #397 (line in Coconut source)
    _coconut_case_match_to_5 = c  #398 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #399 (line in Coconut source)
    if TYPE_CHECKING:  #399 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #399 (line in Coconut source)
    if _coconut_case_match_to_5 == 0:  #399 (line in Coconut source)
        _coconut_case_match_check_5 = True  #399 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #399 (line in Coconut source)
        return Matrix((), 0)  #399 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #400 (line in Coconut source)
        if TYPE_CHECKING:  #400 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #400 (line in Coconut source)
            assert c not in (0,)  #400 (line in Coconut source)
        _coconut_case_match_check_5 = True  #400 (line in Coconut source)
        if _coconut_case_match_check_5 and not (len(v) % c == 0):  #400 (line in Coconut source)
            _coconut_case_match_check_5 = False  #400 (line in Coconut source)

        if _coconut_case_match_check_5 is True:  #400 (line in Coconut source)
            if TYPE_CHECKING:  #400 (line in Coconut source)
                assert len(v) % c == 0  #400 (line in Coconut source)
            return Matrix(_chunks(c, tuple(v), len(v) // c), c)  #400 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"reshape: {len(v)} elements don't fill rows of {c}")  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reshape)  #393 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #404 (line in Coconut source)

def flatten_(m: Matrix[_coconut_typevar_A_5]) -> Vector[_coconut_typevar_A_5]:  #404 (line in Coconut source)
    """
    flatten :: Element t => Matrix t -> Vector t
    -- all of the elements, row by row (flatten is a Coconut built-in)
    """  #408 (line in Coconut source)
    return Vector(flatten(m.elements))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatten_)  #404 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #412 (line in Coconut source)

@_coconut_tco  #415 (line in Coconut source)
def fromLists(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_6]]) -> Matrix[_coconut_typevar_A_6]:  #412 (line in Coconut source)
    """
    fromLists :: Element t => [[t]] -> Matrix t
    """  #415 (line in Coconut source)
    return _coconut_tail_call_of(fromRows)([Vector(xs) for xs in xss])  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLists)  #412 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #419 (line in Coconut source)

def toLists(m: Matrix[_coconut_typevar_A_7]) -> T.List[T.List[_coconut_typevar_A_7]]:  #419 (line in Coconut source)
    """
    toLists :: Element t => Matrix t -> [[t]]
    """  #422 (line in Coconut source)
    return [[*xs,] for xs in m.elements]  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLists)  #419 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #426 (line in Coconut source)

def fromRows(vs: _coconut.typing.Iterable[_coconut.typing.Sequence[_coconut_typevar_A_8]]) -> Matrix[_coconut_typevar_A_8]:  #426 (line in Coconut source)
    """
    fromRows :: Element t => [Vector t] -> Matrix t
    -- rows with one element are as long as they have to be
    """  #430 (line in Coconut source)
    found = [tuple(v) for v in vs]  #431 (line in Coconut source)
    sizes = {*map(len, found)} - {1}  #432 (line in Coconut source)
    if len(sizes) > 1:  #433 (line in Coconut source)
        raise ValueError("fromRows expects vectors with equal sizes (or singletons)")  #434 (line in Coconut source)
    width = [*sizes, 1 if found else 0][0]  #435 (line in Coconut source)
    elements = alike(flatten((v if len(v) == width else v * width for v in found)))  #436 (line in Coconut source)
    return Matrix(_chunks(width, elements, len(found)), width)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRows)  #426 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #440 (line in Coconut source)

def toRows(m: Matrix[_coconut_typevar_A_9]) -> T.List[Vector[_coconut_typevar_A_9]]:  #440 (line in Coconut source)
    """
    toRows :: Element t => Matrix t -> [Vector t]
    """  #443 (line in Coconut source)
    return [Vector(xs) for xs in m.elements]  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRows)  #440 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #447 (line in Coconut source)

@_coconut_tco  #450 (line in Coconut source)
def fromColumns(vs: _coconut.typing.Iterable[_coconut.typing.Sequence[_coconut_typevar_A_10]]) -> Matrix[_coconut_typevar_A_10]:  #447 (line in Coconut source)
    """
    fromColumns :: Element t => [Vector t] -> Matrix t
    """  #450 (line in Coconut source)
    return _coconut_tail_call_of(tr_)(fromRows(vs))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromColumns)  #447 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #454 (line in Coconut source)

@_coconut_tco  #457 (line in Coconut source)
def toColumns(m: Matrix[_coconut_typevar_A_11]) -> T.List[Vector[_coconut_typevar_A_11]]:  #454 (line in Coconut source)
    """
    toColumns :: Element t => Matrix t -> [Vector t]
    """  #457 (line in Coconut source)
    return _coconut_tail_call_of(toRows)(tr_(m))  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toColumns)  #454 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #461 (line in Coconut source)

def asRow(v: Vector[_coconut_typevar_A_12]) -> Matrix[_coconut_typevar_A_12]:  #461 (line in Coconut source)
    """
    asRow :: Storable a => Vector a -> Matrix a
    """  #464 (line in Coconut source)
    return Matrix((tuple(v),), len(v))  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asRow)  #461 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #468 (line in Coconut source)

def asColumn(v: Vector[_coconut_typevar_A_13]) -> Matrix[_coconut_typevar_A_13]:  #468 (line in Coconut source)
    """
    asColumn :: Storable a => Vector a -> Matrix a
    """  #471 (line in Coconut source)
    return Matrix(tuple(((x,) for x in v)), 1)  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asColumn)  #468 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def row(xs: _coconut.typing.Iterable[float]) -> Matrix[float]:  #475 (line in Coconut source)
    """
    row :: [Double] -> Matrix Double
    """  #478 (line in Coconut source)
    return _coconut_tail_call_of(asRow)(vector(xs))  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(row)  #475 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def col(xs: _coconut.typing.Iterable[float]) -> Matrix[float]:  #482 (line in Coconut source)
    """
    col :: [Double] -> Matrix Double
    """  #485 (line in Coconut source)
    return _coconut_tail_call_of(asColumn)(vector(xs))  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(col)  #482 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #489 (line in Coconut source)

@_coconut_tco  #492 (line in Coconut source)
def fromArray2D(a: Array[_coconut_typevar_A_14]) -> Matrix[_coconut_typevar_A_14]:  #489 (line in Coconut source)
    """
    fromArray2D :: Storable e => Array (Int, Int) e -> Matrix e
    """  #492 (line in Coconut source)
    (_coconut_where_r0_0, _coconut_where_c0_0), (_coconut_where_r1_0, _coconut_where_c1_0) = bounds(a)  #494 (line in Coconut source)


    # Transposing:


    return _coconut_tail_call_of(((_coconut_op_U3e_U3c)(_coconut_where_r1_0 - _coconut_where_r0_0 + 1, _coconut_where_c1_0 - _coconut_where_c0_0 + 1)))(elems(a))  #493 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromArray2D)  #489 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def tr_(x: T.Any) -> T.Any:  #500 (line in Coconut source)
    """
    tr' :: Transposable m mt => m -> mt
    -- a matrix's transpose, without taking the conjugates of complex numbers
    """  #504 (line in Coconut source)
    if (defines)(x, "__transpose__"):  #507 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__transpose__"))()  #506 (line in Coconut source)
    return Matrix(tuple(zip(*x.elements)) if x.elements else ((),) * x.width, rows(x))  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tr_)  #500 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def tr(x: T.Any) -> T.Any:  #512 (line in Coconut source)
    """
    tr :: Transposable m mt => m -> mt
    -- a matrix's transpose, or a complex one's conjugate transpose
    """  #516 (line in Coconut source)
    if (_coconut.isinstance)(x, Matrix):  #517 (line in Coconut source)
        return _coconut_tail_call_of(conj)(tr_(x))  #517 (line in Coconut source)
    return _coconut_tail_call_of(tr_)(x)  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tr)  #512 (line in Coconut source)


def _is_complex(x: T.Any) -> bool:  #520 (line in Coconut source)
    """Whether a Vector or Matrix has complex elements."""  #521 (line in Coconut source)
    return any(((_coconut.isinstance)(y, complex) for y in _first(x)))  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_complex)  #520 (line in Coconut source)


def _first(x: T.Any) -> _coconut.typing.Sequence[T.Any]:  #525 (line in Coconut source)
    """The first element of a Vector or Matrix, if it has any."""  #526 (line in Coconut source)
    return (x.elements[0] if x.elements else ())[:1] if (_coconut.isinstance)(x, Matrix) else x[:1]  #527 (line in Coconut source)


# What can be done to both vectors and matrices:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #525 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def conj(x: T.Any) -> T.Any:  #533 (line in Coconut source)
    """
    conj :: Container c e => c e -> c e
    """  #536 (line in Coconut source)
    if _is_complex(x):  #537 (line in Coconut source)
        return _coconut_tail_call_of(x._over)(((lambda _coconut_obj: _coconut_obj.conjugate()) if TYPE_CHECKING else _coconut.operator.methodcaller("conjugate")))  #537 (line in Coconut source)
    return x  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conj)  #533 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def cmap(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #540 (line in Coconut source)
    """
    cmap :: (Element b, Container c e) => (e -> b) -> c e -> c b
    """  #543 (line in Coconut source)
    if (_coconut.isinstance)(x, Matrix):  #546 (line in Coconut source)
        return _coconut_tail_call_of(reshape_like)(x, alike(map(func, flatten_(x))))  #545 (line in Coconut source)
    return Vector(alike(map(func, x)))  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmap)  #540 (line in Coconut source)


def reshape_like(m: Matrix[T.Any], xs: T.Tuple[T.Any, ...]) -> T.Any:  #551 (line in Coconut source)
    """A matrix of m's size, with other elements."""  #552 (line in Coconut source)
    return Matrix(_chunks(m.width, xs, rows(m)), m.width)  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reshape_like)  #551 (line in Coconut source)


@_coconut_tco  #556 (line in Coconut source)
def _elements(x: T.Any) -> _coconut.typing.Sequence[T.Any]:  #556 (line in Coconut source)
    """A Vector's or a Matrix's elements."""  #557 (line in Coconut source)
    if (_coconut.isinstance)(x, Matrix):  #558 (line in Coconut source)
        return _coconut_tail_call_of(flatten_)(x)  #558 (line in Coconut source)
    return x  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elements)  #556 (line in Coconut source)


def _place(x: T.Any, i: int) -> T.Any:  #561 (line in Coconut source)
    """Where the ith element of a Vector or Matrix is."""  #562 (line in Coconut source)
    return divmod(i, x.width) if (_coconut.isinstance)(x, Matrix) else i  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_place)  #561 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #566 (line in Coconut source)

def scalar(x: _coconut_typevar_A_15) -> Matrix[_coconut_typevar_A_15]:  #566 (line in Coconut source)
    """
    scalar :: Container c e => e -> c e
    -- a (1 >< 1) matrix, which a number by itself is turned into in arithmetic
    """  #570 (line in Coconut source)
    return Matrix(((x,),), 1)  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scalar)  #566 (line in Coconut source)


if TYPE_CHECKING:  #574 (line in Coconut source)
    @_coconut.typing.overload  #574 (line in Coconut source)
    def konst(x: T.Any, d: (_coconut.typing.Tuple[int, int])) -> Matrix[T.Any]:  #574 (line in Coconut source)
        """
    konst :: Konst e d c => e -> d -> c e
    -- konst(x, n) is a Vector with n of x, and konst(x, (r, c)) a Matrix
    """  #574 (line in Coconut source)

        if _coconut.isinstance(d, _coconut.abc.Sequence) and _coconut.len(d) == 2:  #581 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.abc.Sequence) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.list) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.tuple) or _coconut.sequence_fits(_coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #581 (line in Coconut source)
            r = d[0]  # pyright: ignore[reportGeneralTypeIssues]  #581 (line in Coconut source)
            c = d[1]  # pyright: ignore[reportGeneralTypeIssues]  #581 (line in Coconut source)
            return Matrix(((x,) * c,) * r, c)  #581 (line in Coconut source)
        raise _coconut.NotImplementedError  #582 (line in Coconut source)
    @_coconut.typing.overload  #574 (line in Coconut source)
    def konst(x: T.Any, d: int) -> Vector[T.Any]:  #574 (line in Coconut source)
        """
    konst :: Konst e d c => e -> d -> c e
    -- konst(x, n) is a Vector with n of x, and konst(x, (r, c)) a Matrix
    """  #574 (line in Coconut source)

        if _coconut.isinstance(d, _coconut.abc.Sequence) and _coconut.len(d) == 2:  #581 (line in Coconut source)
            raise _coconut.NotImplementedError  #581 (line in Coconut source)
        n = d  #582 (line in Coconut source)
        return Vector([x,] * n)  #582 (line in Coconut source)


    def konst(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #574 (line in Coconut source)
        """
    konst :: Konst e d c => e -> d -> c e
    -- konst(x, n) is a Vector with n of x, and konst(x, (r, c)) a Matrix
    """  #574 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #574 (line in Coconut source)
else:  #574 (line in Coconut source)
    @_coconut_match_params(('2 x, _coconut_match_arg_1', '0 x, n'))  #574 (line in Coconut source)
    def konst(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #574 (line in Coconut source)
        """
    konst :: Konst e d c => e -> d -> c e
    -- konst(x, n) is a Vector with n of x, and konst(x, (r, c)) a Matrix
    """  #574 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #574 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #574 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #574 (line in Coconut source)
        if not _coconut_match_check_3:  #581 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #581 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #581 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #581 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #581 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_13[0]  #581 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_13[1]  #581 (line in Coconut source)
                    if not _coconut_match_kwargs:  #581 (line in Coconut source)
                        _coconut_match_check_3 = True  #581 (line in Coconut source)
            if _coconut_match_check_3:  #581 (line in Coconut source)
                x = _coconut_match_set_name_x  #581 (line in Coconut source)
                r = _coconut_match_set_name_r  #581 (line in Coconut source)
                c = _coconut_match_set_name_c  #581 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #581 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, (r, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #581 (line in Coconut source)

                return Matrix(((x,) * c,) * r, c)  #581 (line in Coconut source)

        if not _coconut_match_check_3:  #582 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #582 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #582 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #582 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #582 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_15  #582 (line in Coconut source)
                if not _coconut_match_kwargs:  #582 (line in Coconut source)
                    _coconut_match_check_3 = True  #582 (line in Coconut source)
            if _coconut_match_check_3:  #582 (line in Coconut source)
                x = _coconut_match_set_name_x  #582 (line in Coconut source)
                n = _coconut_match_set_name_n  #582 (line in Coconut source)

                return Vector([x,] * n)  #582 (line in Coconut source)



        if _coconut_match_check_3 is False:  #574 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def konst', _coconut_match_args, _coconut_match_kwargs)  #574 (line in Coconut source)




if TYPE_CHECKING:  #585 (line in Coconut source)
    @_coconut.typing.overload  #585 (line in Coconut source)
    @_coconut_tco  #585 (line in Coconut source)
    def build(d: (_coconut.typing.Tuple[int, int]), func: _coconut.typing.Callable[[int, int], T.Any]) -> Matrix[T.Any]:  #585 (line in Coconut source)
        """
    build :: Build d f c e => d -> f -> c e
    -- build(n, f) is a Vector of f(0), f(1), …, and build((r, c), f) a Matrix of f(i, j)
    """  #585 (line in Coconut source)

        if _coconut.isinstance(d, _coconut.abc.Sequence) and _coconut.len(d) == 2:  #592 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.abc.Sequence) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.list) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.tuple) or _coconut.sequence_fits(_coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #592 (line in Coconut source)
            r = d[0]  # pyright: ignore[reportGeneralTypeIssues]  #592 (line in Coconut source)
            c = d[1]  # pyright: ignore[reportGeneralTypeIssues]  #592 (line in Coconut source)
            return ((_coconut_op_U3e_U3c)(r, c))((func(i, j) for i in range(r) for j in range(c)))  #592 (line in Coconut source)
        raise _coconut.NotImplementedError  #593 (line in Coconut source)
    @_coconut.typing.overload  #585 (line in Coconut source)
    @_coconut_tco  #585 (line in Coconut source)
    def build(d: int, func: _coconut.typing.Callable[[int], T.Any]) -> Vector[T.Any]:  #585 (line in Coconut source)
        """
    build :: Build d f c e => d -> f -> c e
    -- build(n, f) is a Vector of f(0), f(1), …, and build((r, c), f) a Matrix of f(i, j)
    """  #585 (line in Coconut source)

        if _coconut.isinstance(d, _coconut.abc.Sequence) and _coconut.len(d) == 2:  #592 (line in Coconut source)
            raise _coconut.NotImplementedError  #592 (line in Coconut source)
        n = d  #593 (line in Coconut source)
        return fromList(map(func, range(n)))  #593 (line in Coconut source)


    @_coconut_tco  #585 (line in Coconut source)
    def build(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #585 (line in Coconut source)
        """
    build :: Build d f c e => d -> f -> c e
    -- build(n, f) is a Vector of f(0), f(1), …, and build((r, c), f) a Matrix of f(i, j)
    """  #585 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #585 (line in Coconut source)
else:  #585 (line in Coconut source)
    @_coconut_tco  #585 (line in Coconut source)
    @_coconut_match_params(('1 _coconut_match_arg_0, func', '0 n, func'))  #585 (line in Coconut source)
    def build(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #585 (line in Coconut source)
        """
    build :: Build d f c e => d -> f -> c e
    -- build(n, f) is a Vector of f(0), f(1), …, and build((r, c), f) a Matrix of f(i, j)
    """  #585 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #585 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #585 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #585 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #585 (line in Coconut source)
        if not _coconut_match_check_4:  #592 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #592 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #592 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #592 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #592 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2):  #592 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_16[0]  #592 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_16[1]  #592 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_17  #592 (line in Coconut source)
                    if not _coconut_match_kwargs:  #592 (line in Coconut source)
                        _coconut_match_check_4 = True  #592 (line in Coconut source)
            if _coconut_match_check_4:  #592 (line in Coconut source)
                r = _coconut_match_set_name_r  #592 (line in Coconut source)
                c = _coconut_match_set_name_c  #592 (line in Coconut source)
                func = _coconut_match_set_name_func  #592 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #592 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((r, c), func)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #592 (line in Coconut source)

                return _coconut_tail_call_of(((_coconut_op_U3e_U3c)(r, c)))((func(i, j) for i in range(r) for j in range(c)))  #592 (line in Coconut source)

        if not _coconut_match_check_4:  #593 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #593 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #593 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #593 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #593 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_18  #593 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_19  #593 (line in Coconut source)
                if not _coconut_match_kwargs:  #593 (line in Coconut source)
                    _coconut_match_check_4 = True  #593 (line in Coconut source)
            if _coconut_match_check_4:  #593 (line in Coconut source)
                n = _coconut_match_set_name_n  #593 (line in Coconut source)
                func = _coconut_match_set_name_func  #593 (line in Coconut source)

                return _coconut_tail_call_of(fromList)(map(func, range(n)))  #593 (line in Coconut source)



        if _coconut_match_check_4 is False:  #585 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def build', _coconut_match_args, _coconut_match_kwargs)  #585 (line in Coconut source)




@_coconut_tco  #596 (line in Coconut source)
def ident_(n: int) -> Matrix[float]:  #596 (line in Coconut source)
    """
    ident :: (Num a, Element a) => Int -> Matrix a
    -- the (n >< n) identity (ident is a Coconut built-in)
    """  #600 (line in Coconut source)
    return _coconut_tail_call_of(diag)(konst(1.0, n))  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ident_)  #596 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #604 (line in Coconut source)

@_coconut_tco  #607 (line in Coconut source)
def diag(v: Vector[_coconut_typevar_A_16]) -> Matrix[_coconut_typevar_A_16]:  #604 (line in Coconut source)
    """
    diag :: (Num a, Element a) => Vector a -> Matrix a
    """  #607 (line in Coconut source)
    return _coconut_tail_call_of(diagRect)(zero_like(v), v, len(v), len(v))  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diag)  #604 (line in Coconut source)


@_coconut_tco  #611 (line in Coconut source)
def diagl(xs: _coconut.typing.Iterable[float]) -> Matrix[float]:  #611 (line in Coconut source)
    """
    diagl :: [Double] -> Matrix Double
    """  #614 (line in Coconut source)
    return _coconut_tail_call_of(diag)(vector(xs))  #615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diagl)  #611 (line in Coconut source)


@_coconut_tco  #618 (line in Coconut source)
def diagRect(z: T.Any, v: Vector[T.Any], r: int, c: int) -> Matrix[T.Any]:  #618 (line in Coconut source)
    """
    diagRect :: Storable t => t -> Vector t -> Int -> Int -> Matrix t
    -- an (r >< c) matrix with v on its diagonal, and z elsewhere
    """  #622 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut_op_U3e_U3c)(r, c)))(  #623 (line in Coconut source)
        (v[i] if i == j and i < len(v) else z for i in range(r) for j in range(c)))  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diagRect)  #618 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #628 (line in Coconut source)

def takeDiag(m: Matrix[_coconut_typevar_A_17]) -> Vector[_coconut_typevar_A_17]:  #628 (line in Coconut source)
    """
    takeDiag :: Element t => Matrix t -> Vector t
    """  #631 (line in Coconut source)
    return Vector((m.elements[i][i] for i in range(min(size(m)))))  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeDiag)  #628 (line in Coconut source)


@_coconut_tco  #635 (line in Coconut source)
def linspace(n: int, ends: (_coconut.typing.Tuple[T.Any, T.Any])) -> Vector[T.Any]:  #635 (line in Coconut source)
    """
    linspace :: (Fractional e, Container Vector e) => Int -> (e, e) -> Vector e
    -- n evenly spaced numbers, from one end to the other
    """  #639 (line in Coconut source)
    a, b = ends  #640 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(  #641 (line in Coconut source)
        [(a + b) / 2,] if n == 1 else [a + (b - a) / (n - 1) * i for i in range(n)])  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linspace)  #635 (line in Coconut source)


def range_(n: int) -> Vector[int]:  #646 (line in Coconut source)
    """
    range :: Int -> Vector I
    -- the indices from 0 to n - 1
    """  #650 (line in Coconut source)
    return Vector(range(n))  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(range_)  #646 (line in Coconut source)


def idxs(xs: _coconut.typing.Iterable[int]) -> Vector[int]:  #654 (line in Coconut source)
    """
    idxs :: [Int] -> Vector I
    """  #657 (line in Coconut source)
    return Vector(xs)  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(idxs)  #654 (line in Coconut source)


@_coconut_tco  #661 (line in Coconut source)
def assoc(d: T.Any, z: T.Any, found: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #661 (line in Coconut source)
    """
    assoc :: Container c e => IndexOf c -> e -> [(IndexOf c, e)] -> c e
    -- a Vector or Matrix of a size, with the elements at some places, and z everywhere else
    """  #665 (line in Coconut source)
    return _coconut_tail_call_of(accum)(konst(z, d), (lambda x, _old: x), found)  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assoc)  #661 (line in Coconut source)


@_coconut_tco  #669 (line in Coconut source)
def accum(x: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], found: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #669 (line in Coconut source)
    """
    accum :: Container c e => c e -> (e -> e -> e) -> [(IndexOf c, e)] -> c e
    -- with func(new, old) at each place that there's something new for
    """  #673 (line in Coconut source)
    before = _elements(x)  #674 (line in Coconut source)
    if TYPE_CHECKING:  #675 (line in Coconut source)
        _coconut_lambda_1 = (lambda acc, _coconut_lambda_arg_1: ([({**acc, k: func(y, acc[k] if k in acc else before[k])}) for [k, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #676 (line in Coconut source)
    else:  #675 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #675 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #675 (line in Coconut source)
            if TYPE_CHECKING:  #675 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut.unmatched  #675 (line in Coconut source)
                _coconut_match_set_name_k = _coconut.unmatched  #675 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #675 (line in Coconut source)
                acc = _coconut.unmatched  #676 (line in Coconut source)
                k = _coconut.unmatched  #676 (line in Coconut source)
                y = _coconut.unmatched  #676 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #675 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #675 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs)):  #675 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (k, y))', _coconut_match_args, _coconut_match_kwargs)  #675 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_match_args[0]  #675 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_args[1]  #675 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #675 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (k, y))', _coconut_match_args, _coconut_match_kwargs)  #675 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_match_temp_20[0]  #675 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_20[1]  #675 (line in Coconut source)
            if _coconut_match_kwargs:  #675 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (k, y))', _coconut_match_args, _coconut_match_kwargs)  #675 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #675 (line in Coconut source)
            k = _coconut_match_set_name_k  #675 (line in Coconut source)
            y = _coconut_match_set_name_y  #675 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #675 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (acc, (k, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #675 (line in Coconut source)
            return {**acc, k: func(y, acc[k] if k in acc else before[k])}  #676 (line in Coconut source)

    changes = reduce(  #675 (line in Coconut source)
        (((lambda acc, _coconut_lambda_arg_1: ([({**acc, k: func(y, acc[k] if k in acc else before[k])}) for [k, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #676 (line in Coconut source)
        [(k[0] * x.width + k[1] if (_coconut.isinstance)(k, tuple) else k, y) for k, y in found], {})  #677 (line in Coconut source)
    elements = alike((changes.get(i, y) for i, y in enumerate(before)))  #680 (line in Coconut source)
    if (_coconut.isinstance)(x, Matrix):  #681 (line in Coconut source)
        return _coconut_tail_call_of(reshape_like)(x, elements)  #681 (line in Coconut source)
    return Vector(elements)  #681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accum)  #669 (line in Coconut source)


if TYPE_CHECKING:  #684 (line in Coconut source)
    _coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #684 (line in Coconut source)
    @_coconut.typing.overload  #684 (line in Coconut source)
    def atIndex(x: Matrix[_coconut_typevar_A_18], i: (_coconut.typing.Tuple[int, int])) -> _coconut_typevar_A_18:  #684 (line in Coconut source)
        """
    atIndex :: Container c e => c e -> IndexOf c -> e
    """  #684 (line in Coconut source)

        _coconut_case_item_10 = i  #690 (line in Coconut source)
        if _coconut.isinstance(x, Matrix) and _coconut.bool():  #690 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Matrix[_coconut_typevar_A_18], None)), Matrix) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Matrix, None)), _coconut.typing.cast(Matrix[_coconut_typevar_A_18], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #690 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.abc.Sequence) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.list) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.tuple) or _coconut.sequence_fits(_coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #690 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence)  #690 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  #690 (line in Coconut source)
            _coconut_case_x_1 = x  #690 (line in Coconut source)
            _coconut_case_i_2 = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #690 (line in Coconut source)
            j = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #690 (line in Coconut source)
            return _coconut_case_x_1.elements[_coconut_case_i_2][j]  #690 (line in Coconut source)
        raise _coconut.NotImplementedError  #691 (line in Coconut source)
    @_coconut.typing.overload  #684 (line in Coconut source)
    def atIndex(x: Vector[_coconut_typevar_A_18], i: int) -> _coconut_typevar_A_18:  #684 (line in Coconut source)
        """
    atIndex :: Container c e => c e -> IndexOf c -> e
    """  #684 (line in Coconut source)

        _coconut_case_item_11 = i  #690 (line in Coconut source)
        if _coconut.isinstance(x, Matrix) and _coconut.bool():  #690 (line in Coconut source)
            raise _coconut.NotImplementedError  #690 (line in Coconut source)
        _coconut_case_x_2 = x  #691 (line in Coconut source)
        _coconut_case_i_3 = i  #691 (line in Coconut source)
        return tuple(_coconut_case_x_2)[_coconut_case_i_3]  #691 (line in Coconut source)


    def atIndex(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #684 (line in Coconut source)
        """
    atIndex :: Container c e => c e -> IndexOf c -> e
    """  #684 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #684 (line in Coconut source)
else:  #684 (line in Coconut source)
    @_coconut_match_params(('2 x, _coconut_match_arg_1', '0 x, i'))  #684 (line in Coconut source)
    def atIndex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #684 (line in Coconut source)
        """
    atIndex :: Container c e => c e -> IndexOf c -> e
    """  #684 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #684 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #684 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #684 (line in Coconut source)
        if not _coconut_match_check_5:  #690 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #690 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], Matrix):  #690 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #690 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #690 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2):  #690 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_21[0]  #690 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_21[1]  #690 (line in Coconut source)
                        if not _coconut_match_kwargs:  #690 (line in Coconut source)
                            _coconut_match_check_5 = True  #690 (line in Coconut source)
            if _coconut_match_check_5:  #690 (line in Coconut source)
                x = _coconut_match_set_name_x  #690 (line in Coconut source)
                i = _coconut_match_set_name_i  #690 (line in Coconut source)
                j = _coconut_match_set_name_j  #690 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #690 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x `isinstance` Matrix, (i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #690 (line in Coconut source)

                return x.elements[i][j]  #690 (line in Coconut source)

        if not _coconut_match_check_5:  #691 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #691 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #691 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #691 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #691 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_23  #691 (line in Coconut source)
                if not _coconut_match_kwargs:  #691 (line in Coconut source)
                    _coconut_match_check_5 = True  #691 (line in Coconut source)
            if _coconut_match_check_5:  #691 (line in Coconut source)
                x = _coconut_match_set_name_x  #691 (line in Coconut source)
                i = _coconut_match_set_name_i  #691 (line in Coconut source)

                return tuple(x)[i]  #691 (line in Coconut source)



        if _coconut_match_check_5 is False:  #684 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def atIndex[A]', _coconut_match_args, _coconut_match_kwargs)  #684 (line in Coconut source)




@_coconut_tco  #694 (line in Coconut source)
def _extreme(name: str, pick: T.Any, x: T.Any) -> T.Any:  #694 (line in Coconut source)
    """Where the first greatest or least element is (by its magnitude, for complex ones)."""  #695 (line in Coconut source)
    found = _elements(x)  #696 (line in Coconut source)
    if not found:  #697 (line in Coconut source)
        raise ValueError(f"{name} of empty {type(x).__name__}")  #698 (line in Coconut source)
    keys = [*map(abs, found),] if _is_complex(x) else found  #699 (line in Coconut source)
    return _coconut_tail_call_of(_place)(x, pick(range(len(keys)), key=keys.__getitem__))  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extreme)  #694 (line in Coconut source)


@_coconut_tco  #703 (line in Coconut source)
def maxIndex(x: T.Any) -> T.Any:  #703 (line in Coconut source)
    """
    maxIndex :: Container c e => c e -> IndexOf c
    """  #706 (line in Coconut source)
    return _coconut_tail_call_of(_extreme)("maxIndex", max, x)  #707 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxIndex)  #703 (line in Coconut source)


@_coconut_tco  #710 (line in Coconut source)
def minIndex(x: T.Any) -> T.Any:  #710 (line in Coconut source)
    """
    minIndex :: Container c e => c e -> IndexOf c
    """  #713 (line in Coconut source)
    return _coconut_tail_call_of(_extreme)("minIndex", min, x)  #714 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minIndex)  #710 (line in Coconut source)


@_coconut_tco  #717 (line in Coconut source)
def maxElement(x: T.Any) -> T.Any:  #717 (line in Coconut source)
    """
    maxElement :: Container c e => c e -> e
    """  #720 (line in Coconut source)
    return _coconut_tail_call_of(atIndex)(x, _extreme("maxElement", max, x))  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxElement)  #717 (line in Coconut source)


@_coconut_tco  #724 (line in Coconut source)
def minElement(x: T.Any) -> T.Any:  #724 (line in Coconut source)
    """
    minElement :: Container c e => c e -> e
    """  #727 (line in Coconut source)
    return _coconut_tail_call_of(atIndex)(x, _extreme("minElement", min, x))  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minElement)  #724 (line in Coconut source)


def sumElements(x: T.Any) -> T.Any:  #731 (line in Coconut source)
    """
    sumElements :: Container c e => c e -> e
    """  #734 (line in Coconut source)
    _coconut_where_found_1 = _elements(x)  #736 (line in Coconut source)


    return sum(_coconut_where_found_1, zero_like(_coconut_where_found_1))  #735 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumElements)  #731 (line in Coconut source)


def prodElements(x: T.Any) -> T.Any:  #739 (line in Coconut source)
    """
    prodElements :: Container c e => c e -> e
    """  #742 (line in Coconut source)
    _coconut_where_found_2 = _elements(x)  #744 (line in Coconut source)


    return reduce((_coconut.operator.mul), _coconut_where_found_2, one_like(_coconut_where_found_2))  #743 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(prodElements)  #739 (line in Coconut source)


@_coconut_tco  #747 (line in Coconut source)
def step(x: T.Any) -> T.Any:  #747 (line in Coconut source)
    """
    step :: (Ord e, Container c e) => c e -> c e
    -- 1 where an element is greater than 0, and 0 elsewhere
    """  #751 (line in Coconut source)
    found = _elements(x)  #752 (line in Coconut source)
    zero = zero_like(found)  #753 (line in Coconut source)
    return _coconut_tail_call_of(x._over)(lambda y: zero + (y > zero))  #754 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(step)  #747 (line in Coconut source)


@_coconut_tco  #757 (line in Coconut source)
def cond(a: T.Any, b: T.Any, l: T.Any, e: T.Any, g: T.Any) -> T.Any:  #757 (line in Coconut source)
    """
    cond :: (Ord e, Container c e, Container c x) => c e -> c e -> c x -> c x -> c x -> c x
    -- what l has where a is less than b, what e has where they're equal, and g elsewhere
    """  #761 (line in Coconut source)
    found = [as_matrix(x) for x in (a, b, l, e, g)]  #762 (line in Coconut source)
    chosen = [  #763 (line in Coconut source)
        alike(  #764 (line in Coconut source)
            (z if x < y else u if x == y else w for x, y, z, u, w in zip(*line)))  #765 (line in Coconut source)
        for line in zip(*(m.elements for m in _conformed(found)))]  #767 (line in Coconut source)
    result = fromLists(chosen)  #769 (line in Coconut source)
    if any(((_coconut.isinstance)(x, Vector) for x in (a, b, l, e, g))):  #772 (line in Coconut source)
        return _coconut_tail_call_of(flatten_)(result)  #771 (line in Coconut source)
    return result  #772 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cond)  #757 (line in Coconut source)


@_coconut_tco  #777 (line in Coconut source)
def as_matrix(x: T.Any) -> T.Any:  #777 (line in Coconut source)
    """A matrix, from one, or a number, or a Vector (as a row)."""  #778 (line in Coconut source)
    if (_coconut.isinstance)(x, Matrix):  #779 (line in Coconut source)
        return x  #779 (line in Coconut source)
    if (_coconut.isinstance)(x, Vector):  #779 (line in Coconut source)
        return _coconut_tail_call_of(asRow)(x)  #779 (line in Coconut source)
    return _coconut_tail_call_of(scalar)(x)  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(as_matrix)  #777 (line in Coconut source)


def find(pred: _coconut.typing.Callable[[T.Any], bool], x: T.Any) -> T.List[T.Any]:  #782 (line in Coconut source)
    """
    find :: Container c e => (e -> Bool) -> c e -> [IndexOf c]
    """  #785 (line in Coconut source)
    return [_place(x, i) for i, y in enumerate(_elements(x)) if pred(y)]  #786 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #782 (line in Coconut source)


@_coconut_tco  #789 (line in Coconut source)
def cmod(m: int, x: T.Any) -> T.Any:  #789 (line in Coconut source)
    """
    cmod :: (Integral e, Container c e) => e -> c e -> c e
    """  #792 (line in Coconut source)
    if m:  #793 (line in Coconut source)
        return _coconut_tail_call_of(x._over)((_coconut_complex_partial(_coconut.operator.mod, {1: m}, 2, ())))  #793 (line in Coconut source)
    return _coconut_tail_call_of(error)("cmod 0")  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmod)  #789 (line in Coconut source)


@_coconut_tco  #796 (line in Coconut source)
def arctan2(y: T.Any, x: T.Any) -> T.Any:  #796 (line in Coconut source)
    """
    arctan2 :: (Fractional e, Container c e) => c e -> c e -> c e
    """  #799 (line in Coconut source)
    return _coconut_tail_call_of(y._arithmetic)(_atan2, x)  #800 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arctan2)  #796 (line in Coconut source)


@_coconut_tco  #803 (line in Coconut source)
def toInt(x: T.Any) -> T.Any:  #803 (line in Coconut source)
    """
    toInt :: Container c e => c e -> c I
    """  #806 (line in Coconut source)
    return _coconut_tail_call_of(x._over)(lambda y: int(y.real))  #807 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toInt)  #803 (line in Coconut source)


@_coconut_tco  #810 (line in Coconut source)
def fromInt(x: T.Any) -> T.Any:  #810 (line in Coconut source)
    """
    fromInt :: Container c e => c I -> c e
    -- as floats
    """  #814 (line in Coconut source)
    return _coconut_tail_call_of(x._over)(float)  #815 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromInt)  #810 (line in Coconut source)


toZ = toInt  #: toZ :: Container c e => c e -> c Z  #818 (line in Coconut source)
fromZ = fromInt  #: fromZ :: Container c e => c Z -> c e  #819 (line in Coconut source)


@_coconut_tco  #822 (line in Coconut source)
def roundVector(v: T.Any) -> T.Any:  #822 (line in Coconut source)
    """
    roundVector :: Vector Double -> Vector Double
    """  #825 (line in Coconut source)
    return _coconut_tail_call_of(v._over)(lambda x: float(round(x)))  #826 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundVector)  #822 (line in Coconut source)


@_coconut_tco  #829 (line in Coconut source)
def complex_(x: T.Any) -> T.Any:  #829 (line in Coconut source)
    """
    complex :: Complexable c => c t -> c (ComplexOf t)
    """  #832 (line in Coconut source)
    return _coconut_tail_call_of(x._over)(complex)  #833 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complex_)  #829 (line in Coconut source)


@_coconut_tco  #836 (line in Coconut source)
def toComplex(parts: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.Any:  #836 (line in Coconut source)
    """
    toComplex :: (Complexable c, RealElement t) => (c t, c t) -> c (Complex t)
    """  #839 (line in Coconut source)
    return _coconut_tail_call_of(parts[0]._arithmetic)(complex, parts[1])  #840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toComplex)  #836 (line in Coconut source)


def fromComplex(x: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #843 (line in Coconut source)
    """
    fromComplex :: (Complexable c, RealElement t) => c (Complex t) -> (c t, c t)
    """  #846 (line in Coconut source)
    return (x._over(((lambda _coconut_obj: _coconut_obj.real) if TYPE_CHECKING else _coconut.operator.attrgetter("real"))), x._over(((lambda _coconut_obj: _coconut_obj.imag) if TYPE_CHECKING else _coconut.operator.attrgetter("imag"))))  #847 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromComplex)  #843 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #850 (line in Coconut source)

def sortVector(v: Vector[_coconut_typevar_A_19]) -> Vector[_coconut_typevar_A_19]:  #850 (line in Coconut source)
    """
    sortVector :: (Ord t, Element t) => Vector t -> Vector t
    """  #853 (line in Coconut source)
    return Vector(sorted(T.cast(T.Any, v)))  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortVector)  #850 (line in Coconut source)


def sortIndex(v: Vector[T.Any]) -> Vector[int]:  #857 (line in Coconut source)
    """
    sortIndex :: (Ord t, Element t) => Vector t -> Vector I
    -- where each element of the sorted vector is
    """  #861 (line in Coconut source)
    return Vector(sorted(range(len(v)), key=v.__getitem__))  #862 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortIndex)  #857 (line in Coconut source)


def scale(x: T.Any, y: T.Any) -> T.Any:  #865 (line in Coconut source)
    """
    scale :: Linear t c => t -> c t -> c t
    """  #868 (line in Coconut source)
    return x * y  #869 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #865 (line in Coconut source)


def add(x: T.Any, y: T.Any) -> T.Any:  #872 (line in Coconut source)
    """
    add :: Additive c => c -> c -> c
    """  #875 (line in Coconut source)
    return x + y  #876 (line in Coconut source)


# Parts of vectors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #872 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #882 (line in Coconut source)

@_coconut_tco  #886 (line in Coconut source)
def subVector(start: int, n: int, v: Vector[_coconut_typevar_A_20]) -> Vector[_coconut_typevar_A_20]:  #882 (line in Coconut source)
    """
    subVector :: Storable t => Int -> Int -> Vector t -> Vector t
    -- n elements from a start
    """  #886 (line in Coconut source)
    if 0 <= start and 0 <= n and start + n <= len(v):  #889 (line in Coconut source)
        return Vector(tuple(v)[start:start + n])  #888 (line in Coconut source)
    return _coconut_tail_call_of(error)("subVector out of range")  #890 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subVector)  #882 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #894 (line in Coconut source)

def takesV(ns: _coconut.typing.Sequence[int], v: Vector[_coconut_typevar_A_21]) -> T.List[Vector[_coconut_typevar_A_21]]:  #894 (line in Coconut source)
    """
    takesV :: Storable t => [Int] -> Vector t -> [Vector t]
    -- pieces of some lengths, one after another
    """  #898 (line in Coconut source)
    return [  #899 (line in Coconut source)
        subVector(start, n, v) for start, n in zip(scan((_coconut.operator.add), ns, 0), ns)]  #900 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takesV)  #894 (line in Coconut source)


def vjoin(vs: _coconut.typing.Iterable[Vector[T.Any]]) -> Vector[T.Any]:  #904 (line in Coconut source)
    """
    vjoin :: Storable t => [Vector t] -> Vector t
    """  #907 (line in Coconut source)
    return Vector(alike(flatten(vs)))  #908 (line in Coconut source)


# Parts of matrices:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vjoin)  #904 (line in Coconut source)


class _coconut_union_Extractor(_coconut.union_base):  #914 (line in Coconut source)
    """
    data Extractor
    -- which rows or columns to take: All(), Range(from, step, to), whose ends are both in it,
    --  Pos(indices), PosCyc(indices, which go around), or some at the start or the end
    """  #919 (line in Coconut source)
    __slots__ = ()  #914 (line in Coconut source)
    if TYPE_CHECKING:  #914 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[All], _coconut.typing.Type[Range], _coconut.typing.Type[Pos], _coconut.typing.Type[PosCyc], _coconut.typing.Type[Take], _coconut.typing.Type[TakeLast], _coconut.typing.Type[Drop], _coconut.typing.Type[DropLast]], ...]]'  #914 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Extractor]]'  #914 (line in Coconut source)
    else:  #914 (line in Coconut source)
        _coconut_union_variants = ('All', 'Range', 'Pos', 'PosCyc', 'Take', 'TakeLast', 'Drop', 'DropLast')  #914 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Extractor = _coconut.class_named(_coconut_py_str('Extractor'))(_coconut_union_Extractor)  #914 (line in Coconut source)
class All(_coconut_union_Extractor, _coconut.collections.namedtuple("All", ()), _coconut.union_variant):  #920 (line in Coconut source)
    __slots__ = ()  #920 (line in Coconut source)
    _coconut_is_data = True  #920 (line in Coconut source)
    __match_args__ = ()  #920 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #920 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #920 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #920 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #920 (line in Coconut source)
    def __eq__(self, other):  #920 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #920 (line in Coconut source)
    def __hash__(self):  #920 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #920 (line in Coconut source)
    if not TYPE_CHECKING:  #920 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #920 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #920 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #920 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #920 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #920 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #920 (line in Coconut source)

class Range(_coconut_union_Extractor, _coconut.NamedTuple("Range", [("start", 'int'), ("step", 'int'), ("stop", 'int')]), _coconut.union_variant):  #921 (line in Coconut source)
    __slots__ = ()  #921 (line in Coconut source)
    _coconut_is_data = True  #921 (line in Coconut source)
    __match_args__ = ('start', 'step', 'stop')  #921 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #921 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #921 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #921 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #921 (line in Coconut source)
    def __eq__(self, other):  #921 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #921 (line in Coconut source)
    def __hash__(self):  #921 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #921 (line in Coconut source)
    if not TYPE_CHECKING:  #921 (line in Coconut source)
        start: int  #921 (line in Coconut source)
        step: int  #921 (line in Coconut source)
        stop: int  #921 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #921 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #921 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #921 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #921 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #921 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, step, stop,) = _coconut.data_field_getters(3)  #921 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #921 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'step', 'stop'))  #921 (line in Coconut source)
class Pos(_coconut_union_Extractor, _coconut.NamedTuple("Pos", [("indices", '_coconut.typing.Sequence[int]')]), _coconut.union_variant):  #922 (line in Coconut source)
    __slots__ = ()  #922 (line in Coconut source)
    _coconut_is_data = True  #922 (line in Coconut source)
    __match_args__ = ('indices',)  #922 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #922 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #922 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #922 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #922 (line in Coconut source)
    def __eq__(self, other):  #922 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #922 (line in Coconut source)
    def __hash__(self):  #922 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #922 (line in Coconut source)
    if not TYPE_CHECKING:  #922 (line in Coconut source)
        indices: _coconut.typing.Sequence[int]  #922 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #922 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #922 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #922 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #922 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #922 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indices,) = _coconut.data_field_getters(1)  #922 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #922 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indices',))  #922 (line in Coconut source)
class PosCyc(_coconut_union_Extractor, _coconut.NamedTuple("PosCyc", [("indices", '_coconut.typing.Sequence[int]')]), _coconut.union_variant):  #923 (line in Coconut source)
    __slots__ = ()  #923 (line in Coconut source)
    _coconut_is_data = True  #923 (line in Coconut source)
    __match_args__ = ('indices',)  #923 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #923 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #923 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #923 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #923 (line in Coconut source)
    def __eq__(self, other):  #923 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #923 (line in Coconut source)
    def __hash__(self):  #923 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #923 (line in Coconut source)
    if not TYPE_CHECKING:  #923 (line in Coconut source)
        indices: _coconut.typing.Sequence[int]  #923 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #923 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #923 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #923 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #923 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #923 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indices,) = _coconut.data_field_getters(1)  #923 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #923 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indices',))  #923 (line in Coconut source)
class Take(_coconut_union_Extractor, _coconut.NamedTuple("Take", [("n", 'int')]), _coconut.union_variant):  #924 (line in Coconut source)
    __slots__ = ()  #924 (line in Coconut source)
    _coconut_is_data = True  #924 (line in Coconut source)
    __match_args__ = ('n',)  #924 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #924 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #924 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #924 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #924 (line in Coconut source)
    def __eq__(self, other):  #924 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #924 (line in Coconut source)
    def __hash__(self):  #924 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #924 (line in Coconut source)
    if not TYPE_CHECKING:  #924 (line in Coconut source)
        n: int  #924 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #924 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #924 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #924 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #924 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #924 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #924 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #924 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #924 (line in Coconut source)
class TakeLast(_coconut_union_Extractor, _coconut.NamedTuple("TakeLast", [("n", 'int')]), _coconut.union_variant):  #925 (line in Coconut source)
    __slots__ = ()  #925 (line in Coconut source)
    _coconut_is_data = True  #925 (line in Coconut source)
    __match_args__ = ('n',)  #925 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #925 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #925 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #925 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #925 (line in Coconut source)
    def __eq__(self, other):  #925 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #925 (line in Coconut source)
    def __hash__(self):  #925 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #925 (line in Coconut source)
    if not TYPE_CHECKING:  #925 (line in Coconut source)
        n: int  #925 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #925 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #925 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #925 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #925 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #925 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #925 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #925 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #925 (line in Coconut source)
class Drop(_coconut_union_Extractor, _coconut.NamedTuple("Drop", [("n", 'int')]), _coconut.union_variant):  #926 (line in Coconut source)
    __slots__ = ()  #926 (line in Coconut source)
    _coconut_is_data = True  #926 (line in Coconut source)
    __match_args__ = ('n',)  #926 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #926 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #926 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #926 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #926 (line in Coconut source)
    def __eq__(self, other):  #926 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #926 (line in Coconut source)
    def __hash__(self):  #926 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #926 (line in Coconut source)
    if not TYPE_CHECKING:  #926 (line in Coconut source)
        n: int  #926 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #926 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #926 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #926 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #926 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #926 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #926 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #926 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #926 (line in Coconut source)
class DropLast(_coconut_union_Extractor, _coconut.NamedTuple("DropLast", [("n", 'int')]), _coconut.union_variant):  #927 (line in Coconut source)
    __slots__ = ()  #927 (line in Coconut source)
    _coconut_is_data = True  #927 (line in Coconut source)
    __match_args__ = ('n',)  #927 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #927 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #927 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #927 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #927 (line in Coconut source)
    def __eq__(self, other):  #927 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #927 (line in Coconut source)
    def __hash__(self):  #927 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #927 (line in Coconut source)
    if not TYPE_CHECKING:  #927 (line in Coconut source)
        n: int  #927 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #927 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #927 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #927 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #927 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #927 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #927 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #927 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #927 (line in Coconut source)


if TYPE_CHECKING:  #914 (line in Coconut source)
    Extractor: _coconut.typing.TypeAlias = All | Range | Pos | PosCyc | Take | TakeLast | Drop | DropLast  #914 (line in Coconut source)
else:  #914 (line in Coconut source)
    _coconut_union_Extractor.__union_variants__ = (All, Range, Pos, PosCyc, Take, TakeLast, Drop, DropLast)  #914 (line in Coconut source)
    _coconut_union_Extractor.__union__ = _coconut_union_Extractor  #914 (line in Coconut source)
    Extractor = _coconut_union_Extractor  #914 (line in Coconut source)

def _extractor(x: T.Any, n: int) -> Extractor:  #930 (line in Coconut source)
    """What to take from n rows or columns, which a slice or a list of indices can say too."""  #931 (line in Coconut source)
    return (  #932 (line in Coconut source)
        x  #933 (line in Coconut source)
        if (_coconut.isinstance)(x, Extractor)  #934 (line in Coconut source)
        else Pos(range(n)[x])  #935 (line in Coconut source)
        if (_coconut.isinstance)(x, slice)  #936 (line in Coconut source)
        else Pos([x,] if (_coconut.isinstance)(x, int) else [*x,]))  #937 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extractor)  #930 (line in Coconut source)


if TYPE_CHECKING:  #941 (line in Coconut source)
    @_coconut_tco  #941 (line in Coconut source)
    def _indices(x: Extractor, n: int) -> _coconut.typing.Optional[_coconut.typing.Sequence[int]]:  #941 (line in Coconut source)
        """Which of n rows or columns to take, if they're all there."""  #941 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #941 (line in Coconut source)
            if _coconut.isinstance(x, All) or _coconut.isinstance(x, Range) or _coconut.isinstance(x, Pos) or _coconut.isinstance(x, PosCyc) or _coconut.isinstance(x, Take) or _coconut.isinstance(x, TakeLast) or _coconut.isinstance(x, Drop) or _coconut.isinstance(x, DropLast):  #941 (line in Coconut source)
                pass  #941 (line in Coconut source)
            else:  #941 (line in Coconut source)
                _coconut.match_must_be_total(x)  #941 (line in Coconut source)
        if _coconut.isinstance(x, All):  #944 (line in Coconut source)
            return range(n)  #944 (line in Coconut source)
        if _coconut.isinstance(x, Range):  #945 (line in Coconut source)
            a = x.start  #945 (line in Coconut source)
            s = x.step  #945 (line in Coconut source)
            b = x.stop  #945 (line in Coconut source)
            return _indices(  #945 (line in Coconut source)
                Pos(  #946 (line in Coconut source)
                    range(a, b + (1 if s > 0 else -1), s)  #947 (line in Coconut source)
                    if s  #948 (line in Coconut source)
                    else error("Range with a step of 0")),  #949 (line in Coconut source)
                n)  #951 (line in Coconut source)
        if _coconut.isinstance(x, Pos):  #953 (line in Coconut source)
            _coconut_case_found_0 = x.indices  #953 (line in Coconut source)
            return _coconut_case_found_0 if not _coconut_case_found_0 or (min(_coconut_case_found_0) >= 0 and max(_coconut_case_found_0) < n) else None  #954 (line in Coconut source)
        if _coconut.isinstance(x, PosCyc):  #955 (line in Coconut source)
            _coconut_case_found_1 = x.indices  #955 (line in Coconut source)
            return [i % n for i in _coconut_case_found_1] if n else []  #955 (line in Coconut source)
        if _coconut.isinstance(x, Take):  #956 (line in Coconut source)
            _coconut_case_k_0 = x.n  #956 (line in Coconut source)
            return range(max(0, min(_coconut_case_k_0, n)))  #956 (line in Coconut source)
        if _coconut.isinstance(x, TakeLast):  #957 (line in Coconut source)
            _coconut_case_k_1 = x.n  #957 (line in Coconut source)
            return range(max(0, n - _coconut_case_k_1), n)  #957 (line in Coconut source)
        if _coconut.isinstance(x, Drop):  #958 (line in Coconut source)
            _coconut_case_k_2 = x.n  #958 (line in Coconut source)
            return range(max(0, min(_coconut_case_k_2, n)), n)  #958 (line in Coconut source)
        if _coconut.isinstance(x, DropLast):  #959 (line in Coconut source)
            _coconut_case_k_3 = x.n  #959 (line in Coconut source)
            return range(max(0, n - _coconut_case_k_3))  #959 (line in Coconut source)


        raise _coconut.NotImplementedError  #941 (line in Coconut source)
else:  #941 (line in Coconut source)
    @_coconut_tco  #941 (line in Coconut source)
    @_coconut_match_params('1 x, n', {"x": 'Extractor', "n": 'int', "return": '_coconut.typing.Optional[_coconut.typing.Sequence[int]]'})  #941 (line in Coconut source)
    def _indices(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #941 (line in Coconut source)
        """Which of n rows or columns to take, if they're all there."""  #941 (line in Coconut source)
        while True:  #941 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #941 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #941 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #941 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #941 (line in Coconut source)
            if not _coconut_match_check_6:  #944 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #944 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #944 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #944 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #944 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, All):  #944 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is All and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, All, 'All', 0)  #944 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_25  #944 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #944 (line in Coconut source)
                            if not _coconut_match_kwargs:  #944 (line in Coconut source)
                                _coconut_match_check_6 = True  #944 (line in Coconut source)
                if _coconut_match_check_6:  #944 (line in Coconut source)
                    n = _coconut_match_set_name_n  #944 (line in Coconut source)

                    return range(n)  #944 (line in Coconut source)

            if not _coconut_match_check_6:  #945 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #945 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #945 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #945 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #945 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, Range):  #945 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Range and _coconut.len(_coconut_match_temp_27) == 3 else _coconut_match_data_fields(_coconut_match_temp_27, Range, 'Range', 3)  #945 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_28  #945 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #945 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_29[0]  #945 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_29[1]  #945 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_29[2]  #945 (line in Coconut source)
                            if not _coconut_match_kwargs:  #945 (line in Coconut source)
                                _coconut_match_check_6 = True  #945 (line in Coconut source)
                if _coconut_match_check_6:  #945 (line in Coconut source)
                    a = _coconut_match_set_name_a  #945 (line in Coconut source)
                    s = _coconut_match_set_name_s  #945 (line in Coconut source)
                    b = _coconut_match_set_name_b  #945 (line in Coconut source)
                    n = _coconut_match_set_name_n  #945 (line in Coconut source)

                    try:  #945 (line in Coconut source)
                        _coconut_tre_check_0 = _indices is _coconut_recursive_func_2  #945 (line in Coconut source)
                    except _coconut.NameError:  #945 (line in Coconut source)
                        _coconut_tre_check_0 = False  #945 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #945 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #945 (line in Coconut source)
                            Pos(  #946 (line in Coconut source)
                                range(a, b + (1 if s > 0 else -1), s)  #947 (line in Coconut source)
                                if s  #948 (line in Coconut source)
                                else error("Range with a step of 0")), n,), {}  #949 (line in Coconut source)
                        continue  #945 (line in Coconut source)
                    else:  #945 (line in Coconut source)
                        return _coconut_tail_call_of(_indices)(  #945 (line in Coconut source)
                            Pos(  #946 (line in Coconut source)
                                range(a, b + (1 if s > 0 else -1), s)  #947 (line in Coconut source)
                                if s  #948 (line in Coconut source)
                                else error("Range with a step of 0")),  #949 (line in Coconut source)
                            n)  #951 (line in Coconut source)


            if not _coconut_match_check_6:  #953 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #953 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #953 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #953 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #953 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Pos):  #953 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Pos and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, Pos, 'Pos', 1)  #953 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_31  #953 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #953 (line in Coconut source)
                            _coconut_match_set_name_found = _coconut_match_temp_32[0]  #953 (line in Coconut source)
                            if not _coconut_match_kwargs:  #953 (line in Coconut source)
                                _coconut_match_check_6 = True  #953 (line in Coconut source)
                if _coconut_match_check_6:  #953 (line in Coconut source)
                    found = _coconut_match_set_name_found  #953 (line in Coconut source)
                    n = _coconut_match_set_name_n  #953 (line in Coconut source)

                    return found if not found or (min(found) >= 0 and max(found) < n) else None  #954 (line in Coconut source)

            if not _coconut_match_check_6:  #955 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #955 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #955 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #955 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #955 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, PosCyc):  #955 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is PosCyc and _coconut.len(_coconut_match_temp_33) == 1 else _coconut_match_data_fields(_coconut_match_temp_33, PosCyc, 'PosCyc', 1)  #955 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_34  #955 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #955 (line in Coconut source)
                            _coconut_match_set_name_found = _coconut_match_temp_35[0]  #955 (line in Coconut source)
                            if not _coconut_match_kwargs:  #955 (line in Coconut source)
                                _coconut_match_check_6 = True  #955 (line in Coconut source)
                if _coconut_match_check_6:  #955 (line in Coconut source)
                    found = _coconut_match_set_name_found  #955 (line in Coconut source)
                    n = _coconut_match_set_name_n  #955 (line in Coconut source)

                    return [i % n for i in found] if n else []  #955 (line in Coconut source)

            if not _coconut_match_check_6:  #956 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #956 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #956 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #956 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #956 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, Take):  #956 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is Take and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, Take, 'Take', 1)  #956 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_37  #956 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #956 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_38[0]  #956 (line in Coconut source)
                            if not _coconut_match_kwargs:  #956 (line in Coconut source)
                                _coconut_match_check_6 = True  #956 (line in Coconut source)
                if _coconut_match_check_6:  #956 (line in Coconut source)
                    k = _coconut_match_set_name_k  #956 (line in Coconut source)
                    n = _coconut_match_set_name_n  #956 (line in Coconut source)

                    return range(max(0, min(k, n)))  #956 (line in Coconut source)

            if not _coconut_match_check_6:  #957 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #957 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #957 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #957 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #957 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, TakeLast):  #957 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is TakeLast and _coconut.len(_coconut_match_temp_39) == 1 else _coconut_match_data_fields(_coconut_match_temp_39, TakeLast, 'TakeLast', 1)  #957 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_40  #957 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #957 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_41[0]  #957 (line in Coconut source)
                            if not _coconut_match_kwargs:  #957 (line in Coconut source)
                                _coconut_match_check_6 = True  #957 (line in Coconut source)
                if _coconut_match_check_6:  #957 (line in Coconut source)
                    k = _coconut_match_set_name_k  #957 (line in Coconut source)
                    n = _coconut_match_set_name_n  #957 (line in Coconut source)

                    return range(max(0, n - k), n)  #957 (line in Coconut source)

            if not _coconut_match_check_6:  #958 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #958 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #958 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #958 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #958 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, Drop):  #958 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is Drop and _coconut.len(_coconut_match_temp_42) == 1 else _coconut_match_data_fields(_coconut_match_temp_42, Drop, 'Drop', 1)  #958 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_43  #958 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #958 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_44[0]  #958 (line in Coconut source)
                            if not _coconut_match_kwargs:  #958 (line in Coconut source)
                                _coconut_match_check_6 = True  #958 (line in Coconut source)
                if _coconut_match_check_6:  #958 (line in Coconut source)
                    k = _coconut_match_set_name_k  #958 (line in Coconut source)
                    n = _coconut_match_set_name_n  #958 (line in Coconut source)

                    return range(max(0, min(k, n)), n)  #958 (line in Coconut source)

            if not _coconut_match_check_6:  #959 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #959 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #959 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0]  #959 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #959 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, DropLast):  #959 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is DropLast and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, DropLast, 'DropLast', 1)  #959 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_46  #959 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #959 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_47[0]  #959 (line in Coconut source)
                            if not _coconut_match_kwargs:  #959 (line in Coconut source)
                                _coconut_match_check_6 = True  #959 (line in Coconut source)
                if _coconut_match_check_6:  #959 (line in Coconut source)
                    k = _coconut_match_set_name_k  #959 (line in Coconut source)
                    n = _coconut_match_set_name_n  #959 (line in Coconut source)

                    return range(max(0, n - k))  #959 (line in Coconut source)



            if _coconut_match_check_6 is False:  #941 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _indices', _coconut_match_args, _coconut_match_kwargs)  #941 (line in Coconut source)
            return None  #941 (line in Coconut source)

    _coconut_recursive_func_2 = _indices  #941 (line in Coconut source)



_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #962 (line in Coconut source)

def _picked(found: _coconut.typing.Sequence[int], xs: _coconut.typing.Sequence[_coconut_typevar_A_22]) -> T.Tuple[_coconut_typevar_A_22, ...]:  #962 (line in Coconut source)
    """The elements at some places."""  #963 (line in Coconut source)
    return (  #964 (line in Coconut source)
        tuple(xs[found.start:found.stop])  #965 (line in Coconut source)
        if (_coconut.isinstance)(found, range) and found.step == 1  #966 (line in Coconut source)
        else tuple((xs[i] for i in found)))  #967 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_picked)  #962 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #971 (line in Coconut source)

def extract(m: Matrix[_coconut_typevar_A_23], er: Extractor, ec: Extractor) -> Matrix[_coconut_typevar_A_23]:  #971 (line in Coconut source)
    """
    (??) :: Element t => Matrix t -> (Extractor, Extractor) -> Matrix t
    -- some of the rows, and of them some of the columns; m[er, ec] does the same
    """  #975 (line in Coconut source)
    found = (_indices(er, rows(m)), _indices(ec, cols(m)))  #976 (line in Coconut source)
    _coconut_case_match_to_6 = found  #977 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #978 (line in Coconut source)
    if TYPE_CHECKING:  #978 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_6,)))  #978 (line in Coconut source)
        _coconut_match_set_name_is_ = _coconut.unmatched  #978 (line in Coconut source)
        _coconut_match_set_name_js = _coconut.unmatched  #978 (line in Coconut source)
        is_ = _coconut.unmatched  #978 (line in Coconut source)
        js = _coconut.unmatched  #978 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_6, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_6) == 2):  #978 (line in Coconut source)
        _coconut_match_set_name_is_ = _coconut_case_match_to_6[0]  #978 (line in Coconut source)
        _coconut_match_set_name_js = _coconut_case_match_to_6[1]  #978 (line in Coconut source)
        _coconut_case_match_check_6 = True  #978 (line in Coconut source)
    if _coconut_case_match_check_6:  #978 (line in Coconut source)
        is_ = _coconut_match_set_name_is_  #978 (line in Coconut source)
        js = _coconut_match_set_name_js  #978 (line in Coconut source)
    if _coconut_case_match_check_6 and not (is_ is not None and js is not None):  #978 (line in Coconut source)
        _coconut_case_match_check_6 = False  #978 (line in Coconut source)

    if _coconut_case_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_6, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_6, _coconut.str_like_types)):  #978 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (is_, js)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #978 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #978 (line in Coconut source)
        if TYPE_CHECKING:  #978 (line in Coconut source)
            assert is_ is not None and js is not None  #978 (line in Coconut source)
        return Matrix(  #979 (line in Coconut source)
            tuple((_picked(js, xs) for xs in _picked(is_, m.elements))), len(js))  #980 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #982 (line in Coconut source)
        raise IndexError(  #983 (line in Coconut source)
            f"can't extract ({er}, {ec}) from matrix {rows(m)}x{cols(m)}")  #984 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extract)  #971 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #988 (line in Coconut source)

@_coconut_tco  #992 (line in Coconut source)
def extractRows(found: _coconut.typing.Sequence[int], m: Matrix[_coconut_typevar_A_24]) -> Matrix[_coconut_typevar_A_24]:  #988 (line in Coconut source)
    """
    extractRows :: Element t => [Int] -> Matrix t -> Matrix t
    -- m[found], which is Haskell's m ? found
    """  #992 (line in Coconut source)
    return _coconut_tail_call_of(extract)(m, Pos(found), All())  #993 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractRows)  #988 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #996 (line in Coconut source)

@_coconut_tco  #1000 (line in Coconut source)
def extractColumns(found: _coconut.typing.Sequence[int], m: Matrix[_coconut_typevar_A_25]) -> Matrix[_coconut_typevar_A_25]:  #996 (line in Coconut source)
    """
    extractColumns :: Element t => [Int] -> Matrix t -> Matrix t
    -- m[All(), found], which is Haskell's m ¿ found
    """  #1000 (line in Coconut source)
    return _coconut_tail_call_of(extract)(m, All(), Pos(found))  #1001 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractColumns)  #996 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1004 (line in Coconut source)

@_coconut_tco  #1007 (line in Coconut source)
def subMatrix(start: (_coconut.typing.Tuple[int, int]), sizes: (_coconut.typing.Tuple[int, int]), m: Matrix[_coconut_typevar_A_26]) -> Matrix[_coconut_typevar_A_26]:  #1004 (line in Coconut source)
    """
    subMatrix :: Element a => (Int, Int) -> (Int, Int) -> Matrix a -> Matrix a
    """  #1007 (line in Coconut source)
    _coconut_where_r0_1, _coconut_where_c0_1 = start  #1013 (line in Coconut source)
    _coconut_where_r_0, _coconut_where_c_0 = sizes  #1014 (line in Coconut source)


    if 0 <= _coconut_where_r0_1 <= _coconut_where_r0_1 + _coconut_where_r_0 <= rows(m) and 0 <= _coconut_where_c0_1 <= _coconut_where_c0_1 + _coconut_where_c_0 <= cols(m):  #1010 (line in Coconut source)
        return Matrix(tuple((xs[_coconut_where_c0_1:_coconut_where_c0_1 + _coconut_where_c_0] for xs in m.elements[_coconut_where_r0_1:_coconut_where_r0_1 + _coconut_where_r_0])), _coconut_where_c_0)  #1009 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"wrong subMatrix ({start},{sizes}) of ({rows(m)}x{cols(m)})")  #1011 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(subMatrix)  #1004 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1017 (line in Coconut source)

@_coconut_tco  #1020 (line in Coconut source)
def takeRows(n: int, m: Matrix[_coconut_typevar_A_27]) -> Matrix[_coconut_typevar_A_27]:  #1017 (line in Coconut source)
    """
    takeRows :: Element t => Int -> Matrix t -> Matrix t
    """  #1020 (line in Coconut source)
    return _coconut_tail_call_of(subMatrix)((0, 0), (n, cols(m)), m)  #1021 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeRows)  #1017 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1024 (line in Coconut source)

@_coconut_tco  #1027 (line in Coconut source)
def dropRows(n: int, m: Matrix[_coconut_typevar_A_28]) -> Matrix[_coconut_typevar_A_28]:  #1024 (line in Coconut source)
    """
    dropRows :: Element t => Int -> Matrix t -> Matrix t
    """  #1027 (line in Coconut source)
    return _coconut_tail_call_of(subMatrix)((n, 0), (rows(m) - n, cols(m)), m)  #1028 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropRows)  #1024 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1031 (line in Coconut source)

@_coconut_tco  #1034 (line in Coconut source)
def takeColumns(n: int, m: Matrix[_coconut_typevar_A_29]) -> Matrix[_coconut_typevar_A_29]:  #1031 (line in Coconut source)
    """
    takeColumns :: Element t => Int -> Matrix t -> Matrix t
    """  #1034 (line in Coconut source)
    return _coconut_tail_call_of(subMatrix)((0, 0), (rows(m), n), m)  #1035 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeColumns)  #1031 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1038 (line in Coconut source)

@_coconut_tco  #1041 (line in Coconut source)
def dropColumns(n: int, m: Matrix[_coconut_typevar_A_30]) -> Matrix[_coconut_typevar_A_30]:  #1038 (line in Coconut source)
    """
    dropColumns :: Element t => Int -> Matrix t -> Matrix t
    """  #1041 (line in Coconut source)
    return _coconut_tail_call_of(subMatrix)((0, n), (rows(m), cols(m) - n), m)  #1042 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropColumns)  #1038 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1045 (line in Coconut source)

def flipud(m: Matrix[_coconut_typevar_A_31]) -> Matrix[_coconut_typevar_A_31]:  #1045 (line in Coconut source)
    """
    flipud :: Element t => Matrix t -> Matrix t
    """  #1048 (line in Coconut source)
    return Matrix(m.elements[::-1], m.width)  #1049 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flipud)  #1045 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1052 (line in Coconut source)

def fliprl(m: Matrix[_coconut_typevar_A_32]) -> Matrix[_coconut_typevar_A_32]:  #1052 (line in Coconut source)
    """
    fliprl :: Element t => Matrix t -> Matrix t
    """  #1055 (line in Coconut source)
    return Matrix(tuple((xs[::-1] for xs in m.elements)), m.width)  #1056 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fliprl)  #1052 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1059 (line in Coconut source)

@_coconut_tco  #1063 (line in Coconut source)
def remap(is_: Matrix[int], js: Matrix[int], m: Matrix[_coconut_typevar_A_33]) -> Matrix[_coconut_typevar_A_33]:  #1059 (line in Coconut source)
    """
    remap :: Element t => Matrix I -> Matrix I -> Matrix t -> Matrix t
    -- the element of m at the row that is_ has in each place, and the column that js does
    """  #1063 (line in Coconut source)
    rs, cs = _conformed([is_, js])  #1064 (line in Coconut source)
    inside = (min)((minElement(rs), minElement(cs))) >= 0  #1065 (line in Coconut source)
    if not inside or maxElement(rs) >= rows(m) or maxElement(cs) >= cols(m):  #1066 (line in Coconut source)
        raise IndexError("out of range index in remap")  #1067 (line in Coconut source)
    return _coconut_tail_call_of(fromLists)([  #1068 (line in Coconut source)
        [m.elements[i][j] for i, j in zip(*line)]  #1069 (line in Coconut source)
        for line in zip(rs.elements, cs.elements)])  #1070 (line in Coconut source)


# Blocks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(remap)  #1059 (line in Coconut source)


@_coconut_tco  #1077 (line in Coconut source)
def _common(xs: _coconut.typing.Sequence[int], what: str) -> int:  #1077 (line in Coconut source)
    """The size that several blocks have in common, where 1 can be any."""  #1078 (line in Coconut source)
    _coconut_where_others_0 = {*xs} - {1}  #1084 (line in Coconut source)


    if len(_coconut_where_others_0) > 1:  #1081 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"{what}: nonconformable sizes {[*xs,]}")  #1080 (line in Coconut source)
    return [  #1081 (line in Coconut source)
        *_coconut_where_others_0, 1][0]  #1082 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_common)  #1077 (line in Coconut source)


def _sized(r: int, c: int, m: Matrix[T.Any]) -> Matrix[T.Any]:  #1087 (line in Coconut source)
    """A matrix with one row or column, made as big as it has to be."""  #1088 (line in Coconut source)
    _coconut_where_found_3 = m.elements if rows(m) == r else tuple(m.elements) * r  #1093 (line in Coconut source)


    return Matrix(  #1089 (line in Coconut source)
        tuple((xs if len(xs) == c else tuple(xs) * c for xs in _coconut_where_found_3)) if c else ((),) * r,  #1090 (line in Coconut source)
        c)  #1091 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sized)  #1087 (line in Coconut source)


@_coconut_tco  #1096 (line in Coconut source)
def _conformed(ms: _coconut.typing.Sequence[Matrix[T.Any]]) -> T.List[Matrix[T.Any]]:  #1096 (line in Coconut source)
    """Matrices of the same size, from some that have one row or column less than the others."""  #1097 (line in Coconut source)
    _coconut_where_r_1 = max(map(rows, ms)) if all((rows(m) for m in ms)) else 0  #1105 (line in Coconut source)
    _coconut_where_c_1 = max(map(cols, ms)) if all((cols(m) for m in ms)) else 0  #1106 (line in Coconut source)


    if all((rows(m) in (1, _coconut_where_r_1) and cols(m) in (1, _coconut_where_c_1) for m in ms)):  #1100 (line in Coconut source)
        return [_sized(_coconut_where_r_1, _coconut_where_c_1, m) for m in ms]  #1099 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #1101 (line in Coconut source)
            "nonconformable matrices: " + ", ".join([shSize(m) for m in ms]))  #1102 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conformed)  #1096 (line in Coconut source)


def fromBlocks(blocks: _coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]]) -> Matrix[T.Any]:  #1109 (line in Coconut source)
    """
    fromBlocks :: Element t => [[Matrix t]] -> Matrix t
    -- where a number, or a matrix with one row or column, is as big as the blocks beside it
    """  #1113 (line in Coconut source)
    found = [[as_matrix(m) for m in line] for line in blocks]  #1114 (line in Coconut source)
    if len({*map(len, found)}) > 1:  #1115 (line in Coconut source)
        raise ValueError("fromBlocks requires rectangular [[Matrix]]")  #1116 (line in Coconut source)
    heights = [_common([*map(rows, line),], "fromBlocks") for line in found]  #1117 (line in Coconut source)
    widths = [_common([*map(cols, column),], "fromBlocks") for column in zip(*found)]  #1118 (line in Coconut source)
    lines = [  #1119 (line in Coconut source)
        tuple(flatten(pieces))  #1120 (line in Coconut source)
        for r, line in zip(heights, found)  #1121 (line in Coconut source)
        for pieces in zip(*(_sized(r, c, m).elements for c, m in zip(widths, line)))]  #1122 (line in Coconut source)
    return Matrix(  #1124 (line in Coconut source)
        _chunks(sum(widths), alike(flatten(lines)), len(lines)), sum(widths))  #1125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromBlocks)  #1109 (line in Coconut source)


@_coconut_tco  #1129 (line in Coconut source)
def _coconut_op_U7c_U7c_U7c(a: T.Any, b: T.Any) -> T.Any:  #1129 (line in Coconut source)
    """
    (|||) :: Element t => Matrix t -> Matrix t -> Matrix t
    -- beside each other
    """  #1133 (line in Coconut source)
    return _coconut_tail_call_of(fromBlocks)([[a, b],])  #1134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U7c)  #1129 (line in Coconut source)


@_coconut_tco  #1137 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(a: T.Any, b: T.Any) -> T.Any:  #1137 (line in Coconut source)
    """
    (===) :: Element t => Matrix t -> Matrix t -> Matrix t
    -- above each other
    """  #1141 (line in Coconut source)
    return _coconut_tail_call_of(fromBlocks)([[a,], [b,]])  #1142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #1137 (line in Coconut source)


@_coconut_tco  #1145 (line in Coconut source)
def diagBlock(ms: _coconut.typing.Sequence[Matrix[T.Any]]) -> Matrix[T.Any]:  #1145 (line in Coconut source)
    """
    diagBlock :: (Element t, Num t) => [Matrix t] -> Matrix t
    """  #1148 (line in Coconut source)
    return _coconut_tail_call_of(fromBlocks)([  #1149 (line in Coconut source)
        [m if i == j else 0 for j in range(len(ms))] for i, m in enumerate(ms)])  #1150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diagBlock)  #1145 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1154 (line in Coconut source)

def repmat(m: Matrix[_coconut_typevar_A_34], r: int, c: int) -> Matrix[_coconut_typevar_A_34]:  #1154 (line in Coconut source)
    """
    repmat :: Element t => Matrix t -> Int -> Int -> Matrix t
    """  #1157 (line in Coconut source)
    return Matrix(tuple((tuple(xs) * c for xs in m.elements)) * r, m.width * c)  #1158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repmat)  #1154 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1161 (line in Coconut source)

@_coconut_tco  #1164 (line in Coconut source)
def toBlocks(rs: _coconut.typing.Sequence[int], cs: _coconut.typing.Sequence[int], m: Matrix[_coconut_typevar_A_35]) -> T.List[T.List[Matrix[_coconut_typevar_A_35]]]:  #1161 (line in Coconut source)
    """
    toBlocks :: Element t => [Int] -> [Int] -> Matrix t -> [[Matrix t]]
    """  #1164 (line in Coconut source)
    if min([0, *rs, *cs]) >= 0 and sum(rs) <= rows(m) and sum(cs) <= cols(m):  #1173 (line in Coconut source)
        return [[subMatrix((r0, c0), (r, c), m)  #1168 (line in Coconut source)
                    for c0, c in zip(scan((_coconut.operator.add), cs, 0), cs)]  #1169 (line in Coconut source)
                for r0, r in zip(scan((_coconut.operator.add), rs, 0), rs)]  #1171 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"toBlocks: bad partition: {rs} {cs} {shSize(m)}")  #1174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBlocks)  #1161 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #1178 (line in Coconut source)

@_coconut_tco  #1182 (line in Coconut source)
def toBlocksEvery(r: int, c: int, m: Matrix[_coconut_typevar_A_36]) -> T.List[T.List[Matrix[_coconut_typevar_A_36]]]:  #1178 (line in Coconut source)
    """
    toBlocksEvery :: Element t => Int -> Int -> Matrix t -> [[Matrix t]]
    -- blocks of a size, where the last ones may be smaller
    """  #1182 (line in Coconut source)
    def _coconut_where_pieces_0(n: int, k: int) -> T.List[int]:  #1188 (line in Coconut source)
        return [k,] * (n // k) + ([n % k,] if n % k else [])  #1189 (line in Coconut source)


    # Products:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_pieces_0, None, lambda: {"int": lambda: int, "T": lambda: T})  #1188 (line in Coconut source)


    if min(r, c) > 0:  #1185 (line in Coconut source)
        return _coconut_tail_call_of(toBlocks)(_coconut_where_pieces_0(rows(m), r), _coconut_where_pieces_0(cols(m), c), m)  #1184 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"toBlocksEvery expects block sizes > 0, given {r} and {c}")  #1186 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBlocksEvery)  #1178 (line in Coconut source)


@_coconut_tco  #1195 (line in Coconut source)
def mXm(a: Matrix[T.Any], b: Matrix[T.Any]) -> Matrix[T.Any]:  #1195 (line in Coconut source)
    """
    mXm :: Product t => Matrix t -> Matrix t -> Matrix t
    -- the product of matrices, which is a <> b or a @ b
    """  #1199 (line in Coconut source)
    if cols(a) != rows(b):  #1200 (line in Coconut source)
        raise ValueError(  #1201 (line in Coconut source)
            f"inconsistent dimensions in matrix product {shSize(a)} x {shSize(b)}")  #1202 (line in Coconut source)
    columns = [*zip(*b.elements),]  #1204 (line in Coconut source)
    if b.elements:  #1207 (line in Coconut source)
        return Matrix(tuple((_product(xs, columns) for xs in a.elements)), cols(b))  #1206 (line in Coconut source)
    return _coconut_tail_call_of(konst)(0.0, (rows(a), cols(b)))  #1208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mXm)  #1195 (line in Coconut source)


@_coconut_tco  #1212 (line in Coconut source)
def mXv(m: Matrix[T.Any], v: Vector[T.Any]) -> Vector[T.Any]:  #1212 (line in Coconut source)
    """
    mXv :: Product t => Matrix t -> Vector t -> Vector t
    -- a matrix by a vector, which is m @ v
    """  #1216 (line in Coconut source)
    return _coconut_tail_call_of(flatten_)(mXm(m, asColumn(v)))  #1217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mXv)  #1212 (line in Coconut source)


@_coconut_tco  #1220 (line in Coconut source)
def app(m: Matrix[T.Any], v: Vector[T.Any]) -> Vector[T.Any]:  #1220 (line in Coconut source)
    """
    app :: Numeric t => Matrix t -> Vector t -> Vector t
    app = (#>)
    """  #1224 (line in Coconut source)
    return _coconut_tail_call_of(mXv)(m, v)  #1225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(app)  #1220 (line in Coconut source)


@_coconut_tco  #1228 (line in Coconut source)
def vXm(v: Vector[T.Any], m: Matrix[T.Any]) -> Vector[T.Any]:  #1228 (line in Coconut source)
    """
    vXm :: Product t => Vector t -> Matrix t -> Vector t
    -- a vector by a matrix, which is v @ m, and Haskell's v <# m
    """  #1232 (line in Coconut source)
    return _coconut_tail_call_of(flatten_)(mXm(asRow(v), m))  #1233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vXm)  #1228 (line in Coconut source)


@_coconut_tco  #1236 (line in Coconut source)
def udot(u: Vector[T.Any], v: Vector[T.Any]) -> T.Any:  #1236 (line in Coconut source)
    """
    udot :: Product e => Vector e -> Vector e -> e
    -- the dot product, without taking the conjugates of complex numbers
    """  #1240 (line in Coconut source)
    if len(u) == len(v):  #1243 (line in Coconut source)
        return sum(map((_coconut.operator.mul), u, v), zero_like(u))  #1242 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"different dimensions {len(u)} and {len(v)} in dot product")  #1244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(udot)  #1236 (line in Coconut source)


@_coconut_tco  #1248 (line in Coconut source)
def dot(u: Vector[T.Any], v: Vector[T.Any]) -> T.Any:  #1248 (line in Coconut source)
    """
    dot :: Numeric t => Vector t -> Vector t -> t
    -- where a complex u's conjugate is taken
    """  #1252 (line in Coconut source)
    return _coconut_tail_call_of(udot)(conj(u), v)  #1253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dot)  #1248 (line in Coconut source)


@_coconut_tco  #1256 (line in Coconut source)
def _coconut_op_U3c_U2e_U3e(u: Vector[T.Any], v: Vector[T.Any]) -> T.Any:  #1256 (line in Coconut source)
    """
    (<.>) :: Numeric t => Vector t -> Vector t -> t
    (<.>) = dot
    """  #1260 (line in Coconut source)
    return _coconut_tail_call_of(dot)(u, v)  #1261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U3e)  #1256 (line in Coconut source)


def outer(u: Vector[T.Any], v: Vector[T.Any]) -> Matrix[T.Any]:  #1264 (line in Coconut source)
    """
    outer :: Product t => Vector t -> Vector t -> Matrix t
    """  #1267 (line in Coconut source)
    return Matrix(tuple((tuple((x * y for y in v)) for x in u)), len(v))  #1268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outer)  #1264 (line in Coconut source)


def kronecker(a: Matrix[T.Any], b: Matrix[T.Any]) -> Matrix[T.Any]:  #1271 (line in Coconut source)
    """
    kronecker :: Product t => Matrix t -> Matrix t -> Matrix t
    """  #1274 (line in Coconut source)
    return Matrix(  #1275 (line in Coconut source)
        tuple(  #1276 (line in Coconut source)
            (tuple((x * y for x in xs for y in ys))  #1277 (line in Coconut source)
            for xs in a.elements  #1278 (line in Coconut source)
            for ys in b.elements)),  #1279 (line in Coconut source)
        cols(a) * cols(b))  #1281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kronecker)  #1271 (line in Coconut source)


if TYPE_CHECKING:  #1285 (line in Coconut source)
    @_coconut_tco  #1285 (line in Coconut source)
    def cross(u: Vector[T.Any], v: Vector[T.Any]) -> Vector[T.Any]:  #1285 (line in Coconut source)
        """
    cross :: Product t => Vector t -> Vector t -> Vector t
    """  #1285 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((u,)))  #1290 (line in Coconut source)
        _coconut_case_item_12 = u  #1290 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((v,)))  #1290 (line in Coconut source)
        _coconut_case_item_13 = v  #1290 (line in Coconut source)
        if _coconut.bool():  #1290 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #1290 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 3  #1290 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #1290 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 3  #1290 (line in Coconut source)
            x1 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #1290 (line in Coconut source)
            x2 = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #1290 (line in Coconut source)
            x3 = _coconut_case_item_12[2]  # pyright: ignore[reportGeneralTypeIssues]  #1290 (line in Coconut source)
            y1 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #1290 (line in Coconut source)
            y2 = _coconut_case_item_13[1]  # pyright: ignore[reportGeneralTypeIssues]  #1290 (line in Coconut source)
            y3 = _coconut_case_item_13[2]  # pyright: ignore[reportGeneralTypeIssues]  #1290 (line in Coconut source)
            return Vector(  #1290 (line in Coconut source)
                (x2 * y3 - x3 * y2, x3 * y1 - x1 * y3, x1 * y2 - x2 * y1))  #1291 (line in Coconut source)
        return error(  #1293 (line in Coconut source)
            "the cross product requires 3-element vectors (sizes given: "  #1294 (line in Coconut source)
            + f"{len(u)} and {len(v)})")  #1295 (line in Coconut source)


else:  #1285 (line in Coconut source)
    @_coconut_tco  #1285 (line in Coconut source)
    @_coconut_match_params('0 u, v', {"u": 'Vector[T.Any]', "v": 'Vector[T.Any]', "return": 'Vector[T.Any]'})  #1285 (line in Coconut source)
    def cross(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1285 (line in Coconut source)
        """
    cross :: Product t => Vector t -> Vector t -> Vector t
    """  #1285 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #1285 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1285 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1285 (line in Coconut source)
        if not _coconut_match_check_7:  #1290 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1290 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #1290 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #1290 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_48, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_48) == 3) and ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_49, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_49) == 3):  #1290 (line in Coconut source)
                    _coconut_match_set_name_x1 = _coconut_match_temp_48[0]  #1290 (line in Coconut source)
                    _coconut_match_set_name_x2 = _coconut_match_temp_48[1]  #1290 (line in Coconut source)
                    _coconut_match_set_name_x3 = _coconut_match_temp_48[2]  #1290 (line in Coconut source)
                    _coconut_match_set_name_y1 = _coconut_match_temp_49[0]  #1290 (line in Coconut source)
                    _coconut_match_set_name_y2 = _coconut_match_temp_49[1]  #1290 (line in Coconut source)
                    _coconut_match_set_name_y3 = _coconut_match_temp_49[2]  #1290 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1290 (line in Coconut source)
                        _coconut_match_check_7 = True  #1290 (line in Coconut source)
            if _coconut_match_check_7:  #1290 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #1290 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #1290 (line in Coconut source)
                x3 = _coconut_match_set_name_x3  #1290 (line in Coconut source)
                y1 = _coconut_match_set_name_y1  #1290 (line in Coconut source)
                y2 = _coconut_match_set_name_y2  #1290 (line in Coconut source)
                y3 = _coconut_match_set_name_y3  #1290 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #1290 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x1, x2, x3), (y1, y2, y3))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1290 (line in Coconut source)

                return Vector(  #1290 (line in Coconut source)
                    (x2 * y3 - x3 * y2, x3 * y1 - x1 * y3, x1 * y2 - x2 * y1))  #1291 (line in Coconut source)

        if not _coconut_match_check_7:  #1293 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #1293 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("u")  #1293 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #1293 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_50  #1293 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_51  #1293 (line in Coconut source)
                if not _coconut_match_kwargs:  #1293 (line in Coconut source)
                    _coconut_match_check_7 = True  #1293 (line in Coconut source)
            if _coconut_match_check_7:  #1293 (line in Coconut source)
                u = _coconut_match_set_name_u  #1293 (line in Coconut source)
                v = _coconut_match_set_name_v  #1293 (line in Coconut source)

                return _coconut_tail_call_of(error)(  #1293 (line in Coconut source)
                    "the cross product requires 3-element vectors (sizes given: "  #1294 (line in Coconut source)
                    + f"{len(u)} and {len(v)})")  #1295 (line in Coconut source)



        if _coconut_match_check_7 is False:  #1285 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cross', _coconut_match_args, _coconut_match_kwargs)  #1285 (line in Coconut source)




@_coconut_tco  #1299 (line in Coconut source)
def optimiseMult(ms: _coconut.typing.Sequence[Matrix[T.Any]]) -> Matrix[T.Any]:  #1299 (line in Coconut source)
    """
    optimiseMult :: Monoid (Matrix t) => [Matrix t] -> Matrix t
    -- their product, in the order that multiplies the fewest numbers
    """  #1303 (line in Coconut source)

    @memoize()  #1305 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "_coconut": lambda: not TYPE_CHECKING and _coconut})  #1306 (line in Coconut source)
    def best(i: int, j: int) -> (_coconut.typing.Tuple[int, int]):  #1306 (line in Coconut source)
        """The least cost of ms[i:j], and where to part it."""  #1307 (line in Coconut source)
        return (  #1308 (line in Coconut source)
            min((  #1309 (line in Coconut source)
                    (best(i, k)[0]  #1311 (line in Coconut source)
                    + best(k, j)[0]  #1312 (line in Coconut source)
                    + rows(ms[i]) * rows(ms[k]) * cols(ms[j - 1]),  #1313 (line in Coconut source)
                    k)  #1314 (line in Coconut source)
                for k in range(i + 1, j)))  #1316 (line in Coconut source)
            if j - i > 1  #1318 (line in Coconut source)
            else (0, i))  #1319 (line in Coconut source)


    @_coconut_tco  #1322 (line in Coconut source)
    def product(i: int, j: int) -> Matrix[T.Any]:  #1322 (line in Coconut source)
        """The product of ms[i:j]."""  #1323 (line in Coconut source)
        _coconut_where_k_0 = best(i, j)[1]  #1325 (line in Coconut source)

        if j - i > 1:  #1324 (line in Coconut source)
            return _coconut_tail_call_of(mXm)(product(i, _coconut_where_k_0), product(_coconut_where_k_0, j))  #1324 (line in Coconut source)
        return ms[i]  #1324 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(product, None, lambda: {"int": lambda: int, "Matrix": lambda: Matrix, "T": lambda: T})  #1322 (line in Coconut source)


    if ms:  #1327 (line in Coconut source)
        return _coconut_tail_call_of(product)(0, len(ms))  #1327 (line in Coconut source)
    return _coconut_tail_call_of(error)("optimiseMult: no matrices")  #1327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optimiseMult)  #1299 (line in Coconut source)


__all__ = [  #1330 (line in Coconut source)
    "accum",  #1331 (line in Coconut source)
    "add",  #1332 (line in Coconut source)
    "alike",  #1333 (line in Coconut source)
    "All",  #1334 (line in Coconut source)
    "app",  #1335 (line in Coconut source)
    "arctan2",  #1336 (line in Coconut source)
    "as_matrix",  #1337 (line in Coconut source)
    "asColumn",  #1338 (line in Coconut source)
    "asRow",  #1339 (line in Coconut source)
    "assoc",  #1340 (line in Coconut source)
    "atIndex",  #1341 (line in Coconut source)
    "build",  #1342 (line in Coconut source)
    "C",  #1343 (line in Coconut source)
    "cmap",  #1344 (line in Coconut source)
    "cmod",  #1345 (line in Coconut source)
    "col",  #1346 (line in Coconut source)
    "cols",  #1347 (line in Coconut source)
    "complex_",  #1348 (line in Coconut source)
    "cond",  #1349 (line in Coconut source)
    "conj",  #1350 (line in Coconut source)
    "cross",  #1351 (line in Coconut source)
    "diag",  #1352 (line in Coconut source)
    "diagBlock",  #1353 (line in Coconut source)
    "diagl",  #1354 (line in Coconut source)
    "diagRect",  #1355 (line in Coconut source)
    "dot",  #1356 (line in Coconut source)
    "Drop",  #1357 (line in Coconut source)
    "dropColumns",  #1358 (line in Coconut source)
    "DropLast",  #1359 (line in Coconut source)
    "dropRows",  #1360 (line in Coconut source)
    "extract",  #1361 (line in Coconut source)
    "extractColumns",  #1362 (line in Coconut source)
    "Extractor",  #1363 (line in Coconut source)
    "extractRows",  #1364 (line in Coconut source)
    "find",  #1365 (line in Coconut source)
    "flatten_",  #1366 (line in Coconut source)
    "fliprl",  #1367 (line in Coconut source)
    "flipud",  #1368 (line in Coconut source)
    "fromArray2D",  #1369 (line in Coconut source)
    "fromBlocks",  #1370 (line in Coconut source)
    "fromColumns",  #1371 (line in Coconut source)
    "fromComplex",  #1372 (line in Coconut source)
    "fromInt",  #1373 (line in Coconut source)
    "fromList",  #1374 (line in Coconut source)
    "fromLists",  #1375 (line in Coconut source)
    "fromRows",  #1376 (line in Coconut source)
    "fromZ",  #1377 (line in Coconut source)
    "I",  #1378 (line in Coconut source)
    "ident_",  #1379 (line in Coconut source)
    "idxs",  #1380 (line in Coconut source)
    "konst",  #1381 (line in Coconut source)
    "kronecker",  #1382 (line in Coconut source)
    "linspace",  #1383 (line in Coconut source)
    "Matrix",  #1384 (line in Coconut source)
    "matrix",  #1385 (line in Coconut source)
    "maxElement",  #1386 (line in Coconut source)
    "maxIndex",  #1387 (line in Coconut source)
    "minElement",  #1388 (line in Coconut source)
    "minIndex",  #1389 (line in Coconut source)
    "mXm",  #1390 (line in Coconut source)
    "mXv",  #1391 (line in Coconut source)
    "one_like",  #1392 (line in Coconut source)
    "optimiseMult",  #1393 (line in Coconut source)
    "outer",  #1394 (line in Coconut source)
    "Pos",  #1395 (line in Coconut source)
    "PosCyc",  #1396 (line in Coconut source)
    "prodElements",  #1397 (line in Coconut source)
    "R",  #1398 (line in Coconut source)
    "Range",  #1399 (line in Coconut source)
    "range_",  #1400 (line in Coconut source)
    "readElement",  #1401 (line in Coconut source)
    "remap",  #1402 (line in Coconut source)
    "repmat",  #1403 (line in Coconut source)
    "reshape",  #1404 (line in Coconut source)
    "reshape_like",  #1405 (line in Coconut source)
    "roundVector",  #1406 (line in Coconut source)
    "row",  #1407 (line in Coconut source)
    "rows",  #1408 (line in Coconut source)
    "scalar",  #1409 (line in Coconut source)
    "scale",  #1410 (line in Coconut source)
    "shSize",  #1411 (line in Coconut source)
    "size",  #1412 (line in Coconut source)
    "sortIndex",  #1413 (line in Coconut source)
    "sortVector",  #1414 (line in Coconut source)
    "step",  #1415 (line in Coconut source)
    "subMatrix",  #1416 (line in Coconut source)
    "subVector",  #1417 (line in Coconut source)
    "sumElements",  #1418 (line in Coconut source)
    "table",  #1419 (line in Coconut source)
    "Take",  #1420 (line in Coconut source)
    "takeColumns",  #1421 (line in Coconut source)
    "takeDiag",  #1422 (line in Coconut source)
    "TakeLast",  #1423 (line in Coconut source)
    "takeRows",  #1424 (line in Coconut source)
    "takesV",  #1425 (line in Coconut source)
    "toBlocks",  #1426 (line in Coconut source)
    "toBlocksEvery",  #1427 (line in Coconut source)
    "toColumns",  #1428 (line in Coconut source)
    "toComplex",  #1429 (line in Coconut source)
    "toInt",  #1430 (line in Coconut source)
    "toLists",  #1431 (line in Coconut source)
    "toRows",  #1432 (line in Coconut source)
    "toZ",  #1433 (line in Coconut source)
    "tr",  #1434 (line in Coconut source)
    "tr_",  #1435 (line in Coconut source)
    "udot",  #1436 (line in Coconut source)
    "vector",  #1437 (line in Coconut source)
    "Vector",  #1438 (line in Coconut source)
    "vjoin",  #1439 (line in Coconut source)
    "vXm",  #1440 (line in Coconut source)
    "Z",  #1441 (line in Coconut source)
    "zero_like", "_coconut_op_U3e_U3c", "_coconut_op_U3c_U2e_U3e", "_coconut_op_U7c_U7c_U7c", "_coconut_op_U3d_U3d_U3d"]  #1442 (line in Coconut source)
