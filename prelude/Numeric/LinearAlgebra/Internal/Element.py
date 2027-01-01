#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7a43a819

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #125 (line in Coconut source)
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


    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #121 (line in Coconut source)
        return Vector(alike(map(func, self)))  #121 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #123 (line in Coconut source)
        return self  #123 (line in Coconut source)


    @_coconut_tco  #125 (line in Coconut source)
    def __mappend__(self, other: Vector[_coconut_typevar_B_0]) -> Vector[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #125 (line in Coconut source)
        return _coconut_tail_call_of(vjoin)([self, other])  #125 (line in Coconut source)


    def __mempty__(self) -> Vector[_coconut_typevar_A_0]:  #127 (line in Coconut source)
        return Vector()  #127 (line in Coconut source)


    @_coconut_tco  #129 (line in Coconut source)
    def __show__(self) -> str:  #129 (line in Coconut source)
        return _coconut_tail_call_of(show)([*self,])  #129 (line in Coconut source)


    def __repr__(self) -> str:  #131 (line in Coconut source)
        return f"Vector({[*self,]!r})"  #131 (line in Coconut source)


    @staticmethod  #133 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Vector[T.Any], str])]:  #134 (line in Coconut source)
        return ([(Vector((readElement(x) for x in found[1].split(",") if x.strip())),  #137 (line in Coconut source)
                    s[found.end():]),]  #138 (line in Coconut source)
            if (found := re.match(r"\s*(?:fromList\s*)?\[([^\[\]]*)\]", s))  #141 (line in Coconut source)
            else [])  #142 (line in Coconut source)


    # Matrices:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #134 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #134 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #149 (line in Coconut source)
if TYPE_CHECKING:  #149 (line in Coconut source)
    class _coconut_data_fields_Matrix(_coconut.data_own.contains, _coconut.data_own.getitem, _coconut.data_own.count, _coconut.data_own.index, _coconut.typing.Tuple['Vector[_coconut_typevar_A_1]', ...], _coconut.data_fields_of[_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_1]]', 'int']], _coconut.typing.Generic[_coconut_typevar_A_1]):  #149 (line in Coconut source)
        __match_args__ = ('elements', 'width')  #149 (line in Coconut source)
        def __new__(cls, elements: '_coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_1]]', width: 'int'):  #149 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #149 (line in Coconut source)
        @_coconut.property  #149 (line in Coconut source)
        def elements(self) -> '_coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_1]]':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
        @_coconut.property  #149 (line in Coconut source)
        def width(self) -> 'int':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    class _coconut_data_fields_Matrix(_coconut.NamedTuple("Matrix", [("elements", '_coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_1]]'), ("width", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #149 (line in Coconut source)
        __slots__ = ()  #149 (line in Coconut source)
class Matrix(_coconut_data_fields_Matrix[_coconut_typevar_A_1], Elementwise, _coconut.typing.Generic[_coconut_typevar_A_1]):  #149 (line in Coconut source)
    """
    data Matrix t
    -- a matrix, as its rows, and how many columns it has

    Numbers' functions work on each element: m * n isn't the product of matrices, which is
    m <> n, or m @ n. A number by itself, and a matrix with one row or one column, is as big as
    it has to be.

    m[i] is a row, and m[i, j] an element; m[1:, :2] is a part of m, which an Extractor or a
    list of indices can say too: m[All(), [0, 2]].
    """  #160 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('elements', 'width')  #149 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #149 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #149 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        elements: _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_1]]  #149 (line in Coconut source)
        width: int  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elements, width,) = _coconut.data_field_getters(2)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #149 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #149 (line in Coconut source)
        __iter_getitem__ = None  #149 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)

    @_coconut_tco  #163 (line in Coconut source)
    def _arithmetic(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], other: T.Any) -> T.Any:  #163 (line in Coconut source)
        """func, of both matrices' elements."""  #164 (line in Coconut source)
        _coconut_case_match_to_2 = other  #165 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #166 (line in Coconut source)
        if TYPE_CHECKING:  #166 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #166 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #166 (line in Coconut source)
            n = _coconut.unmatched  #166 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_match_to_2, Matrix):  #166 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_case_match_to_2  #166 (line in Coconut source)
            _coconut_case_match_check_2 = True  #166 (line in Coconut source)
        if _coconut_case_match_check_2:  #166 (line in Coconut source)
            n = _coconut_match_set_name_n  #166 (line in Coconut source)
        if _coconut_case_match_check_2 and not (size(n) == size(self)):  #166 (line in Coconut source)
            _coconut_case_match_check_2 = False  #166 (line in Coconut source)

        if _coconut_case_match_check_2 is True:  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                assert size(n) == size(self)  #166 (line in Coconut source)
            return Matrix(  #166 (line in Coconut source)
                tuple((tuple(map(func, x, y)) for x, y in zip(self.elements, n.elements))),  #167 (line in Coconut source)
                self.width)  #168 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #170 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #170 (line in Coconut source)
                n = _coconut.unmatched  #170 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_2, Matrix):  #170 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_case_match_to_2  #170 (line in Coconut source)
                _coconut_case_match_check_2 = True  #170 (line in Coconut source)
            if _coconut_case_match_check_2:  #170 (line in Coconut source)
                n = _coconut_match_set_name_n  #170 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #170 (line in Coconut source)
                @_coconut_tco  #170 (line in Coconut source)
                def _coconut_lambda_0(x, y):  #171 (line in Coconut source)
                    return _coconut_tail_call_of(x._arithmetic)(func, y)  #171 (line in Coconut source)

                return _coconut_tail_call_of(((_coconut_lambda_0)))(*_conformed([self, n]))  #170 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #173 (line in Coconut source)
            if TYPE_CHECKING:  #173 (line in Coconut source)
                n = _coconut_sentinel  #173 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #173 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #173 (line in Coconut source)
                y = _coconut.unmatched  #173 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_case_match_to_2  #173 (line in Coconut source)
            _coconut_case_match_check_2 = True  #173 (line in Coconut source)
            if _coconut_case_match_check_2:  #173 (line in Coconut source)
                y = _coconut_match_set_name_y  #173 (line in Coconut source)
            if _coconut_case_match_check_2 and not (_arithmetic_of(y) and not (_coconut.isinstance)(y, Vector)):  #173 (line in Coconut source)
                _coconut_case_match_check_2 = False  #173 (line in Coconut source)

            if _coconut_case_match_check_2 is True:  #173 (line in Coconut source)
                if TYPE_CHECKING:  #173 (line in Coconut source)
                    assert _arithmetic_of(y) and not (_coconut.isinstance)(y, Vector)  #173 (line in Coconut source)
                return _coconut_tail_call_of(self._arithmetic)(  #173 (line in Coconut source)
                    func, scalar(y))  #174 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #176 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #176 (line in Coconut source)
                y = _coconut.unmatched  #176 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_2, Vector):  #176 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_2  #176 (line in Coconut source)
                _coconut_case_match_check_2 = True  #176 (line in Coconut source)
            if _coconut_case_match_check_2:  #176 (line in Coconut source)
                y = _coconut_match_set_name_y  #176 (line in Coconut source)
            if _coconut_case_match_check_2 and not (size(self) == (1, 1)):  #176 (line in Coconut source)
                _coconut_case_match_check_2 = False  #176 (line in Coconut source)

            if _coconut_case_match_check_2 is True:  #176 (line in Coconut source)
                if TYPE_CHECKING:  #176 (line in Coconut source)
                    assert size(self) == (1, 1)  #176 (line in Coconut source)
                return Vector([  #176 (line in Coconut source)
                    func(self.elements[0][0], x) for x in y])  #177 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            y = _coconut_sentinel  #179 (line in Coconut source)
        return NotImplemented  #179 (line in Coconut source)


    @_coconut_tco  #181 (line in Coconut source)
    def __matmul__(self, other: T.Any) -> T.Any:  #181 (line in Coconut source)
        _coconut_case_match_to_3 = other  #182 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #183 (line in Coconut source)
        if TYPE_CHECKING:  #183 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #183 (line in Coconut source)
            _coconut_match_set_name_v = _coconut.unmatched  #183 (line in Coconut source)
            v = _coconut.unmatched  #183 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_match_to_3, Vector):  #183 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_case_match_to_3  #183 (line in Coconut source)
            _coconut_case_match_check_3 = True  #183 (line in Coconut source)
        if _coconut_case_match_check_3:  #183 (line in Coconut source)
            v = _coconut_match_set_name_v  #183 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #183 (line in Coconut source)
            return _coconut_tail_call_of(mXv)(self, v)  #183 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #184 (line in Coconut source)
            if TYPE_CHECKING:  #184 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #184 (line in Coconut source)
                _coconut_match_set_name_m = _coconut.unmatched  #184 (line in Coconut source)
                m = _coconut.unmatched  #184 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_3, Matrix):  #184 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_case_match_to_3  #184 (line in Coconut source)
                _coconut_case_match_check_3 = True  #184 (line in Coconut source)
            if _coconut_case_match_check_3:  #184 (line in Coconut source)
                m = _coconut_match_set_name_m  #184 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #184 (line in Coconut source)
                return _coconut_tail_call_of(mXm)(self, m)  #184 (line in Coconut source)
        return NotImplemented  #185 (line in Coconut source)


    if TYPE_CHECKING:  # type: ignore[override]  #187 (line in Coconut source)
        @_coconut.typing.overload  # type: ignore[override]  #187 (line in Coconut source)
        @_coconut_tco  # type: ignore[override]  #187 (line in Coconut source)
        def __getitem__(self, where: (_coconut.typing.Tuple[int, int])) -> _coconut_typevar_A_1:  # type: ignore[override]  #187 (line in Coconut source)

            if _coconut.isinstance(where, tuple) and _coconut.isinstance(where, _coconut.abc.Sequence) and _coconut.len(where) == 2 and _coconut.bool():  #192 (line in Coconut source)
                _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                _coconut_case_item_0 = where[0]  # pyright: ignore[reportGeneralTypeIssues]  #192 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, int)  #192 (line in Coconut source)
                _coconut_case_item_1 = where[1]  # pyright: ignore[reportGeneralTypeIssues]  #192 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, int)  #192 (line in Coconut source)
                _coconut_case_i_0 = _coconut_case_item_0  #193 (line in Coconut source)
                j = _coconut_case_item_1  #193 (line in Coconut source)
                return (self.elements[_coconut_case_i_0][j])  #193 (line in Coconut source)
            if _coconut.isinstance(where, tuple) and _coconut.isinstance(where, _coconut.abc.Sequence) and _coconut.len(where) == 2 and _coconut.bool():  #195 (line in Coconut source)
                _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut_case_er_0 = ec = _coconut_sentinel  #195 (line in Coconut source)
                return extract(  #195 (line in Coconut source)
                    self, _extractor(_coconut_case_er_0, rows(self)), _extractor(ec, cols(self)))  #196 (line in Coconut source)
            if _coconut.isinstance(where, int):  #198 (line in Coconut source)
                raise _coconut.NotImplementedError  #198 (line in Coconut source)
            raise _coconut.NotImplementedError  #199 (line in Coconut source)
        @_coconut.typing.overload  # type: ignore[override]  #187 (line in Coconut source)
        @_coconut_tco  # type: ignore[override]  #187 (line in Coconut source)
        def __getitem__(self, where: (_coconut.typing.Tuple[T.Any, T.Any])) -> Matrix[_coconut_typevar_A_1]:  # type: ignore[override]  #187 (line in Coconut source)

            _coconut_case_item_2 = where  #192 (line in Coconut source)
            if _coconut.bool():  #192 (line in Coconut source)
                _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, tuple)  #192 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #192 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_2) == 2  #192 (line in Coconut source)
                _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #192 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_3, int)  #192 (line in Coconut source)
                _coconut_case_item_4 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #192 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_4, int)  #192 (line in Coconut source)
                _coconut_case_i_0 = _coconut_case_item_3  #193 (line in Coconut source)
                j = _coconut_case_item_4  #193 (line in Coconut source)
                return (self.elements[_coconut_case_i_0][j])  #193 (line in Coconut source)
            _coconut_case_item_5 = where  #195 (line in Coconut source)
            if _coconut.bool():  #195 (line in Coconut source)
                _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut_case_er_0 = ec = _coconut_sentinel  #195 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_5, tuple)  #195 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #195 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_5) == 2  #195 (line in Coconut source)
                return extract(  #195 (line in Coconut source)
                    self, _extractor(_coconut_case_er_0, rows(self)), _extractor(ec, cols(self)))  #196 (line in Coconut source)
            if _coconut.isinstance(where, int):  #198 (line in Coconut source)
                raise _coconut.NotImplementedError  #198 (line in Coconut source)
            raise _coconut.NotImplementedError  #199 (line in Coconut source)
        @_coconut.typing.overload  # type: ignore[override]  #187 (line in Coconut source)
        @_coconut_tco  # type: ignore[override]  #187 (line in Coconut source)
        def __getitem__(self, where: int) -> Vector[_coconut_typevar_A_1]:  # type: ignore[override]  #187 (line in Coconut source)

            if _coconut.isinstance(where, tuple) and _coconut.isinstance(where, _coconut.abc.Sequence) and _coconut.len(where) == 2 and _coconut.bool():  #192 (line in Coconut source)
                raise _coconut.NotImplementedError  #192 (line in Coconut source)
            if _coconut.isinstance(where, tuple) and _coconut.isinstance(where, _coconut.abc.Sequence) and _coconut.len(where) == 2 and _coconut.bool():  #195 (line in Coconut source)
                raise _coconut.NotImplementedError  #195 (line in Coconut source)
            if _coconut.isinstance(where, int):  #198 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.typing.cast(int, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #198 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), _coconut.typing.cast(int, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #198 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #198 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #198 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #198 (line in Coconut source)
                _coconut_case_i_1 = where  #198 (line in Coconut source)
                return Vector(self.elements[_coconut_case_i_1])  #198 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #199 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #199 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #199 (line in Coconut source)
            _coconut_case_er_1 = where  #199 (line in Coconut source)
            return extract(self, _extractor(_coconut_case_er_1, rows(self)), All())  #199 (line in Coconut source)

        @_coconut.typing.overload  # type: ignore[override]  #187 (line in Coconut source)
        @_coconut_tco  # type: ignore[override]  #187 (line in Coconut source)
        def __getitem__(self, where: T.Any) -> T.Any:  # type: ignore[override]  #187 (line in Coconut source)

            _coconut_case_item_6 = where  #192 (line in Coconut source)
            if _coconut.bool():  #192 (line in Coconut source)
                _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_6, tuple)  #192 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #192 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_6) == 2  #192 (line in Coconut source)
                _coconut_case_item_7 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #192 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_7, int)  #192 (line in Coconut source)
                _coconut_case_item_8 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #192 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_8, int)  #192 (line in Coconut source)
                _coconut_case_i_0 = _coconut_case_item_7  #193 (line in Coconut source)
                j = _coconut_case_item_8  #193 (line in Coconut source)
                return (self.elements[_coconut_case_i_0][j])  #193 (line in Coconut source)
            _coconut_case_item_9 = where  #195 (line in Coconut source)
            if _coconut.bool():  #195 (line in Coconut source)
                _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(tuple, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[int, int], None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[T.Any, T.Any]), None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(_coconut.typing.Tuple[T.Any, T.Any], None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(int, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
                _coconut_case_er_0 = ec = _coconut_sentinel  #195 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_9, tuple)  #195 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #195 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_9) == 2  #195 (line in Coconut source)
                return extract(  #195 (line in Coconut source)
                    self, _extractor(_coconut_case_er_0, rows(self)), _extractor(ec, cols(self)))  #196 (line in Coconut source)
            if _coconut.isinstance(where, int):  #198 (line in Coconut source)
                raise _coconut.NotImplementedError  #198 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #199 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #199 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), tuple) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Tuple[_coconut.object, ...], None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #199 (line in Coconut source)
            _coconut_case_er_1 = where  #199 (line in Coconut source)
            return extract(self, _extractor(_coconut_case_er_1, rows(self)), All())  #199 (line in Coconut source)

        @_coconut_tco  # type: ignore[override]  #187 (line in Coconut source)
        def __getitem__(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  # type: ignore[override]  #187 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  # type: ignore[override]  #187 (line in Coconut source)
    else:  # type: ignore[override]  #187 (line in Coconut source)
        @_coconut_tco  # type: ignore[override]  #187 (line in Coconut source)
        @_coconut_match_params(('2 self, _coconut_match_arg_1', '0 self, i', '0 self, er'))  # type: ignore[override]  #187 (line in Coconut source)
        def __getitem__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # type: ignore[override]  #187 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  # type: ignore[override]  #187 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  # type: ignore[override]  #187 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  # type: ignore[override]  #187 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  # type: ignore[override]  #187 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  # type: ignore[override]  #187 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  # type: ignore[override]  #187 (line in Coconut source)
            if not _coconut_match_check_0:  #192 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #192 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #192 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_args[1], tuple):  #192 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[1]  #192 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and ((_coconut.isinstance)(_coconut_match_temp_0[0], int)):  #192 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_temp_0[0]  #192 (line in Coconut source)
                            if (_coconut.isinstance)(_coconut_match_temp_0[1], int):  #192 (line in Coconut source)
                                _coconut_match_set_name_j = _coconut_match_temp_0[1]  #192 (line in Coconut source)
                                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                                    _coconut_match_check_0 = True  #192 (line in Coconut source)
                if _coconut_match_check_0:  #192 (line in Coconut source)
                    self = _coconut_match_set_name_self  #192 (line in Coconut source)
                    i = _coconut_match_set_name_i  #192 (line in Coconut source)
                    j = _coconut_match_set_name_j  #192 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #192 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(self, (i `isinstance` int, j `isinstance` int) `isinstance` tuple)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #192 (line in Coconut source)

                    return (self.elements[i][j])  #193 (line in Coconut source)

            if not _coconut_match_check_0:  #195 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #195 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #195 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_args[1], tuple):  #195 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[1]  #195 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #195 (line in Coconut source)
                            _coconut_match_set_name_er = _coconut_match_temp_1[0]  #195 (line in Coconut source)
                            _coconut_match_set_name_ec = _coconut_match_temp_1[1]  #195 (line in Coconut source)
                            if not _coconut_match_kwargs:  #195 (line in Coconut source)
                                _coconut_match_check_0 = True  #195 (line in Coconut source)
                if _coconut_match_check_0:  #195 (line in Coconut source)
                    self = _coconut_match_set_name_self  #195 (line in Coconut source)
                    er = _coconut_match_set_name_er  #195 (line in Coconut source)
                    ec = _coconut_match_set_name_ec  #195 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #195 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(self, (er, ec) `isinstance` tuple)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #195 (line in Coconut source)

                    return _coconut_tail_call_of(extract)(  #195 (line in Coconut source)
                        self, _extractor(er, rows(self)), _extractor(ec, cols(self)))  #196 (line in Coconut source)

            if not _coconut_match_check_0:  #198 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #198 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #198 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #198 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_3, int):  #198 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_3  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_0 = True  #198 (line in Coconut source)
                if _coconut_match_check_0:  #198 (line in Coconut source)
                    self = _coconut_match_set_name_self  #198 (line in Coconut source)
                    i = _coconut_match_set_name_i  #198 (line in Coconut source)

                    return Vector(self.elements[i])  #198 (line in Coconut source)

            if not _coconut_match_check_0:  #199 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #199 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("er" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #199 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("er")  #199 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_4  #199 (line in Coconut source)
                    _coconut_match_set_name_er = _coconut_match_temp_5  #199 (line in Coconut source)
                    if not _coconut_match_kwargs:  #199 (line in Coconut source)
                        _coconut_match_check_0 = True  #199 (line in Coconut source)
                if _coconut_match_check_0:  #199 (line in Coconut source)
                    self = _coconut_match_set_name_self  #199 (line in Coconut source)
                    er = _coconut_match_set_name_er  #199 (line in Coconut source)

                    return _coconut_tail_call_of(extract)(self, _extractor(er, rows(self)), All())  #199 (line in Coconut source)


            if _coconut_match_check_0 is False:  # type: ignore[override]  #187 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __getitem__', _coconut_match_args, _coconut_match_kwargs)  # type: ignore[override]  #187 (line in Coconut source)




    def __iter__(self) -> T.Iterator[Vector[_coconut_typevar_A_1]]:  #201 (line in Coconut source)
        return iter(toRows(self))  #201 (line in Coconut source)


    @_coconut_tco  #203 (line in Coconut source)
    def __len__(self) -> int:  #203 (line in Coconut source)
        return _coconut_tail_call_of(rows)(self)  #203 (line in Coconut source)


    def __contains__(self, x: object) -> bool:  #205 (line in Coconut source)
        return x in toRows(self)  #205 (line in Coconut source)


    @_coconut_tco  #207 (line in Coconut source)
    def count(self, x: T.Any) -> int:  #207 (line in Coconut source)
        return _coconut_tail_call_of(toRows(self).count)(x)  #207 (line in Coconut source)


    @_coconut_tco  #209 (line in Coconut source)
    def index(self, x: T.Any, *args: int) -> int:  #209 (line in Coconut source)
        return _coconut_tail_call_of(toRows(self).index)(x, *args)  #209 (line in Coconut source)


    def _over(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #211 (line in Coconut source)
        return Matrix(  #211 (line in Coconut source)
            tuple((tuple(map(func, xs)) for xs in self.elements)), self.width)  #212 (line in Coconut source)


    @_coconut_tco  #215 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #215 (line in Coconut source)
        return _coconut_tail_call_of(cmap)(func, self)  #215 (line in Coconut source)


    @_coconut_tco  #217 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_1]:  #217 (line in Coconut source)
        return _coconut_tail_call_of(flatten_)(self)  #217 (line in Coconut source)


    @_coconut_tco  #219 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> T.Any:  #219 (line in Coconut source)
        """The product of matrices, in which a scalar scales the other one."""  #220 (line in Coconut source)
        if (1, 1) in (size(self), size(other)):  #223 (line in Coconut source)
            return self * other  #222 (line in Coconut source)
        return _coconut_tail_call_of(mXm)(self, other)  #224 (line in Coconut source)


    @_coconut_tco  #227 (line in Coconut source)
    def __mempty__(self) -> T.Any:  #227 (line in Coconut source)
        return _coconut_tail_call_of(scalar)(one_like(flatten_(self)))  #227 (line in Coconut source)


    def __show__(self) -> str:  #229 (line in Coconut source)
        return (f"({rows(self)}><{cols(self)})\n []"  #230 (line in Coconut source)
            if not self.elements or not self.width  #231 (line in Coconut source)
            else f"({rows(self)}><{cols(self)})\n [ "  #232 (line in Coconut source)
            + "\n , ".join(table(", ", [[show(x) for x in xs] for xs in self.elements]))  #233 (line in Coconut source)
            + " ]")  #234 (line in Coconut source)


    def __repr__(self) -> str:  #237 (line in Coconut source)
        return (f"({rows(self)} >< {cols(self)})({[*flatten_(self),]!r})")  #238 (line in Coconut source)


    @staticmethod  #241 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Matrix[T.Any], str])]:  #242 (line in Coconut source)
        found = re.match(r"\s*\(\s*(\d+)\s*><\s*(\d+)\s*\)\s*\[([^\]]*)\]", s)  #243 (line in Coconut source)
        return ([(((_coconut_op_U3e_U3c)(int(found[1]), int(found[2])))(  #247 (line in Coconut source)
                        (readElement(x) for x in found[3].split(",") if x.strip())),  #248 (line in Coconut source)
                    s[found.end():]),]  #250 (line in Coconut source)
            if found  #253 (line in Coconut source)
            else [])  #254 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elements', 'width'))  #244 (line in Coconut source)

if TYPE_CHECKING:  #258 (line in Coconut source)
    @_coconut_tco  #258 (line in Coconut source)
    def readElement(s: str) -> T.Any:  #258 (line in Coconut source)
        """An element, as Haskell shows it."""  #258 (line in Coconut source)

        if ":+" in s:  #261 (line in Coconut source)
            re_part, im_part = s.strip().split(":+")  #262 (line in Coconut source)
            return complex(float(readElement(re_part)), float(readElement(im_part)))  #263 (line in Coconut source)
        if "(" in s:  #264 (line in Coconut source)
            return readElement(s.replace("(", "").replace(")", ""))  #264 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and int  #266 (line in Coconut source)
        found = readMaybe(s, _coconut.Annotated['int', _coconut_type_expr_0])  #266 (line in Coconut source)
        _coconut_case_match_to_4 = found  #267 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #268 (line in Coconut source)
        if TYPE_CHECKING:  #268 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #268 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #268 (line in Coconut source)
            n = _coconut.unmatched  #268 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #268 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #268 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_6[0]  #268 (line in Coconut source)
                _coconut_case_match_check_4 = True  #268 (line in Coconut source)
        if _coconut_case_match_check_4:  #268 (line in Coconut source)
            n = _coconut_match_set_name_n  #268 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #268 (line in Coconut source)
            return n  #268 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #269 (line in Coconut source)
            if TYPE_CHECKING:  #269 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #269 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #269 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #269 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #269 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #269 (line in Coconut source)
                return float(s)  #269 (line in Coconut source)


        if _coconut_case_match_check_4 is False:  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #267 (line in Coconut source)
                    _coconut.match_already_handled()  #267 (line in Coconut source)
                else:  #267 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #267 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #267 (line in Coconut source)

        raise _coconut_MatchError('match found:', _coconut_case_match_to_4)  #267 (line in Coconut source)

else:  #258 (line in Coconut source)
    @_coconut_tco  #258 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": 'T.Any'})  #258 (line in Coconut source)
    def readElement(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #258 (line in Coconut source)
        """An element, as Haskell shows it."""  #258 (line in Coconut source)
        while True:  #258 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #258 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #258 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #258 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #258 (line in Coconut source)
            if not _coconut_match_check_1:  #261 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #261 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #261 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_8  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  #261 (line in Coconut source)
                        _coconut_match_check_1 = True  #261 (line in Coconut source)
                if _coconut_match_check_1:  #261 (line in Coconut source)
                    s = _coconut_match_set_name_s  #261 (line in Coconut source)
                    if ":+" in s:  #261 (line in Coconut source)

                        re_part, im_part = s.strip().split(":+")  #262 (line in Coconut source)
                        return _coconut_tail_call_of(complex)(float(readElement(re_part)), float(readElement(im_part)))  #263 (line in Coconut source)
                    else:  #261 (line in Coconut source)
                        _coconut_match_check_1 = False  #261 (line in Coconut source)

            if not _coconut_match_check_1:  #264 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #264 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_9  #264 (line in Coconut source)
                    if not _coconut_match_kwargs:  #264 (line in Coconut source)
                        _coconut_match_check_1 = True  #264 (line in Coconut source)
                if _coconut_match_check_1:  #264 (line in Coconut source)
                    s = _coconut_match_set_name_s  #264 (line in Coconut source)
                    if "(" in s:  #264 (line in Coconut source)

                        try:  #264 (line in Coconut source)
                            _coconut_tre_check_0 = readElement is _coconut_recursive_func_1  #264 (line in Coconut source)
                        except _coconut.NameError:  #264 (line in Coconut source)
                            _coconut_tre_check_0 = False  #264 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #264 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (s.replace("(", "").replace(")", ""),), {}  #264 (line in Coconut source)
                            continue  #264 (line in Coconut source)
                        else:  #264 (line in Coconut source)
                            return _coconut_tail_call_of(readElement)(s.replace("(", "").replace(")", ""))  #264 (line in Coconut source)

                    else:  #264 (line in Coconut source)
                        _coconut_match_check_1 = False  #264 (line in Coconut source)

            if not _coconut_match_check_1:  #265 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #265 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #265 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_10  #265 (line in Coconut source)
                    if not _coconut_match_kwargs:  #265 (line in Coconut source)
                        _coconut_match_check_1 = True  #265 (line in Coconut source)
                if _coconut_match_check_1:  #265 (line in Coconut source)
                    s = _coconut_match_set_name_s  #265 (line in Coconut source)

                    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and int  #266 (line in Coconut source)
                    found = readMaybe(s, _coconut.Annotated['int', _coconut_type_expr_0])  #266 (line in Coconut source)
                    _coconut_case_match_to_4 = found  #267 (line in Coconut source)
                    _coconut_case_match_check_4 = False  # type: _coconut.bool  #268 (line in Coconut source)
                    if TYPE_CHECKING:  #268 (line in Coconut source)
                        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #268 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut.unmatched  #268 (line in Coconut source)
                        n = _coconut.unmatched  #268 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #268 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #268 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_6[0]  #268 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #268 (line in Coconut source)
                    if _coconut_case_match_check_4:  #268 (line in Coconut source)
                        n = _coconut_match_set_name_n  #268 (line in Coconut source)
                    if _coconut_case_match_check_4 is True:  #268 (line in Coconut source)
                        return n  #268 (line in Coconut source)
                    if _coconut_case_match_check_4 is False:  #269 (line in Coconut source)
                        if TYPE_CHECKING:  #269 (line in Coconut source)
                            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #269 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #269 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #269 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #269 (line in Coconut source)
                        if _coconut_case_match_check_4 is True:  #269 (line in Coconut source)
                            return float(s)  #269 (line in Coconut source)


                    if _coconut_case_match_check_4 is False:  #267 (line in Coconut source)
                        if TYPE_CHECKING:  #267 (line in Coconut source)
                            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #267 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #267 (line in Coconut source)
                                _coconut.match_already_handled()  #267 (line in Coconut source)
                            else:  #267 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_4)  #267 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_4)  #267 (line in Coconut source)

                    raise _coconut_MatchError('match found:', _coconut_case_match_to_4)  #267 (line in Coconut source)


            if _coconut_match_check_1 is False:  #258 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def readElement', _coconut_match_args, _coconut_match_kwargs)  #258 (line in Coconut source)
            return None  #258 (line in Coconut source)

    _coconut_recursive_func_1 = readElement  #258 (line in Coconut source)



def table(sep: str, cells: _coconut.typing.Sequence[_coconut.typing.Sequence[str]]) -> T.List[str]:  #272 (line in Coconut source)
    """Lines with columns that end at the same place."""  #273 (line in Coconut source)
    _coconut_where_widths_0 = [max(_coconut.map(len, column)) for column in zip(*cells)]  #277 (line in Coconut source)


    # Sizes:


    return [  #274 (line in Coconut source)
        sep.join((cell.rjust(n) for cell, n in zip(line, _coconut_where_widths_0))) for line in cells]  #275 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #272 (line in Coconut source)


def rows(m: Matrix[T.Any]) -> int:  #283 (line in Coconut source)
    """
    rows :: Matrix t -> Int
    """  #286 (line in Coconut source)
    return len(m.elements)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rows)  #283 (line in Coconut source)


def cols(m: Matrix[T.Any]) -> int:  #290 (line in Coconut source)
    """
    cols :: Matrix t -> Int
    """  #293 (line in Coconut source)
    return m.width  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cols)  #290 (line in Coconut source)


if TYPE_CHECKING:  #297 (line in Coconut source)
    @_coconut.typing.overload  #297 (line in Coconut source)
    def size(x: Matrix[T.Any]) -> (_coconut.typing.Tuple[int, int]):  #297 (line in Coconut source)
        """
    size :: Container c t => c t -> IndexOf c
    -- how many elements a Vector has, or (rows, cols)
    """  #297 (line in Coconut source)

        if _coconut.isinstance(x, Matrix):  #304 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Matrix[T.Any], None)), Matrix) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Matrix, None)), _coconut.typing.cast(Matrix[T.Any], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #304 (line in Coconut source)
            _coconut_case_x_0 = x  #304 (line in Coconut source)
            return (len(_coconut_case_x_0.elements), _coconut_case_x_0.width)  #304 (line in Coconut source)
        raise _coconut.NotImplementedError  #305 (line in Coconut source)
    @_coconut.typing.overload  #297 (line in Coconut source)
    def size(x: Vector[T.Any]) -> int:  #297 (line in Coconut source)
        """
    size :: Container c t => c t -> IndexOf c
    -- how many elements a Vector has, or (rows, cols)
    """  #297 (line in Coconut source)

        if _coconut.isinstance(x, Matrix):  #304 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Vector[T.Any], None)), Matrix) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Matrix, None)), _coconut.typing.cast(Vector[T.Any], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #304 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Matrix[T.Any], None)), Matrix) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(Matrix[T.Any], None)), _coconut.typing.cast(Matrix, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #304 (line in Coconut source)
            _coconut_case_x_0 = x  #304 (line in Coconut source)
            return (len(_coconut_case_x_0.elements), _coconut_case_x_0.width)  #304 (line in Coconut source)
        return len(x)  #305 (line in Coconut source)


    def size(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)
        """
    size :: Container c t => c t -> IndexOf c
    -- how many elements a Vector has, or (rows, cols)
    """  #297 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #297 (line in Coconut source)
else:  #297 (line in Coconut source)
    @_coconut_match_params('0 x')  #297 (line in Coconut source)
    def size(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)
        """
    size :: Container c t => c t -> IndexOf c
    -- how many elements a Vector has, or (rows, cols)
    """  #297 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #297 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #297 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #297 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #297 (line in Coconut source)
        if not _coconut_match_check_2:  #304 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #304 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #304 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_11, Matrix):  #304 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #304 (line in Coconut source)
                    if not _coconut_match_kwargs:  #304 (line in Coconut source)
                        _coconut_match_check_2 = True  #304 (line in Coconut source)
            if _coconut_match_check_2:  #304 (line in Coconut source)
                x = _coconut_match_set_name_x  #304 (line in Coconut source)

                return (len(x.elements), x.width)  #304 (line in Coconut source)

        if not _coconut_match_check_2:  #305 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #305 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #305 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #305 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #305 (line in Coconut source)
                if not _coconut_match_kwargs:  #305 (line in Coconut source)
                    _coconut_match_check_2 = True  #305 (line in Coconut source)
            if _coconut_match_check_2:  #305 (line in Coconut source)
                x = _coconut_match_set_name_x  #305 (line in Coconut source)

                return len(x)  #305 (line in Coconut source)



        if _coconut_match_check_2 is False:  #297 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def size', _coconut_match_args, _coconut_match_kwargs)  #297 (line in Coconut source)




def shSize(m: Matrix[T.Any]) -> str:  #308 (line in Coconut source)
    return f"({rows(m)}><{cols(m)})"  #308 (line in Coconut source)


# From and to lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shSize)  #308 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #314 (line in Coconut source)

def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> Vector[_coconut_typevar_A_2]:  #314 (line in Coconut source)
    """
    fromList :: Storable a => [a] -> Vector a
    """  #317 (line in Coconut source)
    return Vector(alike(xs))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #314 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def vector(xs: _coconut.typing.Iterable[float]) -> Vector[float]:  #321 (line in Coconut source)
    """
    vector :: [R] -> Vector R
    -- fromList, where ints become floats
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(fromList)((float(x) if (_coconut.isinstance)(x, int) else x for x in xs))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #321 (line in Coconut source)


def _coconut_op_U3e_U3c(r: int, c: int) -> T.Any:  #329 (line in Coconut source)
    """
    (><) :: Storable a => Int -> Int -> [a] -> Matrix a
    -- (2 >< 3)([1, 2, 3, 4, 5, 6]), which can also take the elements from an infinite iterator
    """  #333 (line in Coconut source)
    return _coconut_partial(_filled, r, c)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3c)  #329 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def _filled(r: int, c: int, xs: _coconut.typing.Iterable[T.Any]) -> Matrix[T.Any]:  #337 (line in Coconut source)
    """A matrix from its elements, row by row."""  #338 (line in Coconut source)
    _coconut_where_found_0 = alike(_coconut_iter_getitem(iter(xs), _coconut.slice(None, r * c)))  #344 (line in Coconut source)


    if len(_coconut_where_found_0) == r * c:  #341 (line in Coconut source)
        return Matrix(_chunks(c, _coconut_where_found_0, r), c)  #340 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"inconsistent list size = {len(_coconut_where_found_0)} in ({r}><{c})")  #342 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #337 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #347 (line in Coconut source)

def _chunks(c: int, xs: T.Tuple[_coconut_typevar_A_3, ...], r: int) -> T.Tuple[T.Tuple[_coconut_typevar_A_3, ...], ...]:  #347 (line in Coconut source)
    """r rows, of c elements each."""  #348 (line in Coconut source)
    return tuple((xs[i * c:(i + 1) * c] for i in range(r)))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunks)  #347 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def matrix(c: int, xs: _coconut.typing.Iterable[float]) -> Matrix[float]:  #352 (line in Coconut source)
    """
    matrix :: Int -> [R] -> Matrix R
    -- a matrix of floats with c columns
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(reshape)(c, vector(xs))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matrix)  #352 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #360 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def reshape(c: int, v: Vector[_coconut_typevar_A_4]) -> Matrix[_coconut_typevar_A_4]:  #360 (line in Coconut source)
    """
    reshape :: Storable t => Int -> Vector t -> Matrix t
    -- a matrix with c columns, from its elements, row by row
    """  #364 (line in Coconut source)
    _coconut_case_match_to_5 = c  #365 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #366 (line in Coconut source)
    if TYPE_CHECKING:  #366 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #366 (line in Coconut source)
    if _coconut_case_match_to_5 == 0:  #366 (line in Coconut source)
        _coconut_case_match_check_5 = True  #366 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #366 (line in Coconut source)
        return Matrix((), 0)  #366 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #367 (line in Coconut source)
        if TYPE_CHECKING:  #367 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #367 (line in Coconut source)
            assert c not in (0,)  #367 (line in Coconut source)
        _coconut_case_match_check_5 = True  #367 (line in Coconut source)
        if _coconut_case_match_check_5 and not (len(v) % c == 0):  #367 (line in Coconut source)
            _coconut_case_match_check_5 = False  #367 (line in Coconut source)

        if _coconut_case_match_check_5 is True:  #367 (line in Coconut source)
            if TYPE_CHECKING:  #367 (line in Coconut source)
                assert len(v) % c == 0  #367 (line in Coconut source)
            return Matrix(_chunks(c, tuple(v), len(v) // c), c)  #367 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"reshape: {len(v)} elements don't fill rows of {c}")  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reshape)  #360 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #371 (line in Coconut source)

def flatten_(m: Matrix[_coconut_typevar_A_5]) -> Vector[_coconut_typevar_A_5]:  #371 (line in Coconut source)
    """
    flatten :: Element t => Matrix t -> Vector t
    -- all of the elements, row by row (flatten is a Coconut built-in)
    """  #375 (line in Coconut source)
    return Vector(flatten(m.elements))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatten_)  #371 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #379 (line in Coconut source)

@_coconut_tco  #382 (line in Coconut source)
def fromLists(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_6]]) -> Matrix[_coconut_typevar_A_6]:  #379 (line in Coconut source)
    """
    fromLists :: Element t => [[t]] -> Matrix t
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(fromRows)([Vector(xs) for xs in xss])  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLists)  #379 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #386 (line in Coconut source)

def toLists(m: Matrix[_coconut_typevar_A_7]) -> T.List[T.List[_coconut_typevar_A_7]]:  #386 (line in Coconut source)
    """
    toLists :: Element t => Matrix t -> [[t]]
    """  #389 (line in Coconut source)
    return [[*xs,] for xs in m.elements]  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLists)  #386 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #393 (line in Coconut source)

def fromRows(vs: _coconut.typing.Iterable[_coconut.typing.Sequence[_coconut_typevar_A_8]]) -> Matrix[_coconut_typevar_A_8]:  #393 (line in Coconut source)
    """
    fromRows :: Element t => [Vector t] -> Matrix t
    -- rows with one element are as long as they have to be
    """  #397 (line in Coconut source)
    found = [tuple(v) for v in vs]  #398 (line in Coconut source)
    sizes = {*map(len, found)} - {1}  #399 (line in Coconut source)
    if len(sizes) > 1:  #400 (line in Coconut source)
        raise ValueError("fromRows expects vectors with equal sizes (or singletons)")  #401 (line in Coconut source)
    width = [*sizes, 1 if found else 0][0]  #402 (line in Coconut source)
    elements = alike(flatten((v if len(v) == width else v * width for v in found)))  #403 (line in Coconut source)
    return Matrix(_chunks(width, elements, len(found)), width)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRows)  #393 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #407 (line in Coconut source)

def toRows(m: Matrix[_coconut_typevar_A_9]) -> T.List[Vector[_coconut_typevar_A_9]]:  #407 (line in Coconut source)
    """
    toRows :: Element t => Matrix t -> [Vector t]
    """  #410 (line in Coconut source)
    return [Vector(xs) for xs in m.elements]  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRows)  #407 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #414 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def fromColumns(vs: _coconut.typing.Iterable[_coconut.typing.Sequence[_coconut_typevar_A_10]]) -> Matrix[_coconut_typevar_A_10]:  #414 (line in Coconut source)
    """
    fromColumns :: Element t => [Vector t] -> Matrix t
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(tr_)(fromRows(vs))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromColumns)  #414 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #421 (line in Coconut source)

@_coconut_tco  #424 (line in Coconut source)
def toColumns(m: Matrix[_coconut_typevar_A_11]) -> T.List[Vector[_coconut_typevar_A_11]]:  #421 (line in Coconut source)
    """
    toColumns :: Element t => Matrix t -> [Vector t]
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(toRows)(tr_(m))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toColumns)  #421 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #428 (line in Coconut source)

def asRow(v: Vector[_coconut_typevar_A_12]) -> Matrix[_coconut_typevar_A_12]:  #428 (line in Coconut source)
    """
    asRow :: Storable a => Vector a -> Matrix a
    """  #431 (line in Coconut source)
    return Matrix((tuple(v),), len(v))  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asRow)  #428 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #435 (line in Coconut source)

def asColumn(v: Vector[_coconut_typevar_A_13]) -> Matrix[_coconut_typevar_A_13]:  #435 (line in Coconut source)
    """
    asColumn :: Storable a => Vector a -> Matrix a
    """  #438 (line in Coconut source)
    return Matrix(tuple(((x,) for x in v)), 1)  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asColumn)  #435 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def row(xs: _coconut.typing.Iterable[float]) -> Matrix[float]:  #442 (line in Coconut source)
    """
    row :: [Double] -> Matrix Double
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of(asRow)(vector(xs))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(row)  #442 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def col(xs: _coconut.typing.Iterable[float]) -> Matrix[float]:  #449 (line in Coconut source)
    """
    col :: [Double] -> Matrix Double
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(asColumn)(vector(xs))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(col)  #449 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #456 (line in Coconut source)

@_coconut_tco  #459 (line in Coconut source)
def fromArray2D(a: Array[_coconut_typevar_A_14]) -> Matrix[_coconut_typevar_A_14]:  #456 (line in Coconut source)
    """
    fromArray2D :: Storable e => Array (Int, Int) e -> Matrix e
    """  #459 (line in Coconut source)
    (_coconut_where_r0_0, _coconut_where_c0_0), (_coconut_where_r1_0, _coconut_where_c1_0) = bounds(a)  #461 (line in Coconut source)


    # Transposing:


    return _coconut_tail_call_of(((_coconut_op_U3e_U3c)(_coconut_where_r1_0 - _coconut_where_r0_0 + 1, _coconut_where_c1_0 - _coconut_where_c0_0 + 1)))(elems(a))  #460 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromArray2D)  #456 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def tr_(x: T.Any) -> T.Any:  #467 (line in Coconut source)
    """
    tr' :: Transposable m mt => m -> mt
    -- a matrix's transpose, without taking the conjugates of complex numbers
    """  #471 (line in Coconut source)
    if (defines)(x, "__transpose__"):  #474 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__transpose__"))()  #473 (line in Coconut source)
    return Matrix(tuple(zip(*x.elements)) if x.elements else ((),) * x.width, rows(x))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tr_)  #467 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def tr(x: T.Any) -> T.Any:  #479 (line in Coconut source)
    """
    tr :: Transposable m mt => m -> mt
    -- a matrix's transpose, or a complex one's conjugate transpose
    """  #483 (line in Coconut source)
    if (_coconut.isinstance)(x, Matrix):  #484 (line in Coconut source)
        return _coconut_tail_call_of(conj)(tr_(x))  #484 (line in Coconut source)
    return _coconut_tail_call_of(tr_)(x)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tr)  #479 (line in Coconut source)


def _is_complex(x: T.Any) -> bool:  #487 (line in Coconut source)
    """Whether a Vector or Matrix has complex elements."""  #488 (line in Coconut source)
    return any(((_coconut.isinstance)(y, complex) for y in _first(x)))  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_complex)  #487 (line in Coconut source)


def _first(x: T.Any) -> _coconut.typing.Sequence[T.Any]:  #492 (line in Coconut source)
    """The first element of a Vector or Matrix, if it has any."""  #493 (line in Coconut source)
    return (x.elements[0] if x.elements else ())[:1] if (_coconut.isinstance)(x, Matrix) else x[:1]  #494 (line in Coconut source)


# What can be done to both vectors and matrices:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #492 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def conj(x: T.Any) -> T.Any:  #500 (line in Coconut source)
    """
    conj :: Container c e => c e -> c e
    """  #503 (line in Coconut source)
    if _is_complex(x):  #504 (line in Coconut source)
        return _coconut_tail_call_of(x._over)(((lambda _coconut_obj: _coconut_obj.conjugate()) if TYPE_CHECKING else _coconut.operator.methodcaller("conjugate")))  #504 (line in Coconut source)
    return x  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conj)  #500 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def cmap(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #507 (line in Coconut source)
    """
    cmap :: (Element b, Container c e) => (e -> b) -> c e -> c b
    """  #510 (line in Coconut source)
    if (_coconut.isinstance)(x, Matrix):  #513 (line in Coconut source)
        return _coconut_tail_call_of(reshape_like)(x, alike(map(func, flatten_(x))))  #512 (line in Coconut source)
    return Vector(alike(map(func, x)))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmap)  #507 (line in Coconut source)


def reshape_like(m: Matrix[T.Any], xs: T.Tuple[T.Any, ...]) -> T.Any:  #518 (line in Coconut source)
    """A matrix of m's size, with other elements."""  #519 (line in Coconut source)
    return Matrix(_chunks(m.width, xs, rows(m)), m.width)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reshape_like)  #518 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def _elements(x: T.Any) -> _coconut.typing.Sequence[T.Any]:  #523 (line in Coconut source)
    """A Vector's or a Matrix's elements."""  #524 (line in Coconut source)
    if (_coconut.isinstance)(x, Matrix):  #525 (line in Coconut source)
        return _coconut_tail_call_of(flatten_)(x)  #525 (line in Coconut source)
    return x  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elements)  #523 (line in Coconut source)


def _place(x: T.Any, i: int) -> T.Any:  #528 (line in Coconut source)
    """Where the ith element of a Vector or Matrix is."""  #529 (line in Coconut source)
    return divmod(i, x.width) if (_coconut.isinstance)(x, Matrix) else i  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_place)  #528 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #533 (line in Coconut source)

def scalar(x: _coconut_typevar_A_15) -> Matrix[_coconut_typevar_A_15]:  #533 (line in Coconut source)
    """
    scalar :: Container c e => e -> c e
    -- a (1 >< 1) matrix, which a number by itself is turned into in arithmetic
    """  #537 (line in Coconut source)
    return Matrix(((x,),), 1)  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scalar)  #533 (line in Coconut source)


if TYPE_CHECKING:  #541 (line in Coconut source)
    @_coconut.typing.overload  #541 (line in Coconut source)
    def konst(x: T.Any, d: (_coconut.typing.Tuple[int, int])) -> Matrix[T.Any]:  #541 (line in Coconut source)
        """
    konst :: Konst e d c => e -> d -> c e
    -- konst(x, n) is a Vector with n of x, and konst(x, (r, c)) a Matrix
    """  #541 (line in Coconut source)

        if _coconut.isinstance(d, _coconut.abc.Sequence) and _coconut.len(d) == 2:  #548 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.abc.Sequence) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.list) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.tuple) or _coconut.sequence_fits(_coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #548 (line in Coconut source)
            r = d[0]  # pyright: ignore[reportGeneralTypeIssues]  #548 (line in Coconut source)
            c = d[1]  # pyright: ignore[reportGeneralTypeIssues]  #548 (line in Coconut source)
            return Matrix(((x,) * c,) * r, c)  #548 (line in Coconut source)
        raise _coconut.NotImplementedError  #549 (line in Coconut source)
    @_coconut.typing.overload  #541 (line in Coconut source)
    def konst(x: T.Any, d: int) -> Vector[T.Any]:  #541 (line in Coconut source)
        """
    konst :: Konst e d c => e -> d -> c e
    -- konst(x, n) is a Vector with n of x, and konst(x, (r, c)) a Matrix
    """  #541 (line in Coconut source)

        if _coconut.isinstance(d, _coconut.abc.Sequence) and _coconut.len(d) == 2:  #548 (line in Coconut source)
            raise _coconut.NotImplementedError  #548 (line in Coconut source)
        n = d  #549 (line in Coconut source)
        return Vector([x,] * n)  #549 (line in Coconut source)


    def konst(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #541 (line in Coconut source)
        """
    konst :: Konst e d c => e -> d -> c e
    -- konst(x, n) is a Vector with n of x, and konst(x, (r, c)) a Matrix
    """  #541 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #541 (line in Coconut source)
else:  #541 (line in Coconut source)
    @_coconut_match_params(('2 x, _coconut_match_arg_1', '0 x, n'))  #541 (line in Coconut source)
    def konst(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #541 (line in Coconut source)
        """
    konst :: Konst e d c => e -> d -> c e
    -- konst(x, n) is a Vector with n of x, and konst(x, (r, c)) a Matrix
    """  #541 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #541 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #541 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #541 (line in Coconut source)
        if not _coconut_match_check_3:  #548 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #548 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #548 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #548 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #548 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_13[0]  #548 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_13[1]  #548 (line in Coconut source)
                    if not _coconut_match_kwargs:  #548 (line in Coconut source)
                        _coconut_match_check_3 = True  #548 (line in Coconut source)
            if _coconut_match_check_3:  #548 (line in Coconut source)
                x = _coconut_match_set_name_x  #548 (line in Coconut source)
                r = _coconut_match_set_name_r  #548 (line in Coconut source)
                c = _coconut_match_set_name_c  #548 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #548 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, (r, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #548 (line in Coconut source)

                return Matrix(((x,) * c,) * r, c)  #548 (line in Coconut source)

        if not _coconut_match_check_3:  #549 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #549 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #549 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #549 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #549 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_15  #549 (line in Coconut source)
                if not _coconut_match_kwargs:  #549 (line in Coconut source)
                    _coconut_match_check_3 = True  #549 (line in Coconut source)
            if _coconut_match_check_3:  #549 (line in Coconut source)
                x = _coconut_match_set_name_x  #549 (line in Coconut source)
                n = _coconut_match_set_name_n  #549 (line in Coconut source)

                return Vector([x,] * n)  #549 (line in Coconut source)



        if _coconut_match_check_3 is False:  #541 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def konst', _coconut_match_args, _coconut_match_kwargs)  #541 (line in Coconut source)




if TYPE_CHECKING:  #552 (line in Coconut source)
    @_coconut.typing.overload  #552 (line in Coconut source)
    @_coconut_tco  #552 (line in Coconut source)
    def build(d: (_coconut.typing.Tuple[int, int]), func: _coconut.typing.Callable[[int, int], T.Any]) -> Matrix[T.Any]:  #552 (line in Coconut source)
        """
    build :: Build d f c e => d -> f -> c e
    -- build(n, f) is a Vector of f(0), f(1), …, and build((r, c), f) a Matrix of f(i, j)
    """  #552 (line in Coconut source)

        if _coconut.isinstance(d, _coconut.abc.Sequence) and _coconut.len(d) == 2:  #559 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.abc.Sequence) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.list) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.tuple) or _coconut.sequence_fits(_coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #559 (line in Coconut source)
            r = d[0]  # pyright: ignore[reportGeneralTypeIssues]  #559 (line in Coconut source)
            c = d[1]  # pyright: ignore[reportGeneralTypeIssues]  #559 (line in Coconut source)
            return ((_coconut_op_U3e_U3c)(r, c))((func(i, j) for i in range(r) for j in range(c)))  #559 (line in Coconut source)
        raise _coconut.NotImplementedError  #560 (line in Coconut source)
    @_coconut.typing.overload  #552 (line in Coconut source)
    @_coconut_tco  #552 (line in Coconut source)
    def build(d: int, func: _coconut.typing.Callable[[int], T.Any]) -> Vector[T.Any]:  #552 (line in Coconut source)
        """
    build :: Build d f c e => d -> f -> c e
    -- build(n, f) is a Vector of f(0), f(1), …, and build((r, c), f) a Matrix of f(i, j)
    """  #552 (line in Coconut source)

        if _coconut.isinstance(d, _coconut.abc.Sequence) and _coconut.len(d) == 2:  #559 (line in Coconut source)
            raise _coconut.NotImplementedError  #559 (line in Coconut source)
        n = d  #560 (line in Coconut source)
        return fromList(map(func, range(n)))  #560 (line in Coconut source)


    @_coconut_tco  #552 (line in Coconut source)
    def build(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #552 (line in Coconut source)
        """
    build :: Build d f c e => d -> f -> c e
    -- build(n, f) is a Vector of f(0), f(1), …, and build((r, c), f) a Matrix of f(i, j)
    """  #552 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #552 (line in Coconut source)
else:  #552 (line in Coconut source)
    @_coconut_tco  #552 (line in Coconut source)
    @_coconut_match_params(('1 _coconut_match_arg_0, func', '0 n, func'))  #552 (line in Coconut source)
    def build(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #552 (line in Coconut source)
        """
    build :: Build d f c e => d -> f -> c e
    -- build(n, f) is a Vector of f(0), f(1), …, and build((r, c), f) a Matrix of f(i, j)
    """  #552 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #552 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #552 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #552 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #552 (line in Coconut source)
        if not _coconut_match_check_4:  #559 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #559 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #559 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #559 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #559 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2):  #559 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_16[0]  #559 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_16[1]  #559 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_17  #559 (line in Coconut source)
                    if not _coconut_match_kwargs:  #559 (line in Coconut source)
                        _coconut_match_check_4 = True  #559 (line in Coconut source)
            if _coconut_match_check_4:  #559 (line in Coconut source)
                r = _coconut_match_set_name_r  #559 (line in Coconut source)
                c = _coconut_match_set_name_c  #559 (line in Coconut source)
                func = _coconut_match_set_name_func  #559 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #559 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((r, c), func)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #559 (line in Coconut source)

                return _coconut_tail_call_of(((_coconut_op_U3e_U3c)(r, c)))((func(i, j) for i in range(r) for j in range(c)))  #559 (line in Coconut source)

        if not _coconut_match_check_4:  #560 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #560 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #560 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #560 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #560 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_18  #560 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_19  #560 (line in Coconut source)
                if not _coconut_match_kwargs:  #560 (line in Coconut source)
                    _coconut_match_check_4 = True  #560 (line in Coconut source)
            if _coconut_match_check_4:  #560 (line in Coconut source)
                n = _coconut_match_set_name_n  #560 (line in Coconut source)
                func = _coconut_match_set_name_func  #560 (line in Coconut source)

                return _coconut_tail_call_of(fromList)(map(func, range(n)))  #560 (line in Coconut source)



        if _coconut_match_check_4 is False:  #552 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def build', _coconut_match_args, _coconut_match_kwargs)  #552 (line in Coconut source)




@_coconut_tco  #563 (line in Coconut source)
def ident_(n: int) -> Matrix[float]:  #563 (line in Coconut source)
    """
    ident :: (Num a, Element a) => Int -> Matrix a
    -- the (n >< n) identity (ident is a Coconut built-in)
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of(diag)(konst(1.0, n))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ident_)  #563 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #571 (line in Coconut source)

@_coconut_tco  #574 (line in Coconut source)
def diag(v: Vector[_coconut_typevar_A_16]) -> Matrix[_coconut_typevar_A_16]:  #571 (line in Coconut source)
    """
    diag :: (Num a, Element a) => Vector a -> Matrix a
    """  #574 (line in Coconut source)
    return _coconut_tail_call_of(diagRect)(zero_like(v), v, len(v), len(v))  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diag)  #571 (line in Coconut source)


@_coconut_tco  #578 (line in Coconut source)
def diagl(xs: _coconut.typing.Iterable[float]) -> Matrix[float]:  #578 (line in Coconut source)
    """
    diagl :: [Double] -> Matrix Double
    """  #581 (line in Coconut source)
    return _coconut_tail_call_of(diag)(vector(xs))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diagl)  #578 (line in Coconut source)


@_coconut_tco  #585 (line in Coconut source)
def diagRect(z: T.Any, v: Vector[T.Any], r: int, c: int) -> Matrix[T.Any]:  #585 (line in Coconut source)
    """
    diagRect :: Storable t => t -> Vector t -> Int -> Int -> Matrix t
    -- an (r >< c) matrix with v on its diagonal, and z elsewhere
    """  #589 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut_op_U3e_U3c)(r, c)))(  #590 (line in Coconut source)
        (v[i] if i == j and i < len(v) else z for i in range(r) for j in range(c)))  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diagRect)  #585 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #595 (line in Coconut source)

def takeDiag(m: Matrix[_coconut_typevar_A_17]) -> Vector[_coconut_typevar_A_17]:  #595 (line in Coconut source)
    """
    takeDiag :: Element t => Matrix t -> Vector t
    """  #598 (line in Coconut source)
    return Vector((m.elements[i][i] for i in range(min(size(m)))))  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeDiag)  #595 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def linspace(n: int, ends: (_coconut.typing.Tuple[T.Any, T.Any])) -> Vector[T.Any]:  #602 (line in Coconut source)
    """
    linspace :: (Fractional e, Container Vector e) => Int -> (e, e) -> Vector e
    -- n evenly spaced numbers, from one end to the other
    """  #606 (line in Coconut source)
    a, b = ends  #607 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(  #608 (line in Coconut source)
        [(a + b) / 2,] if n == 1 else [a + (b - a) / (n - 1) * i for i in range(n)])  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linspace)  #602 (line in Coconut source)


def range_(n: int) -> Vector[int]:  #613 (line in Coconut source)
    """
    range :: Int -> Vector I
    -- the indices from 0 to n - 1
    """  #617 (line in Coconut source)
    return Vector(range(n))  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(range_)  #613 (line in Coconut source)


def idxs(xs: _coconut.typing.Iterable[int]) -> Vector[int]:  #621 (line in Coconut source)
    """
    idxs :: [Int] -> Vector I
    """  #624 (line in Coconut source)
    return Vector(xs)  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(idxs)  #621 (line in Coconut source)


@_coconut_tco  #628 (line in Coconut source)
def assoc(d: T.Any, z: T.Any, found: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #628 (line in Coconut source)
    """
    assoc :: Container c e => IndexOf c -> e -> [(IndexOf c, e)] -> c e
    -- a Vector or Matrix of a size, with the elements at some places, and z everywhere else
    """  #632 (line in Coconut source)
    return _coconut_tail_call_of(accum)(konst(z, d), (lambda x, _old: x), found)  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assoc)  #628 (line in Coconut source)


@_coconut_tco  #636 (line in Coconut source)
def accum(x: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], found: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #636 (line in Coconut source)
    """
    accum :: Container c e => c e -> (e -> e -> e) -> [(IndexOf c, e)] -> c e
    -- with func(new, old) at each place that there's something new for
    """  #640 (line in Coconut source)
    before = _elements(x)  #641 (line in Coconut source)
    if TYPE_CHECKING:  #642 (line in Coconut source)
        _coconut_lambda_1 = (lambda acc, _coconut_lambda_arg_1: ([({**acc, k: func(y, acc[k] if k in acc else before[k])}) for [k, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #643 (line in Coconut source)
    else:  #642 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #642 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #642 (line in Coconut source)
            if TYPE_CHECKING:  #642 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut.unmatched  #642 (line in Coconut source)
                _coconut_match_set_name_k = _coconut.unmatched  #642 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #642 (line in Coconut source)
                acc = _coconut.unmatched  #643 (line in Coconut source)
                k = _coconut.unmatched  #643 (line in Coconut source)
                y = _coconut.unmatched  #643 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #642 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #642 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs)):  #642 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (k, y))', _coconut_match_args, _coconut_match_kwargs)  #642 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_match_args[0]  #642 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_args[1]  #642 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #642 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (k, y))', _coconut_match_args, _coconut_match_kwargs)  #642 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_match_temp_20[0]  #642 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_20[1]  #642 (line in Coconut source)
            if _coconut_match_kwargs:  #642 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (k, y))', _coconut_match_args, _coconut_match_kwargs)  #642 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #642 (line in Coconut source)
            k = _coconut_match_set_name_k  #642 (line in Coconut source)
            y = _coconut_match_set_name_y  #642 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #642 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (acc, (k, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #642 (line in Coconut source)
            return {**acc, k: func(y, acc[k] if k in acc else before[k])}  #643 (line in Coconut source)

    changes = reduce(  #642 (line in Coconut source)
        (((lambda acc, _coconut_lambda_arg_1: ([({**acc, k: func(y, acc[k] if k in acc else before[k])}) for [k, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #643 (line in Coconut source)
        [(k[0] * x.width + k[1] if (_coconut.isinstance)(k, tuple) else k, y) for k, y in found], {})  #644 (line in Coconut source)
    elements = alike((changes.get(i, y) for i, y in enumerate(before)))  #647 (line in Coconut source)
    if (_coconut.isinstance)(x, Matrix):  #648 (line in Coconut source)
        return _coconut_tail_call_of(reshape_like)(x, elements)  #648 (line in Coconut source)
    return Vector(elements)  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accum)  #636 (line in Coconut source)


if TYPE_CHECKING:  #651 (line in Coconut source)
    _coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #651 (line in Coconut source)
    @_coconut.typing.overload  #651 (line in Coconut source)
    def atIndex(x: Matrix[_coconut_typevar_A_18], i: (_coconut.typing.Tuple[int, int])) -> _coconut_typevar_A_18:  #651 (line in Coconut source)
        """
    atIndex :: Container c e => c e -> IndexOf c -> e
    """  #651 (line in Coconut source)

        _coconut_case_item_10 = i  #657 (line in Coconut source)
        if _coconut.isinstance(x, Matrix) and _coconut.bool():  #657 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Matrix[_coconut_typevar_A_18], None)), Matrix) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Matrix, None)), _coconut.typing.cast(Matrix[_coconut_typevar_A_18], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #657 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.abc.Sequence) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.list) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[int, int]), None)), _coconut.tuple) or _coconut.sequence_fits(_coconut.typing.cast(_coconut.typing.Tuple[int, int], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #657 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence)  #657 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  #657 (line in Coconut source)
            _coconut_case_x_1 = x  #657 (line in Coconut source)
            _coconut_case_i_2 = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #657 (line in Coconut source)
            j = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #657 (line in Coconut source)
            return _coconut_case_x_1.elements[_coconut_case_i_2][j]  #657 (line in Coconut source)
        raise _coconut.NotImplementedError  #658 (line in Coconut source)
    @_coconut.typing.overload  #651 (line in Coconut source)
    def atIndex(x: Vector[_coconut_typevar_A_18], i: int) -> _coconut_typevar_A_18:  #651 (line in Coconut source)
        """
    atIndex :: Container c e => c e -> IndexOf c -> e
    """  #651 (line in Coconut source)

        _coconut_case_item_11 = i  #657 (line in Coconut source)
        if _coconut.isinstance(x, Matrix) and _coconut.bool():  #657 (line in Coconut source)
            raise _coconut.NotImplementedError  #657 (line in Coconut source)
        _coconut_case_x_2 = x  #658 (line in Coconut source)
        _coconut_case_i_3 = i  #658 (line in Coconut source)
        return tuple(_coconut_case_x_2)[_coconut_case_i_3]  #658 (line in Coconut source)


    def atIndex(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #651 (line in Coconut source)
        """
    atIndex :: Container c e => c e -> IndexOf c -> e
    """  #651 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #651 (line in Coconut source)
else:  #651 (line in Coconut source)
    @_coconut_match_params(('2 x, _coconut_match_arg_1', '0 x, i'))  #651 (line in Coconut source)
    def atIndex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #651 (line in Coconut source)
        """
    atIndex :: Container c e => c e -> IndexOf c -> e
    """  #651 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #651 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #651 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #651 (line in Coconut source)
        if not _coconut_match_check_5:  #657 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #657 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], Matrix):  #657 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #657 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #657 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2):  #657 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_21[0]  #657 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_21[1]  #657 (line in Coconut source)
                        if not _coconut_match_kwargs:  #657 (line in Coconut source)
                            _coconut_match_check_5 = True  #657 (line in Coconut source)
            if _coconut_match_check_5:  #657 (line in Coconut source)
                x = _coconut_match_set_name_x  #657 (line in Coconut source)
                i = _coconut_match_set_name_i  #657 (line in Coconut source)
                j = _coconut_match_set_name_j  #657 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #657 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x `isinstance` Matrix, (i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #657 (line in Coconut source)

                return x.elements[i][j]  #657 (line in Coconut source)

        if not _coconut_match_check_5:  #658 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #658 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #658 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #658 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #658 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_23  #658 (line in Coconut source)
                if not _coconut_match_kwargs:  #658 (line in Coconut source)
                    _coconut_match_check_5 = True  #658 (line in Coconut source)
            if _coconut_match_check_5:  #658 (line in Coconut source)
                x = _coconut_match_set_name_x  #658 (line in Coconut source)
                i = _coconut_match_set_name_i  #658 (line in Coconut source)

                return tuple(x)[i]  #658 (line in Coconut source)



        if _coconut_match_check_5 is False:  #651 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def atIndex[A]', _coconut_match_args, _coconut_match_kwargs)  #651 (line in Coconut source)




@_coconut_tco  #661 (line in Coconut source)
def _extreme(name: str, pick: T.Any, x: T.Any) -> T.Any:  #661 (line in Coconut source)
    """Where the first greatest or least element is (by its magnitude, for complex ones)."""  #662 (line in Coconut source)
    found = _elements(x)  #663 (line in Coconut source)
    if not found:  #664 (line in Coconut source)
        raise ValueError(f"{name} of empty {type(x).__name__}")  #665 (line in Coconut source)
    keys = [*map(abs, found),] if _is_complex(x) else found  #666 (line in Coconut source)
    return _coconut_tail_call_of(_place)(x, pick(range(len(keys)), key=keys.__getitem__))  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extreme)  #661 (line in Coconut source)


@_coconut_tco  #670 (line in Coconut source)
def maxIndex(x: T.Any) -> T.Any:  #670 (line in Coconut source)
    """
    maxIndex :: Container c e => c e -> IndexOf c
    """  #673 (line in Coconut source)
    return _coconut_tail_call_of(_extreme)("maxIndex", max, x)  #674 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxIndex)  #670 (line in Coconut source)


@_coconut_tco  #677 (line in Coconut source)
def minIndex(x: T.Any) -> T.Any:  #677 (line in Coconut source)
    """
    minIndex :: Container c e => c e -> IndexOf c
    """  #680 (line in Coconut source)
    return _coconut_tail_call_of(_extreme)("minIndex", min, x)  #681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minIndex)  #677 (line in Coconut source)


@_coconut_tco  #684 (line in Coconut source)
def maxElement(x: T.Any) -> T.Any:  #684 (line in Coconut source)
    """
    maxElement :: Container c e => c e -> e
    """  #687 (line in Coconut source)
    return _coconut_tail_call_of(atIndex)(x, _extreme("maxElement", max, x))  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxElement)  #684 (line in Coconut source)


@_coconut_tco  #691 (line in Coconut source)
def minElement(x: T.Any) -> T.Any:  #691 (line in Coconut source)
    """
    minElement :: Container c e => c e -> e
    """  #694 (line in Coconut source)
    return _coconut_tail_call_of(atIndex)(x, _extreme("minElement", min, x))  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minElement)  #691 (line in Coconut source)


def sumElements(x: T.Any) -> T.Any:  #698 (line in Coconut source)
    """
    sumElements :: Container c e => c e -> e
    """  #701 (line in Coconut source)
    _coconut_where_found_1 = _elements(x)  #703 (line in Coconut source)


    return sum(_coconut_where_found_1, zero_like(_coconut_where_found_1))  #702 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumElements)  #698 (line in Coconut source)


def prodElements(x: T.Any) -> T.Any:  #706 (line in Coconut source)
    """
    prodElements :: Container c e => c e -> e
    """  #709 (line in Coconut source)
    _coconut_where_found_2 = _elements(x)  #711 (line in Coconut source)


    return reduce((_coconut.operator.mul), _coconut_where_found_2, one_like(_coconut_where_found_2))  #710 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(prodElements)  #706 (line in Coconut source)


@_coconut_tco  #714 (line in Coconut source)
def step(x: T.Any) -> T.Any:  #714 (line in Coconut source)
    """
    step :: (Ord e, Container c e) => c e -> c e
    -- 1 where an element is greater than 0, and 0 elsewhere
    """  #718 (line in Coconut source)
    found = _elements(x)  #719 (line in Coconut source)
    zero = zero_like(found)  #720 (line in Coconut source)
    return _coconut_tail_call_of(x._over)(lambda y: zero + (y > zero))  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(step)  #714 (line in Coconut source)


@_coconut_tco  #724 (line in Coconut source)
def cond(a: T.Any, b: T.Any, l: T.Any, e: T.Any, g: T.Any) -> T.Any:  #724 (line in Coconut source)
    """
    cond :: (Ord e, Container c e, Container c x) => c e -> c e -> c x -> c x -> c x -> c x
    -- what l has where a is less than b, what e has where they're equal, and g elsewhere
    """  #728 (line in Coconut source)
    found = [as_matrix(x) for x in (a, b, l, e, g)]  #729 (line in Coconut source)
    chosen = [  #730 (line in Coconut source)
        alike(  #731 (line in Coconut source)
            (z if x < y else u if x == y else w for x, y, z, u, w in zip(*line)))  #732 (line in Coconut source)
        for line in zip(*(m.elements for m in _conformed(found)))]  #734 (line in Coconut source)
    result = fromLists(chosen)  #736 (line in Coconut source)
    if any(((_coconut.isinstance)(x, Vector) for x in (a, b, l, e, g))):  #739 (line in Coconut source)
        return _coconut_tail_call_of(flatten_)(result)  #738 (line in Coconut source)
    return result  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cond)  #724 (line in Coconut source)


@_coconut_tco  #744 (line in Coconut source)
def as_matrix(x: T.Any) -> T.Any:  #744 (line in Coconut source)
    """A matrix, from one, or a number, or a Vector (as a row)."""  #745 (line in Coconut source)
    if (_coconut.isinstance)(x, Matrix):  #746 (line in Coconut source)
        return x  #746 (line in Coconut source)
    if (_coconut.isinstance)(x, Vector):  #746 (line in Coconut source)
        return _coconut_tail_call_of(asRow)(x)  #746 (line in Coconut source)
    return _coconut_tail_call_of(scalar)(x)  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(as_matrix)  #744 (line in Coconut source)


def find(pred: _coconut.typing.Callable[[T.Any], bool], x: T.Any) -> T.List[T.Any]:  #749 (line in Coconut source)
    """
    find :: Container c e => (e -> Bool) -> c e -> [IndexOf c]
    """  #752 (line in Coconut source)
    return [_place(x, i) for i, y in enumerate(_elements(x)) if pred(y)]  #753 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #749 (line in Coconut source)


@_coconut_tco  #756 (line in Coconut source)
def cmod(m: int, x: T.Any) -> T.Any:  #756 (line in Coconut source)
    """
    cmod :: (Integral e, Container c e) => e -> c e -> c e
    """  #759 (line in Coconut source)
    if m:  #760 (line in Coconut source)
        return _coconut_tail_call_of(x._over)((_coconut_complex_partial(_coconut.operator.mod, {1: m}, 2, ())))  #760 (line in Coconut source)
    return _coconut_tail_call_of(error)("cmod 0")  #760 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmod)  #756 (line in Coconut source)


@_coconut_tco  #763 (line in Coconut source)
def arctan2(y: T.Any, x: T.Any) -> T.Any:  #763 (line in Coconut source)
    """
    arctan2 :: (Fractional e, Container c e) => c e -> c e -> c e
    """  #766 (line in Coconut source)
    return _coconut_tail_call_of(y._arithmetic)(_atan2, x)  #767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arctan2)  #763 (line in Coconut source)


@_coconut_tco  #770 (line in Coconut source)
def toInt(x: T.Any) -> T.Any:  #770 (line in Coconut source)
    """
    toInt :: Container c e => c e -> c I
    """  #773 (line in Coconut source)
    return _coconut_tail_call_of(x._over)(lambda y: int(y.real))  #774 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toInt)  #770 (line in Coconut source)


@_coconut_tco  #777 (line in Coconut source)
def fromInt(x: T.Any) -> T.Any:  #777 (line in Coconut source)
    """
    fromInt :: Container c e => c I -> c e
    -- as floats
    """  #781 (line in Coconut source)
    return _coconut_tail_call_of(x._over)(float)  #782 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromInt)  #777 (line in Coconut source)


toZ = toInt  #: toZ :: Container c e => c e -> c Z  #785 (line in Coconut source)
fromZ = fromInt  #: fromZ :: Container c e => c Z -> c e  #786 (line in Coconut source)


@_coconut_tco  #789 (line in Coconut source)
def roundVector(v: T.Any) -> T.Any:  #789 (line in Coconut source)
    """
    roundVector :: Vector Double -> Vector Double
    """  #792 (line in Coconut source)
    return _coconut_tail_call_of(v._over)(lambda x: float(round(x)))  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundVector)  #789 (line in Coconut source)


@_coconut_tco  #796 (line in Coconut source)
def complex_(x: T.Any) -> T.Any:  #796 (line in Coconut source)
    """
    complex :: Complexable c => c t -> c (ComplexOf t)
    """  #799 (line in Coconut source)
    return _coconut_tail_call_of(x._over)(complex)  #800 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complex_)  #796 (line in Coconut source)


@_coconut_tco  #803 (line in Coconut source)
def toComplex(parts: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.Any:  #803 (line in Coconut source)
    """
    toComplex :: (Complexable c, RealElement t) => (c t, c t) -> c (Complex t)
    """  #806 (line in Coconut source)
    return _coconut_tail_call_of(parts[0]._arithmetic)(complex, parts[1])  #807 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toComplex)  #803 (line in Coconut source)


def fromComplex(x: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #810 (line in Coconut source)
    """
    fromComplex :: (Complexable c, RealElement t) => c (Complex t) -> (c t, c t)
    """  #813 (line in Coconut source)
    return (x._over(((lambda _coconut_obj: _coconut_obj.real) if TYPE_CHECKING else _coconut.operator.attrgetter("real"))), x._over(((lambda _coconut_obj: _coconut_obj.imag) if TYPE_CHECKING else _coconut.operator.attrgetter("imag"))))  #814 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromComplex)  #810 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #817 (line in Coconut source)

def sortVector(v: Vector[_coconut_typevar_A_19]) -> Vector[_coconut_typevar_A_19]:  #817 (line in Coconut source)
    """
    sortVector :: (Ord t, Element t) => Vector t -> Vector t
    """  #820 (line in Coconut source)
    return Vector(sorted(T.cast(T.Any, v)))  #821 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortVector)  #817 (line in Coconut source)


def sortIndex(v: Vector[T.Any]) -> Vector[int]:  #824 (line in Coconut source)
    """
    sortIndex :: (Ord t, Element t) => Vector t -> Vector I
    -- where each element of the sorted vector is
    """  #828 (line in Coconut source)
    return Vector(sorted(range(len(v)), key=v.__getitem__))  #829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortIndex)  #824 (line in Coconut source)


def scale(x: T.Any, y: T.Any) -> T.Any:  #832 (line in Coconut source)
    """
    scale :: Linear t c => t -> c t -> c t
    """  #835 (line in Coconut source)
    return x * y  #836 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #832 (line in Coconut source)


def add(x: T.Any, y: T.Any) -> T.Any:  #839 (line in Coconut source)
    """
    add :: Additive c => c -> c -> c
    """  #842 (line in Coconut source)
    return x + y  #843 (line in Coconut source)


# Parts of vectors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #839 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #849 (line in Coconut source)

@_coconut_tco  #853 (line in Coconut source)
def subVector(start: int, n: int, v: Vector[_coconut_typevar_A_20]) -> Vector[_coconut_typevar_A_20]:  #849 (line in Coconut source)
    """
    subVector :: Storable t => Int -> Int -> Vector t -> Vector t
    -- n elements from a start
    """  #853 (line in Coconut source)
    if 0 <= start and 0 <= n and start + n <= len(v):  #856 (line in Coconut source)
        return Vector(tuple(v)[start:start + n])  #855 (line in Coconut source)
    return _coconut_tail_call_of(error)("subVector out of range")  #857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subVector)  #849 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #861 (line in Coconut source)

def takesV(ns: _coconut.typing.Sequence[int], v: Vector[_coconut_typevar_A_21]) -> T.List[Vector[_coconut_typevar_A_21]]:  #861 (line in Coconut source)
    """
    takesV :: Storable t => [Int] -> Vector t -> [Vector t]
    -- pieces of some lengths, one after another
    """  #865 (line in Coconut source)
    return [  #866 (line in Coconut source)
        subVector(start, n, v) for start, n in zip(scan((_coconut.operator.add), ns, 0), ns)]  #867 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takesV)  #861 (line in Coconut source)


def vjoin(vs: _coconut.typing.Iterable[Vector[T.Any]]) -> Vector[T.Any]:  #871 (line in Coconut source)
    """
    vjoin :: Storable t => [Vector t] -> Vector t
    """  #874 (line in Coconut source)
    return Vector(alike(flatten(vs)))  #875 (line in Coconut source)


# Parts of matrices:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vjoin)  #871 (line in Coconut source)


class _coconut_union_Extractor(_coconut.union_base):  #881 (line in Coconut source)
    """
    data Extractor
    -- which rows or columns to take: All(), Range(from, step, to), whose ends are both in it,
    --  Pos(indices), PosCyc(indices, which go around), or some at the start or the end
    """  #886 (line in Coconut source)
    __slots__ = ()  #881 (line in Coconut source)
    if TYPE_CHECKING:  #881 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[All], _coconut.typing.Type[Range], _coconut.typing.Type[Pos], _coconut.typing.Type[PosCyc], _coconut.typing.Type[Take], _coconut.typing.Type[TakeLast], _coconut.typing.Type[Drop], _coconut.typing.Type[DropLast]], ...]]'  #881 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Extractor]]'  #881 (line in Coconut source)
    else:  #881 (line in Coconut source)
        _coconut_union_variants = ('All', 'Range', 'Pos', 'PosCyc', 'Take', 'TakeLast', 'Drop', 'DropLast')  #881 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Extractor = _coconut.class_named(_coconut_py_str('Extractor'))(_coconut_union_Extractor)  #881 (line in Coconut source)
class All(_coconut_union_Extractor, _coconut.collections.namedtuple("All", ()), _coconut.union_variant):  #887 (line in Coconut source)
    __slots__ = ()  #887 (line in Coconut source)
    _coconut_is_data = True  #887 (line in Coconut source)
    __match_args__ = ()  #887 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #887 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #887 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #887 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #887 (line in Coconut source)
    def __eq__(self, other):  #887 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #887 (line in Coconut source)
    def __hash__(self):  #887 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #887 (line in Coconut source)
    if not TYPE_CHECKING:  #887 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #887 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #887 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #887 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #887 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #887 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #887 (line in Coconut source)

class Range(_coconut_union_Extractor, _coconut.NamedTuple("Range", [("start", 'int'), ("step", 'int'), ("stop", 'int')]), _coconut.union_variant):  #888 (line in Coconut source)
    __slots__ = ()  #888 (line in Coconut source)
    _coconut_is_data = True  #888 (line in Coconut source)
    __match_args__ = ('start', 'step', 'stop')  #888 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #888 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #888 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #888 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #888 (line in Coconut source)
    def __eq__(self, other):  #888 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #888 (line in Coconut source)
    def __hash__(self):  #888 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #888 (line in Coconut source)
    if not TYPE_CHECKING:  #888 (line in Coconut source)
        start: int  #888 (line in Coconut source)
        step: int  #888 (line in Coconut source)
        stop: int  #888 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #888 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #888 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #888 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #888 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #888 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, step, stop,) = _coconut.data_field_getters(3)  #888 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #888 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'step', 'stop'))  #888 (line in Coconut source)
class Pos(_coconut_union_Extractor, _coconut.NamedTuple("Pos", [("indices", '_coconut.typing.Sequence[int]')]), _coconut.union_variant):  #889 (line in Coconut source)
    __slots__ = ()  #889 (line in Coconut source)
    _coconut_is_data = True  #889 (line in Coconut source)
    __match_args__ = ('indices',)  #889 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #889 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #889 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #889 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #889 (line in Coconut source)
    def __eq__(self, other):  #889 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #889 (line in Coconut source)
    def __hash__(self):  #889 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #889 (line in Coconut source)
    if not TYPE_CHECKING:  #889 (line in Coconut source)
        indices: _coconut.typing.Sequence[int]  #889 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #889 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #889 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #889 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #889 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #889 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indices,) = _coconut.data_field_getters(1)  #889 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #889 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indices',))  #889 (line in Coconut source)
class PosCyc(_coconut_union_Extractor, _coconut.NamedTuple("PosCyc", [("indices", '_coconut.typing.Sequence[int]')]), _coconut.union_variant):  #890 (line in Coconut source)
    __slots__ = ()  #890 (line in Coconut source)
    _coconut_is_data = True  #890 (line in Coconut source)
    __match_args__ = ('indices',)  #890 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #890 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #890 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #890 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #890 (line in Coconut source)
    def __eq__(self, other):  #890 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #890 (line in Coconut source)
    def __hash__(self):  #890 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #890 (line in Coconut source)
    if not TYPE_CHECKING:  #890 (line in Coconut source)
        indices: _coconut.typing.Sequence[int]  #890 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #890 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #890 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #890 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #890 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #890 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indices,) = _coconut.data_field_getters(1)  #890 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #890 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indices',))  #890 (line in Coconut source)
class Take(_coconut_union_Extractor, _coconut.NamedTuple("Take", [("n", 'int')]), _coconut.union_variant):  #891 (line in Coconut source)
    __slots__ = ()  #891 (line in Coconut source)
    _coconut_is_data = True  #891 (line in Coconut source)
    __match_args__ = ('n',)  #891 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #891 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #891 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #891 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #891 (line in Coconut source)
    def __eq__(self, other):  #891 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #891 (line in Coconut source)
    def __hash__(self):  #891 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #891 (line in Coconut source)
    if not TYPE_CHECKING:  #891 (line in Coconut source)
        n: int  #891 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #891 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #891 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #891 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #891 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #891 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #891 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #891 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #891 (line in Coconut source)
class TakeLast(_coconut_union_Extractor, _coconut.NamedTuple("TakeLast", [("n", 'int')]), _coconut.union_variant):  #892 (line in Coconut source)
    __slots__ = ()  #892 (line in Coconut source)
    _coconut_is_data = True  #892 (line in Coconut source)
    __match_args__ = ('n',)  #892 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #892 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #892 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #892 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #892 (line in Coconut source)
    def __eq__(self, other):  #892 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #892 (line in Coconut source)
    def __hash__(self):  #892 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #892 (line in Coconut source)
    if not TYPE_CHECKING:  #892 (line in Coconut source)
        n: int  #892 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #892 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #892 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #892 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #892 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #892 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #892 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #892 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #892 (line in Coconut source)
class Drop(_coconut_union_Extractor, _coconut.NamedTuple("Drop", [("n", 'int')]), _coconut.union_variant):  #893 (line in Coconut source)
    __slots__ = ()  #893 (line in Coconut source)
    _coconut_is_data = True  #893 (line in Coconut source)
    __match_args__ = ('n',)  #893 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #893 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #893 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #893 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #893 (line in Coconut source)
    def __eq__(self, other):  #893 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #893 (line in Coconut source)
    def __hash__(self):  #893 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #893 (line in Coconut source)
    if not TYPE_CHECKING:  #893 (line in Coconut source)
        n: int  #893 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #893 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #893 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #893 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #893 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #893 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #893 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #893 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #893 (line in Coconut source)
class DropLast(_coconut_union_Extractor, _coconut.NamedTuple("DropLast", [("n", 'int')]), _coconut.union_variant):  #894 (line in Coconut source)
    __slots__ = ()  #894 (line in Coconut source)
    _coconut_is_data = True  #894 (line in Coconut source)
    __match_args__ = ('n',)  #894 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #894 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #894 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #894 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #894 (line in Coconut source)
    def __eq__(self, other):  #894 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #894 (line in Coconut source)
    def __hash__(self):  #894 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #894 (line in Coconut source)
    if not TYPE_CHECKING:  #894 (line in Coconut source)
        n: int  #894 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #894 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #894 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #894 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #894 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #894 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #894 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #894 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #894 (line in Coconut source)


if TYPE_CHECKING:  #881 (line in Coconut source)
    Extractor: _coconut.typing.TypeAlias = All | Range | Pos | PosCyc | Take | TakeLast | Drop | DropLast  #881 (line in Coconut source)
else:  #881 (line in Coconut source)
    _coconut_union_Extractor.__union_variants__ = (All, Range, Pos, PosCyc, Take, TakeLast, Drop, DropLast)  #881 (line in Coconut source)
    _coconut_union_Extractor.__union__ = _coconut_union_Extractor  #881 (line in Coconut source)
    Extractor = _coconut_union_Extractor  #881 (line in Coconut source)

def _extractor(x: T.Any, n: int) -> Extractor:  #897 (line in Coconut source)
    """What to take from n rows or columns, which a slice or a list of indices can say too."""  #898 (line in Coconut source)
    return (  #899 (line in Coconut source)
        x  #900 (line in Coconut source)
        if (_coconut.isinstance)(x, Extractor)  #901 (line in Coconut source)
        else Pos(range(n)[x])  #902 (line in Coconut source)
        if (_coconut.isinstance)(x, slice)  #903 (line in Coconut source)
        else Pos([x,] if (_coconut.isinstance)(x, int) else [*x,]))  #904 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extractor)  #897 (line in Coconut source)


if TYPE_CHECKING:  #908 (line in Coconut source)
    @_coconut_tco  #908 (line in Coconut source)
    def _indices(x: Extractor, n: int) -> _coconut.typing.Optional[_coconut.typing.Sequence[int]]:  #908 (line in Coconut source)
        """Which of n rows or columns to take, if they're all there."""  #908 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #908 (line in Coconut source)
            if _coconut.isinstance(x, All) or _coconut.isinstance(x, Range) or _coconut.isinstance(x, Pos) or _coconut.isinstance(x, PosCyc) or _coconut.isinstance(x, Take) or _coconut.isinstance(x, TakeLast) or _coconut.isinstance(x, Drop) or _coconut.isinstance(x, DropLast):  #908 (line in Coconut source)
                pass  #908 (line in Coconut source)
            else:  #908 (line in Coconut source)
                _coconut.match_must_be_total(x)  #908 (line in Coconut source)
        if _coconut.isinstance(x, All):  #911 (line in Coconut source)
            return range(n)  #911 (line in Coconut source)
        if _coconut.isinstance(x, Range):  #912 (line in Coconut source)
            a = x.start  #912 (line in Coconut source)
            s = x.step  #912 (line in Coconut source)
            b = x.stop  #912 (line in Coconut source)
            return _indices(  #912 (line in Coconut source)
                Pos(  #913 (line in Coconut source)
                    range(a, b + (1 if s > 0 else -1), s)  #914 (line in Coconut source)
                    if s  #915 (line in Coconut source)
                    else error("Range with a step of 0")),  #916 (line in Coconut source)
                n)  #918 (line in Coconut source)
        if _coconut.isinstance(x, Pos):  #920 (line in Coconut source)
            _coconut_case_found_0 = x.indices  #920 (line in Coconut source)
            return _coconut_case_found_0 if not _coconut_case_found_0 or (min(_coconut_case_found_0) >= 0 and max(_coconut_case_found_0) < n) else None  #921 (line in Coconut source)
        if _coconut.isinstance(x, PosCyc):  #922 (line in Coconut source)
            _coconut_case_found_1 = x.indices  #922 (line in Coconut source)
            return [i % n for i in _coconut_case_found_1] if n else []  #922 (line in Coconut source)
        if _coconut.isinstance(x, Take):  #923 (line in Coconut source)
            _coconut_case_k_0 = x.n  #923 (line in Coconut source)
            return range(max(0, min(_coconut_case_k_0, n)))  #923 (line in Coconut source)
        if _coconut.isinstance(x, TakeLast):  #924 (line in Coconut source)
            _coconut_case_k_1 = x.n  #924 (line in Coconut source)
            return range(max(0, n - _coconut_case_k_1), n)  #924 (line in Coconut source)
        if _coconut.isinstance(x, Drop):  #925 (line in Coconut source)
            _coconut_case_k_2 = x.n  #925 (line in Coconut source)
            return range(max(0, min(_coconut_case_k_2, n)), n)  #925 (line in Coconut source)
        if _coconut.isinstance(x, DropLast):  #926 (line in Coconut source)
            _coconut_case_k_3 = x.n  #926 (line in Coconut source)
            return range(max(0, n - _coconut_case_k_3))  #926 (line in Coconut source)


        raise _coconut.NotImplementedError  #908 (line in Coconut source)
else:  #908 (line in Coconut source)
    @_coconut_tco  #908 (line in Coconut source)
    @_coconut_match_params('1 x, n', {"x": 'Extractor', "n": 'int', "return": '_coconut.typing.Optional[_coconut.typing.Sequence[int]]'})  #908 (line in Coconut source)
    def _indices(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #908 (line in Coconut source)
        """Which of n rows or columns to take, if they're all there."""  #908 (line in Coconut source)
        while True:  #908 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #908 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #908 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #908 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #908 (line in Coconut source)
            if not _coconut_match_check_6:  #911 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #911 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #911 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #911 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #911 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, All):  #911 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is All and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, All, 'All', 0)  #911 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_25  #911 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #911 (line in Coconut source)
                            if not _coconut_match_kwargs:  #911 (line in Coconut source)
                                _coconut_match_check_6 = True  #911 (line in Coconut source)
                if _coconut_match_check_6:  #911 (line in Coconut source)
                    n = _coconut_match_set_name_n  #911 (line in Coconut source)

                    return range(n)  #911 (line in Coconut source)

            if not _coconut_match_check_6:  #912 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #912 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #912 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #912 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #912 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, Range):  #912 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Range and _coconut.len(_coconut_match_temp_27) == 3 else _coconut_match_data_fields(_coconut_match_temp_27, Range, 'Range', 3)  #912 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_28  #912 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #912 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_29[0]  #912 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_29[1]  #912 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_29[2]  #912 (line in Coconut source)
                            if not _coconut_match_kwargs:  #912 (line in Coconut source)
                                _coconut_match_check_6 = True  #912 (line in Coconut source)
                if _coconut_match_check_6:  #912 (line in Coconut source)
                    a = _coconut_match_set_name_a  #912 (line in Coconut source)
                    s = _coconut_match_set_name_s  #912 (line in Coconut source)
                    b = _coconut_match_set_name_b  #912 (line in Coconut source)
                    n = _coconut_match_set_name_n  #912 (line in Coconut source)

                    try:  #912 (line in Coconut source)
                        _coconut_tre_check_0 = _indices is _coconut_recursive_func_2  #912 (line in Coconut source)
                    except _coconut.NameError:  #912 (line in Coconut source)
                        _coconut_tre_check_0 = False  #912 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #912 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #912 (line in Coconut source)
                            Pos(  #913 (line in Coconut source)
                                range(a, b + (1 if s > 0 else -1), s)  #914 (line in Coconut source)
                                if s  #915 (line in Coconut source)
                                else error("Range with a step of 0")), n,), {}  #916 (line in Coconut source)
                        continue  #912 (line in Coconut source)
                    else:  #912 (line in Coconut source)
                        return _coconut_tail_call_of(_indices)(  #912 (line in Coconut source)
                            Pos(  #913 (line in Coconut source)
                                range(a, b + (1 if s > 0 else -1), s)  #914 (line in Coconut source)
                                if s  #915 (line in Coconut source)
                                else error("Range with a step of 0")),  #916 (line in Coconut source)
                            n)  #918 (line in Coconut source)


            if not _coconut_match_check_6:  #920 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #920 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #920 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #920 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #920 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Pos):  #920 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Pos and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, Pos, 'Pos', 1)  #920 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_31  #920 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #920 (line in Coconut source)
                            _coconut_match_set_name_found = _coconut_match_temp_32[0]  #920 (line in Coconut source)
                            if not _coconut_match_kwargs:  #920 (line in Coconut source)
                                _coconut_match_check_6 = True  #920 (line in Coconut source)
                if _coconut_match_check_6:  #920 (line in Coconut source)
                    found = _coconut_match_set_name_found  #920 (line in Coconut source)
                    n = _coconut_match_set_name_n  #920 (line in Coconut source)

                    return found if not found or (min(found) >= 0 and max(found) < n) else None  #921 (line in Coconut source)

            if not _coconut_match_check_6:  #922 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #922 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #922 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #922 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #922 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, PosCyc):  #922 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is PosCyc and _coconut.len(_coconut_match_temp_33) == 1 else _coconut_match_data_fields(_coconut_match_temp_33, PosCyc, 'PosCyc', 1)  #922 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_34  #922 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #922 (line in Coconut source)
                            _coconut_match_set_name_found = _coconut_match_temp_35[0]  #922 (line in Coconut source)
                            if not _coconut_match_kwargs:  #922 (line in Coconut source)
                                _coconut_match_check_6 = True  #922 (line in Coconut source)
                if _coconut_match_check_6:  #922 (line in Coconut source)
                    found = _coconut_match_set_name_found  #922 (line in Coconut source)
                    n = _coconut_match_set_name_n  #922 (line in Coconut source)

                    return [i % n for i in found] if n else []  #922 (line in Coconut source)

            if not _coconut_match_check_6:  #923 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #923 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #923 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #923 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #923 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, Take):  #923 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is Take and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, Take, 'Take', 1)  #923 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_37  #923 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #923 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_38[0]  #923 (line in Coconut source)
                            if not _coconut_match_kwargs:  #923 (line in Coconut source)
                                _coconut_match_check_6 = True  #923 (line in Coconut source)
                if _coconut_match_check_6:  #923 (line in Coconut source)
                    k = _coconut_match_set_name_k  #923 (line in Coconut source)
                    n = _coconut_match_set_name_n  #923 (line in Coconut source)

                    return range(max(0, min(k, n)))  #923 (line in Coconut source)

            if not _coconut_match_check_6:  #924 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #924 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #924 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #924 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #924 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, TakeLast):  #924 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is TakeLast and _coconut.len(_coconut_match_temp_39) == 1 else _coconut_match_data_fields(_coconut_match_temp_39, TakeLast, 'TakeLast', 1)  #924 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_40  #924 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #924 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_41[0]  #924 (line in Coconut source)
                            if not _coconut_match_kwargs:  #924 (line in Coconut source)
                                _coconut_match_check_6 = True  #924 (line in Coconut source)
                if _coconut_match_check_6:  #924 (line in Coconut source)
                    k = _coconut_match_set_name_k  #924 (line in Coconut source)
                    n = _coconut_match_set_name_n  #924 (line in Coconut source)

                    return range(max(0, n - k), n)  #924 (line in Coconut source)

            if not _coconut_match_check_6:  #925 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #925 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #925 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #925 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #925 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, Drop):  #925 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is Drop and _coconut.len(_coconut_match_temp_42) == 1 else _coconut_match_data_fields(_coconut_match_temp_42, Drop, 'Drop', 1)  #925 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_43  #925 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #925 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_44[0]  #925 (line in Coconut source)
                            if not _coconut_match_kwargs:  #925 (line in Coconut source)
                                _coconut_match_check_6 = True  #925 (line in Coconut source)
                if _coconut_match_check_6:  #925 (line in Coconut source)
                    k = _coconut_match_set_name_k  #925 (line in Coconut source)
                    n = _coconut_match_set_name_n  #925 (line in Coconut source)

                    return range(max(0, min(k, n)), n)  #925 (line in Coconut source)

            if not _coconut_match_check_6:  #926 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #926 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #926 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0]  #926 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #926 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, DropLast):  #926 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is DropLast and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, DropLast, 'DropLast', 1)  #926 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_46  #926 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #926 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_47[0]  #926 (line in Coconut source)
                            if not _coconut_match_kwargs:  #926 (line in Coconut source)
                                _coconut_match_check_6 = True  #926 (line in Coconut source)
                if _coconut_match_check_6:  #926 (line in Coconut source)
                    k = _coconut_match_set_name_k  #926 (line in Coconut source)
                    n = _coconut_match_set_name_n  #926 (line in Coconut source)

                    return range(max(0, n - k))  #926 (line in Coconut source)



            if _coconut_match_check_6 is False:  #908 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _indices', _coconut_match_args, _coconut_match_kwargs)  #908 (line in Coconut source)
            return None  #908 (line in Coconut source)

    _coconut_recursive_func_2 = _indices  #908 (line in Coconut source)



_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #929 (line in Coconut source)

def _picked(found: _coconut.typing.Sequence[int], xs: _coconut.typing.Sequence[_coconut_typevar_A_22]) -> T.Tuple[_coconut_typevar_A_22, ...]:  #929 (line in Coconut source)
    """The elements at some places."""  #930 (line in Coconut source)
    return (  #931 (line in Coconut source)
        tuple(xs[found.start:found.stop])  #932 (line in Coconut source)
        if (_coconut.isinstance)(found, range) and found.step == 1  #933 (line in Coconut source)
        else tuple((xs[i] for i in found)))  #934 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_picked)  #929 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #938 (line in Coconut source)

def extract(m: Matrix[_coconut_typevar_A_23], er: Extractor, ec: Extractor) -> Matrix[_coconut_typevar_A_23]:  #938 (line in Coconut source)
    """
    (??) :: Element t => Matrix t -> (Extractor, Extractor) -> Matrix t
    -- some of the rows, and of them some of the columns; m[er, ec] does the same
    """  #942 (line in Coconut source)
    found = (_indices(er, rows(m)), _indices(ec, cols(m)))  #943 (line in Coconut source)
    _coconut_case_match_to_6 = found  #944 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #945 (line in Coconut source)
    if TYPE_CHECKING:  #945 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_6,)))  #945 (line in Coconut source)
        _coconut_match_set_name_is_ = _coconut.unmatched  #945 (line in Coconut source)
        _coconut_match_set_name_js = _coconut.unmatched  #945 (line in Coconut source)
        is_ = _coconut.unmatched  #945 (line in Coconut source)
        js = _coconut.unmatched  #945 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_6, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_6) == 2):  #945 (line in Coconut source)
        _coconut_match_set_name_is_ = _coconut_case_match_to_6[0]  #945 (line in Coconut source)
        _coconut_match_set_name_js = _coconut_case_match_to_6[1]  #945 (line in Coconut source)
        _coconut_case_match_check_6 = True  #945 (line in Coconut source)
    if _coconut_case_match_check_6:  #945 (line in Coconut source)
        is_ = _coconut_match_set_name_is_  #945 (line in Coconut source)
        js = _coconut_match_set_name_js  #945 (line in Coconut source)
    if _coconut_case_match_check_6 and not (is_ is not None and js is not None):  #945 (line in Coconut source)
        _coconut_case_match_check_6 = False  #945 (line in Coconut source)

    if _coconut_case_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_6, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_6, _coconut.str_like_types)):  #945 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (is_, js)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #945 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #945 (line in Coconut source)
        if TYPE_CHECKING:  #945 (line in Coconut source)
            assert is_ is not None and js is not None  #945 (line in Coconut source)
        return Matrix(  #946 (line in Coconut source)
            tuple((_picked(js, xs) for xs in _picked(is_, m.elements))), len(js))  #947 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #949 (line in Coconut source)
        raise IndexError(  #950 (line in Coconut source)
            f"can't extract ({er}, {ec}) from matrix {rows(m)}x{cols(m)}")  #951 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extract)  #938 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #955 (line in Coconut source)

@_coconut_tco  #959 (line in Coconut source)
def extractRows(found: _coconut.typing.Sequence[int], m: Matrix[_coconut_typevar_A_24]) -> Matrix[_coconut_typevar_A_24]:  #955 (line in Coconut source)
    """
    extractRows :: Element t => [Int] -> Matrix t -> Matrix t
    -- m[found], which is Haskell's m ? found
    """  #959 (line in Coconut source)
    return _coconut_tail_call_of(extract)(m, Pos(found), All())  #960 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractRows)  #955 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #963 (line in Coconut source)

@_coconut_tco  #967 (line in Coconut source)
def extractColumns(found: _coconut.typing.Sequence[int], m: Matrix[_coconut_typevar_A_25]) -> Matrix[_coconut_typevar_A_25]:  #963 (line in Coconut source)
    """
    extractColumns :: Element t => [Int] -> Matrix t -> Matrix t
    -- m[All(), found], which is Haskell's m ¿ found
    """  #967 (line in Coconut source)
    return _coconut_tail_call_of(extract)(m, All(), Pos(found))  #968 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractColumns)  #963 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #971 (line in Coconut source)

@_coconut_tco  #974 (line in Coconut source)
def subMatrix(start: (_coconut.typing.Tuple[int, int]), sizes: (_coconut.typing.Tuple[int, int]), m: Matrix[_coconut_typevar_A_26]) -> Matrix[_coconut_typevar_A_26]:  #971 (line in Coconut source)
    """
    subMatrix :: Element a => (Int, Int) -> (Int, Int) -> Matrix a -> Matrix a
    """  #974 (line in Coconut source)
    _coconut_where_r0_1, _coconut_where_c0_1 = start  #980 (line in Coconut source)
    _coconut_where_r_0, _coconut_where_c_0 = sizes  #981 (line in Coconut source)


    if 0 <= _coconut_where_r0_1 <= _coconut_where_r0_1 + _coconut_where_r_0 <= rows(m) and 0 <= _coconut_where_c0_1 <= _coconut_where_c0_1 + _coconut_where_c_0 <= cols(m):  #977 (line in Coconut source)
        return Matrix(tuple((xs[_coconut_where_c0_1:_coconut_where_c0_1 + _coconut_where_c_0] for xs in m.elements[_coconut_where_r0_1:_coconut_where_r0_1 + _coconut_where_r_0])), _coconut_where_c_0)  #976 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"wrong subMatrix ({start},{sizes}) of ({rows(m)}x{cols(m)})")  #978 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(subMatrix)  #971 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #984 (line in Coconut source)

@_coconut_tco  #987 (line in Coconut source)
def takeRows(n: int, m: Matrix[_coconut_typevar_A_27]) -> Matrix[_coconut_typevar_A_27]:  #984 (line in Coconut source)
    """
    takeRows :: Element t => Int -> Matrix t -> Matrix t
    """  #987 (line in Coconut source)
    return _coconut_tail_call_of(subMatrix)((0, 0), (n, cols(m)), m)  #988 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeRows)  #984 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #991 (line in Coconut source)

@_coconut_tco  #994 (line in Coconut source)
def dropRows(n: int, m: Matrix[_coconut_typevar_A_28]) -> Matrix[_coconut_typevar_A_28]:  #991 (line in Coconut source)
    """
    dropRows :: Element t => Int -> Matrix t -> Matrix t
    """  #994 (line in Coconut source)
    return _coconut_tail_call_of(subMatrix)((n, 0), (rows(m) - n, cols(m)), m)  #995 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropRows)  #991 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #998 (line in Coconut source)

@_coconut_tco  #1001 (line in Coconut source)
def takeColumns(n: int, m: Matrix[_coconut_typevar_A_29]) -> Matrix[_coconut_typevar_A_29]:  #998 (line in Coconut source)
    """
    takeColumns :: Element t => Int -> Matrix t -> Matrix t
    """  #1001 (line in Coconut source)
    return _coconut_tail_call_of(subMatrix)((0, 0), (rows(m), n), m)  #1002 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeColumns)  #998 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1005 (line in Coconut source)

@_coconut_tco  #1008 (line in Coconut source)
def dropColumns(n: int, m: Matrix[_coconut_typevar_A_30]) -> Matrix[_coconut_typevar_A_30]:  #1005 (line in Coconut source)
    """
    dropColumns :: Element t => Int -> Matrix t -> Matrix t
    """  #1008 (line in Coconut source)
    return _coconut_tail_call_of(subMatrix)((0, n), (rows(m), cols(m) - n), m)  #1009 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropColumns)  #1005 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1012 (line in Coconut source)

def flipud(m: Matrix[_coconut_typevar_A_31]) -> Matrix[_coconut_typevar_A_31]:  #1012 (line in Coconut source)
    """
    flipud :: Element t => Matrix t -> Matrix t
    """  #1015 (line in Coconut source)
    return Matrix(m.elements[::-1], m.width)  #1016 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flipud)  #1012 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1019 (line in Coconut source)

def fliprl(m: Matrix[_coconut_typevar_A_32]) -> Matrix[_coconut_typevar_A_32]:  #1019 (line in Coconut source)
    """
    fliprl :: Element t => Matrix t -> Matrix t
    """  #1022 (line in Coconut source)
    return Matrix(tuple((xs[::-1] for xs in m.elements)), m.width)  #1023 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fliprl)  #1019 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1026 (line in Coconut source)

@_coconut_tco  #1030 (line in Coconut source)
def remap(is_: Matrix[int], js: Matrix[int], m: Matrix[_coconut_typevar_A_33]) -> Matrix[_coconut_typevar_A_33]:  #1026 (line in Coconut source)
    """
    remap :: Element t => Matrix I -> Matrix I -> Matrix t -> Matrix t
    -- the element of m at the row that is_ has in each place, and the column that js does
    """  #1030 (line in Coconut source)
    rs, cs = _conformed([is_, js])  #1031 (line in Coconut source)
    inside = (min)((minElement(rs), minElement(cs))) >= 0  #1032 (line in Coconut source)
    if not inside or maxElement(rs) >= rows(m) or maxElement(cs) >= cols(m):  #1033 (line in Coconut source)
        raise IndexError("out of range index in remap")  #1034 (line in Coconut source)
    return _coconut_tail_call_of(fromLists)([  #1035 (line in Coconut source)
        [m.elements[i][j] for i, j in zip(*line)]  #1036 (line in Coconut source)
        for line in zip(rs.elements, cs.elements)])  #1037 (line in Coconut source)


# Blocks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(remap)  #1026 (line in Coconut source)


@_coconut_tco  #1044 (line in Coconut source)
def _common(xs: _coconut.typing.Sequence[int], what: str) -> int:  #1044 (line in Coconut source)
    """The size that several blocks have in common, where 1 can be any."""  #1045 (line in Coconut source)
    _coconut_where_others_0 = {*xs} - {1}  #1051 (line in Coconut source)


    if len(_coconut_where_others_0) > 1:  #1048 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"{what}: nonconformable sizes {[*xs,]}")  #1047 (line in Coconut source)
    return [  #1048 (line in Coconut source)
        *_coconut_where_others_0, 1][0]  #1049 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_common)  #1044 (line in Coconut source)


def _sized(r: int, c: int, m: Matrix[T.Any]) -> Matrix[T.Any]:  #1054 (line in Coconut source)
    """A matrix with one row or column, made as big as it has to be."""  #1055 (line in Coconut source)
    _coconut_where_found_3 = m.elements if rows(m) == r else tuple(m.elements) * r  #1060 (line in Coconut source)


    return Matrix(  #1056 (line in Coconut source)
        tuple((xs if len(xs) == c else tuple(xs) * c for xs in _coconut_where_found_3)) if c else ((),) * r,  #1057 (line in Coconut source)
        c)  #1058 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sized)  #1054 (line in Coconut source)


@_coconut_tco  #1063 (line in Coconut source)
def _conformed(ms: _coconut.typing.Sequence[Matrix[T.Any]]) -> T.List[Matrix[T.Any]]:  #1063 (line in Coconut source)
    """Matrices of the same size, from some that have one row or column less than the others."""  #1064 (line in Coconut source)
    _coconut_where_r_1 = max(map(rows, ms)) if all((rows(m) for m in ms)) else 0  #1072 (line in Coconut source)
    _coconut_where_c_1 = max(map(cols, ms)) if all((cols(m) for m in ms)) else 0  #1073 (line in Coconut source)


    if all((rows(m) in (1, _coconut_where_r_1) and cols(m) in (1, _coconut_where_c_1) for m in ms)):  #1067 (line in Coconut source)
        return [_sized(_coconut_where_r_1, _coconut_where_c_1, m) for m in ms]  #1066 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #1068 (line in Coconut source)
            "nonconformable matrices: " + ", ".join([shSize(m) for m in ms]))  #1069 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conformed)  #1063 (line in Coconut source)


def fromBlocks(blocks: _coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]]) -> Matrix[T.Any]:  #1076 (line in Coconut source)
    """
    fromBlocks :: Element t => [[Matrix t]] -> Matrix t
    -- where a number, or a matrix with one row or column, is as big as the blocks beside it
    """  #1080 (line in Coconut source)
    found = [[as_matrix(m) for m in line] for line in blocks]  #1081 (line in Coconut source)
    if len({*map(len, found)}) > 1:  #1082 (line in Coconut source)
        raise ValueError("fromBlocks requires rectangular [[Matrix]]")  #1083 (line in Coconut source)
    heights = [_common([*map(rows, line),], "fromBlocks") for line in found]  #1084 (line in Coconut source)
    widths = [_common([*map(cols, column),], "fromBlocks") for column in zip(*found)]  #1085 (line in Coconut source)
    lines = [  #1086 (line in Coconut source)
        tuple(flatten(pieces))  #1087 (line in Coconut source)
        for r, line in zip(heights, found)  #1088 (line in Coconut source)
        for pieces in zip(*(_sized(r, c, m).elements for c, m in zip(widths, line)))]  #1089 (line in Coconut source)
    return Matrix(  #1091 (line in Coconut source)
        _chunks(sum(widths), alike(flatten(lines)), len(lines)), sum(widths))  #1092 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromBlocks)  #1076 (line in Coconut source)


@_coconut_tco  #1096 (line in Coconut source)
def _coconut_op_U7c_U7c_U7c(a: T.Any, b: T.Any) -> T.Any:  #1096 (line in Coconut source)
    """
    (|||) :: Element t => Matrix t -> Matrix t -> Matrix t
    -- beside each other
    """  #1100 (line in Coconut source)
    return _coconut_tail_call_of(fromBlocks)([[a, b],])  #1101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U7c)  #1096 (line in Coconut source)


@_coconut_tco  #1104 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(a: T.Any, b: T.Any) -> T.Any:  #1104 (line in Coconut source)
    """
    (===) :: Element t => Matrix t -> Matrix t -> Matrix t
    -- above each other
    """  #1108 (line in Coconut source)
    return _coconut_tail_call_of(fromBlocks)([[a,], [b,]])  #1109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #1104 (line in Coconut source)


@_coconut_tco  #1112 (line in Coconut source)
def diagBlock(ms: _coconut.typing.Sequence[Matrix[T.Any]]) -> Matrix[T.Any]:  #1112 (line in Coconut source)
    """
    diagBlock :: (Element t, Num t) => [Matrix t] -> Matrix t
    """  #1115 (line in Coconut source)
    return _coconut_tail_call_of(fromBlocks)([  #1116 (line in Coconut source)
        [m if i == j else 0 for j in range(len(ms))] for i, m in enumerate(ms)])  #1117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diagBlock)  #1112 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1121 (line in Coconut source)

def repmat(m: Matrix[_coconut_typevar_A_34], r: int, c: int) -> Matrix[_coconut_typevar_A_34]:  #1121 (line in Coconut source)
    """
    repmat :: Element t => Matrix t -> Int -> Int -> Matrix t
    """  #1124 (line in Coconut source)
    return Matrix(tuple((tuple(xs) * c for xs in m.elements)) * r, m.width * c)  #1125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repmat)  #1121 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1128 (line in Coconut source)

@_coconut_tco  #1131 (line in Coconut source)
def toBlocks(rs: _coconut.typing.Sequence[int], cs: _coconut.typing.Sequence[int], m: Matrix[_coconut_typevar_A_35]) -> T.List[T.List[Matrix[_coconut_typevar_A_35]]]:  #1128 (line in Coconut source)
    """
    toBlocks :: Element t => [Int] -> [Int] -> Matrix t -> [[Matrix t]]
    """  #1131 (line in Coconut source)
    if min([0, *rs, *cs]) >= 0 and sum(rs) <= rows(m) and sum(cs) <= cols(m):  #1140 (line in Coconut source)
        return [[subMatrix((r0, c0), (r, c), m)  #1135 (line in Coconut source)
                    for c0, c in zip(scan((_coconut.operator.add), cs, 0), cs)]  #1136 (line in Coconut source)
                for r0, r in zip(scan((_coconut.operator.add), rs, 0), rs)]  #1138 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"toBlocks: bad partition: {rs} {cs} {shSize(m)}")  #1141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBlocks)  #1128 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #1145 (line in Coconut source)

@_coconut_tco  #1149 (line in Coconut source)
def toBlocksEvery(r: int, c: int, m: Matrix[_coconut_typevar_A_36]) -> T.List[T.List[Matrix[_coconut_typevar_A_36]]]:  #1145 (line in Coconut source)
    """
    toBlocksEvery :: Element t => Int -> Int -> Matrix t -> [[Matrix t]]
    -- blocks of a size, where the last ones may be smaller
    """  #1149 (line in Coconut source)
    def _coconut_where_pieces_0(n: int, k: int) -> T.List[int]:  #1155 (line in Coconut source)
        return [k,] * (n // k) + ([n % k,] if n % k else [])  #1156 (line in Coconut source)


    # Products:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_pieces_0, None, lambda: {"int": lambda: int, "T": lambda: T})  #1155 (line in Coconut source)


    if min(r, c) > 0:  #1152 (line in Coconut source)
        return _coconut_tail_call_of(toBlocks)(_coconut_where_pieces_0(rows(m), r), _coconut_where_pieces_0(cols(m), c), m)  #1151 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"toBlocksEvery expects block sizes > 0, given {r} and {c}")  #1153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBlocksEvery)  #1145 (line in Coconut source)


@_coconut_tco  #1162 (line in Coconut source)
def mXm(a: Matrix[T.Any], b: Matrix[T.Any]) -> Matrix[T.Any]:  #1162 (line in Coconut source)
    """
    mXm :: Product t => Matrix t -> Matrix t -> Matrix t
    -- the product of matrices, which is a <> b or a @ b
    """  #1166 (line in Coconut source)
    if cols(a) != rows(b):  #1167 (line in Coconut source)
        raise ValueError(  #1168 (line in Coconut source)
            f"inconsistent dimensions in matrix product {shSize(a)} x {shSize(b)}")  #1169 (line in Coconut source)
    columns = [*zip(*b.elements),]  #1171 (line in Coconut source)
    if b.elements:  #1174 (line in Coconut source)
        return Matrix(tuple((_product(xs, columns) for xs in a.elements)), cols(b))  #1173 (line in Coconut source)
    return _coconut_tail_call_of(konst)(0.0, (rows(a), cols(b)))  #1175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mXm)  #1162 (line in Coconut source)


@_coconut_tco  #1179 (line in Coconut source)
def mXv(m: Matrix[T.Any], v: Vector[T.Any]) -> Vector[T.Any]:  #1179 (line in Coconut source)
    """
    mXv :: Product t => Matrix t -> Vector t -> Vector t
    -- a matrix by a vector, which is m @ v
    """  #1183 (line in Coconut source)
    return _coconut_tail_call_of(flatten_)(mXm(m, asColumn(v)))  #1184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mXv)  #1179 (line in Coconut source)


@_coconut_tco  #1187 (line in Coconut source)
def app(m: Matrix[T.Any], v: Vector[T.Any]) -> Vector[T.Any]:  #1187 (line in Coconut source)
    """
    app :: Numeric t => Matrix t -> Vector t -> Vector t
    app = (#>)
    """  #1191 (line in Coconut source)
    return _coconut_tail_call_of(mXv)(m, v)  #1192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(app)  #1187 (line in Coconut source)


@_coconut_tco  #1195 (line in Coconut source)
def vXm(v: Vector[T.Any], m: Matrix[T.Any]) -> Vector[T.Any]:  #1195 (line in Coconut source)
    """
    vXm :: Product t => Vector t -> Matrix t -> Vector t
    -- a vector by a matrix, which is v @ m, and Haskell's v <# m
    """  #1199 (line in Coconut source)
    return _coconut_tail_call_of(flatten_)(mXm(asRow(v), m))  #1200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vXm)  #1195 (line in Coconut source)


@_coconut_tco  #1203 (line in Coconut source)
def udot(u: Vector[T.Any], v: Vector[T.Any]) -> T.Any:  #1203 (line in Coconut source)
    """
    udot :: Product e => Vector e -> Vector e -> e
    -- the dot product, without taking the conjugates of complex numbers
    """  #1207 (line in Coconut source)
    if len(u) == len(v):  #1210 (line in Coconut source)
        return sum(map((_coconut.operator.mul), u, v), zero_like(u))  #1209 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"different dimensions {len(u)} and {len(v)} in dot product")  #1211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(udot)  #1203 (line in Coconut source)


@_coconut_tco  #1215 (line in Coconut source)
def dot(u: Vector[T.Any], v: Vector[T.Any]) -> T.Any:  #1215 (line in Coconut source)
    """
    dot :: Numeric t => Vector t -> Vector t -> t
    -- where a complex u's conjugate is taken
    """  #1219 (line in Coconut source)
    return _coconut_tail_call_of(udot)(conj(u), v)  #1220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dot)  #1215 (line in Coconut source)


@_coconut_tco  #1223 (line in Coconut source)
def _coconut_op_U3c_U2e_U3e(u: Vector[T.Any], v: Vector[T.Any]) -> T.Any:  #1223 (line in Coconut source)
    """
    (<.>) :: Numeric t => Vector t -> Vector t -> t
    (<.>) = dot
    """  #1227 (line in Coconut source)
    return _coconut_tail_call_of(dot)(u, v)  #1228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U3e)  #1223 (line in Coconut source)


def outer(u: Vector[T.Any], v: Vector[T.Any]) -> Matrix[T.Any]:  #1231 (line in Coconut source)
    """
    outer :: Product t => Vector t -> Vector t -> Matrix t
    """  #1234 (line in Coconut source)
    return Matrix(tuple((tuple((x * y for y in v)) for x in u)), len(v))  #1235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outer)  #1231 (line in Coconut source)


def kronecker(a: Matrix[T.Any], b: Matrix[T.Any]) -> Matrix[T.Any]:  #1238 (line in Coconut source)
    """
    kronecker :: Product t => Matrix t -> Matrix t -> Matrix t
    """  #1241 (line in Coconut source)
    return Matrix(  #1242 (line in Coconut source)
        tuple(  #1243 (line in Coconut source)
            (tuple((x * y for x in xs for y in ys))  #1244 (line in Coconut source)
            for xs in a.elements  #1245 (line in Coconut source)
            for ys in b.elements)),  #1246 (line in Coconut source)
        cols(a) * cols(b))  #1248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kronecker)  #1238 (line in Coconut source)


if TYPE_CHECKING:  #1252 (line in Coconut source)
    @_coconut_tco  #1252 (line in Coconut source)
    def cross(u: Vector[T.Any], v: Vector[T.Any]) -> Vector[T.Any]:  #1252 (line in Coconut source)
        """
    cross :: Product t => Vector t -> Vector t -> Vector t
    """  #1252 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((u,)))  #1257 (line in Coconut source)
        _coconut_case_item_12 = u  #1257 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((v,)))  #1257 (line in Coconut source)
        _coconut_case_item_13 = v  #1257 (line in Coconut source)
        if _coconut.bool():  #1257 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #1257 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 3  #1257 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #1257 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 3  #1257 (line in Coconut source)
            x1 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #1257 (line in Coconut source)
            x2 = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #1257 (line in Coconut source)
            x3 = _coconut_case_item_12[2]  # pyright: ignore[reportGeneralTypeIssues]  #1257 (line in Coconut source)
            y1 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #1257 (line in Coconut source)
            y2 = _coconut_case_item_13[1]  # pyright: ignore[reportGeneralTypeIssues]  #1257 (line in Coconut source)
            y3 = _coconut_case_item_13[2]  # pyright: ignore[reportGeneralTypeIssues]  #1257 (line in Coconut source)
            return Vector(  #1257 (line in Coconut source)
                (x2 * y3 - x3 * y2, x3 * y1 - x1 * y3, x1 * y2 - x2 * y1))  #1258 (line in Coconut source)
        return error(  #1260 (line in Coconut source)
            "the cross product requires 3-element vectors (sizes given: "  #1261 (line in Coconut source)
            + f"{len(u)} and {len(v)})")  #1262 (line in Coconut source)


else:  #1252 (line in Coconut source)
    @_coconut_tco  #1252 (line in Coconut source)
    @_coconut_match_params('0 u, v', {"u": 'Vector[T.Any]', "v": 'Vector[T.Any]', "return": 'Vector[T.Any]'})  #1252 (line in Coconut source)
    def cross(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1252 (line in Coconut source)
        """
    cross :: Product t => Vector t -> Vector t -> Vector t
    """  #1252 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #1252 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1252 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1252 (line in Coconut source)
        if not _coconut_match_check_7:  #1257 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1257 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #1257 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #1257 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_48, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_48) == 3) and ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_49, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_49) == 3):  #1257 (line in Coconut source)
                    _coconut_match_set_name_x1 = _coconut_match_temp_48[0]  #1257 (line in Coconut source)
                    _coconut_match_set_name_x2 = _coconut_match_temp_48[1]  #1257 (line in Coconut source)
                    _coconut_match_set_name_x3 = _coconut_match_temp_48[2]  #1257 (line in Coconut source)
                    _coconut_match_set_name_y1 = _coconut_match_temp_49[0]  #1257 (line in Coconut source)
                    _coconut_match_set_name_y2 = _coconut_match_temp_49[1]  #1257 (line in Coconut source)
                    _coconut_match_set_name_y3 = _coconut_match_temp_49[2]  #1257 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1257 (line in Coconut source)
                        _coconut_match_check_7 = True  #1257 (line in Coconut source)
            if _coconut_match_check_7:  #1257 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #1257 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #1257 (line in Coconut source)
                x3 = _coconut_match_set_name_x3  #1257 (line in Coconut source)
                y1 = _coconut_match_set_name_y1  #1257 (line in Coconut source)
                y2 = _coconut_match_set_name_y2  #1257 (line in Coconut source)
                y3 = _coconut_match_set_name_y3  #1257 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #1257 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x1, x2, x3), (y1, y2, y3))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1257 (line in Coconut source)

                return Vector(  #1257 (line in Coconut source)
                    (x2 * y3 - x3 * y2, x3 * y1 - x1 * y3, x1 * y2 - x2 * y1))  #1258 (line in Coconut source)

        if not _coconut_match_check_7:  #1260 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #1260 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("u")  #1260 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #1260 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_50  #1260 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_51  #1260 (line in Coconut source)
                if not _coconut_match_kwargs:  #1260 (line in Coconut source)
                    _coconut_match_check_7 = True  #1260 (line in Coconut source)
            if _coconut_match_check_7:  #1260 (line in Coconut source)
                u = _coconut_match_set_name_u  #1260 (line in Coconut source)
                v = _coconut_match_set_name_v  #1260 (line in Coconut source)

                return _coconut_tail_call_of(error)(  #1260 (line in Coconut source)
                    "the cross product requires 3-element vectors (sizes given: "  #1261 (line in Coconut source)
                    + f"{len(u)} and {len(v)})")  #1262 (line in Coconut source)



        if _coconut_match_check_7 is False:  #1252 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cross', _coconut_match_args, _coconut_match_kwargs)  #1252 (line in Coconut source)




@_coconut_tco  #1266 (line in Coconut source)
def optimiseMult(ms: _coconut.typing.Sequence[Matrix[T.Any]]) -> Matrix[T.Any]:  #1266 (line in Coconut source)
    """
    optimiseMult :: Monoid (Matrix t) => [Matrix t] -> Matrix t
    -- their product, in the order that multiplies the fewest numbers
    """  #1270 (line in Coconut source)

    @memoize()  #1272 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "_coconut": lambda: not TYPE_CHECKING and _coconut})  #1273 (line in Coconut source)
    def best(i: int, j: int) -> (_coconut.typing.Tuple[int, int]):  #1273 (line in Coconut source)
        """The least cost of ms[i:j], and where to part it."""  #1274 (line in Coconut source)
        return (  #1275 (line in Coconut source)
            min((  #1276 (line in Coconut source)
                    (best(i, k)[0]  #1278 (line in Coconut source)
                    + best(k, j)[0]  #1279 (line in Coconut source)
                    + rows(ms[i]) * rows(ms[k]) * cols(ms[j - 1]),  #1280 (line in Coconut source)
                    k)  #1281 (line in Coconut source)
                for k in range(i + 1, j)))  #1283 (line in Coconut source)
            if j - i > 1  #1285 (line in Coconut source)
            else (0, i))  #1286 (line in Coconut source)


    @_coconut_tco  #1289 (line in Coconut source)
    def product(i: int, j: int) -> Matrix[T.Any]:  #1289 (line in Coconut source)
        """The product of ms[i:j]."""  #1290 (line in Coconut source)
        _coconut_where_k_0 = best(i, j)[1]  #1292 (line in Coconut source)

        if j - i > 1:  #1291 (line in Coconut source)
            return _coconut_tail_call_of(mXm)(product(i, _coconut_where_k_0), product(_coconut_where_k_0, j))  #1291 (line in Coconut source)
        return ms[i]  #1291 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(product, None, lambda: {"int": lambda: int, "Matrix": lambda: Matrix, "T": lambda: T})  #1289 (line in Coconut source)


    if ms:  #1294 (line in Coconut source)
        return _coconut_tail_call_of(product)(0, len(ms))  #1294 (line in Coconut source)
    return _coconut_tail_call_of(error)("optimiseMult: no matrices")  #1294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optimiseMult)  #1266 (line in Coconut source)


__all__ = [  #1297 (line in Coconut source)
    "accum",  #1298 (line in Coconut source)
    "add",  #1299 (line in Coconut source)
    "alike",  #1300 (line in Coconut source)
    "All",  #1301 (line in Coconut source)
    "app",  #1302 (line in Coconut source)
    "arctan2",  #1303 (line in Coconut source)
    "as_matrix",  #1304 (line in Coconut source)
    "asColumn",  #1305 (line in Coconut source)
    "asRow",  #1306 (line in Coconut source)
    "assoc",  #1307 (line in Coconut source)
    "atIndex",  #1308 (line in Coconut source)
    "build",  #1309 (line in Coconut source)
    "C",  #1310 (line in Coconut source)
    "cmap",  #1311 (line in Coconut source)
    "cmod",  #1312 (line in Coconut source)
    "col",  #1313 (line in Coconut source)
    "cols",  #1314 (line in Coconut source)
    "complex_",  #1315 (line in Coconut source)
    "cond",  #1316 (line in Coconut source)
    "conj",  #1317 (line in Coconut source)
    "cross",  #1318 (line in Coconut source)
    "diag",  #1319 (line in Coconut source)
    "diagBlock",  #1320 (line in Coconut source)
    "diagl",  #1321 (line in Coconut source)
    "diagRect",  #1322 (line in Coconut source)
    "dot",  #1323 (line in Coconut source)
    "Drop",  #1324 (line in Coconut source)
    "dropColumns",  #1325 (line in Coconut source)
    "DropLast",  #1326 (line in Coconut source)
    "dropRows",  #1327 (line in Coconut source)
    "extract",  #1328 (line in Coconut source)
    "extractColumns",  #1329 (line in Coconut source)
    "Extractor",  #1330 (line in Coconut source)
    "extractRows",  #1331 (line in Coconut source)
    "find",  #1332 (line in Coconut source)
    "flatten_",  #1333 (line in Coconut source)
    "fliprl",  #1334 (line in Coconut source)
    "flipud",  #1335 (line in Coconut source)
    "fromArray2D",  #1336 (line in Coconut source)
    "fromBlocks",  #1337 (line in Coconut source)
    "fromColumns",  #1338 (line in Coconut source)
    "fromComplex",  #1339 (line in Coconut source)
    "fromInt",  #1340 (line in Coconut source)
    "fromList",  #1341 (line in Coconut source)
    "fromLists",  #1342 (line in Coconut source)
    "fromRows",  #1343 (line in Coconut source)
    "fromZ",  #1344 (line in Coconut source)
    "I",  #1345 (line in Coconut source)
    "ident_",  #1346 (line in Coconut source)
    "idxs",  #1347 (line in Coconut source)
    "konst",  #1348 (line in Coconut source)
    "kronecker",  #1349 (line in Coconut source)
    "linspace",  #1350 (line in Coconut source)
    "Matrix",  #1351 (line in Coconut source)
    "matrix",  #1352 (line in Coconut source)
    "maxElement",  #1353 (line in Coconut source)
    "maxIndex",  #1354 (line in Coconut source)
    "minElement",  #1355 (line in Coconut source)
    "minIndex",  #1356 (line in Coconut source)
    "mXm",  #1357 (line in Coconut source)
    "mXv",  #1358 (line in Coconut source)
    "one_like",  #1359 (line in Coconut source)
    "optimiseMult",  #1360 (line in Coconut source)
    "outer",  #1361 (line in Coconut source)
    "Pos",  #1362 (line in Coconut source)
    "PosCyc",  #1363 (line in Coconut source)
    "prodElements",  #1364 (line in Coconut source)
    "R",  #1365 (line in Coconut source)
    "Range",  #1366 (line in Coconut source)
    "range_",  #1367 (line in Coconut source)
    "readElement",  #1368 (line in Coconut source)
    "remap",  #1369 (line in Coconut source)
    "repmat",  #1370 (line in Coconut source)
    "reshape",  #1371 (line in Coconut source)
    "reshape_like",  #1372 (line in Coconut source)
    "roundVector",  #1373 (line in Coconut source)
    "row",  #1374 (line in Coconut source)
    "rows",  #1375 (line in Coconut source)
    "scalar",  #1376 (line in Coconut source)
    "scale",  #1377 (line in Coconut source)
    "shSize",  #1378 (line in Coconut source)
    "size",  #1379 (line in Coconut source)
    "sortIndex",  #1380 (line in Coconut source)
    "sortVector",  #1381 (line in Coconut source)
    "step",  #1382 (line in Coconut source)
    "subMatrix",  #1383 (line in Coconut source)
    "subVector",  #1384 (line in Coconut source)
    "sumElements",  #1385 (line in Coconut source)
    "table",  #1386 (line in Coconut source)
    "Take",  #1387 (line in Coconut source)
    "takeColumns",  #1388 (line in Coconut source)
    "takeDiag",  #1389 (line in Coconut source)
    "TakeLast",  #1390 (line in Coconut source)
    "takeRows",  #1391 (line in Coconut source)
    "takesV",  #1392 (line in Coconut source)
    "toBlocks",  #1393 (line in Coconut source)
    "toBlocksEvery",  #1394 (line in Coconut source)
    "toColumns",  #1395 (line in Coconut source)
    "toComplex",  #1396 (line in Coconut source)
    "toInt",  #1397 (line in Coconut source)
    "toLists",  #1398 (line in Coconut source)
    "toRows",  #1399 (line in Coconut source)
    "toZ",  #1400 (line in Coconut source)
    "tr",  #1401 (line in Coconut source)
    "tr_",  #1402 (line in Coconut source)
    "udot",  #1403 (line in Coconut source)
    "vector",  #1404 (line in Coconut source)
    "Vector",  #1405 (line in Coconut source)
    "vjoin",  #1406 (line in Coconut source)
    "vXm",  #1407 (line in Coconut source)
    "Z",  #1408 (line in Coconut source)
    "zero_like", "_coconut_op_U3e_U3c", "_coconut_op_U3c_U2e_U3e", "_coconut_op_U7c_U7c_U7c", "_coconut_op_U3d_U3d_U3d"]  #1409 (line in Coconut source)
