#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xce56a38e

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/tests/test_backprop.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Numeric.Backprop."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import random  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

import prelude.Numeric.Backprop.Prelude as B  #8 (line in Coconut source)
from prelude import acos  #9 (line in Coconut source)
from prelude import acosh  #9 (line in Coconut source)
from prelude import asin  #9 (line in Coconut source)
from prelude import asinh  #9 (line in Coconut source)
from prelude import atan  #9 (line in Coconut source)
from prelude import atanh  #9 (line in Coconut source)
from prelude import cos  #9 (line in Coconut source)
from prelude import cosh  #9 (line in Coconut source)
from prelude import exp  #9 (line in Coconut source)
from prelude import Just  #9 (line in Coconut source)
from prelude import log  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import sin  #9 (line in Coconut source)
from prelude import sinh  #9 (line in Coconut source)
from prelude import sqrt  #9 (line in Coconut source)
from prelude import tan  #9 (line in Coconut source)
from prelude import tanh  #9 (line in Coconut source)
from prelude.Control.Lens import both  #28 (line in Coconut source)
from prelude.Control.Lens import field  #28 (line in Coconut source)
from prelude.Control.Lens import traversed  #28 (line in Coconut source)
from prelude.Control.Lens import _1  #28 (line in Coconut source)
from prelude.Control.Lens import _2  #28 (line in Coconut source)
from prelude.Data.Monoid import Sum  #29 (line in Coconut source)
from prelude.Data.Tree import Node  #30 (line in Coconut source)
from prelude.Linear import V2  #31 (line in Coconut source)
from prelude.Linear import V3  #31 (line in Coconut source)
from prelude.Numeric.AD import diff  #32 (line in Coconut source)
from prelude.Numeric.AD import grad  #32 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Numeric.Backprop")  # NOQA (all of it is tested)  #33 (line in Coconut source)
from prelude.Numeric.Backprop import *  # NOQA (all of it is tested)  #33 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #33 (line in Coconut source)
from prelude.Numeric.Backprop import _coconut_op_U5e_U5e_U2e  #34 (line in Coconut source)
from prelude.Numeric.Backprop import _coconut_op_U2e_U7e_U7e  #34 (line in Coconut source)
from prelude.Numeric.Backprop import _coconut_op_U25_U7e_U7e  #34 (line in Coconut source)
from prelude.Numeric.Backprop import _coconut_op_U5e_U5e_U3f  #34 (line in Coconut source)
from prelude.Numeric.Backprop import _coconut_op_U5e_U5e_U2e_U2e  #34 (line in Coconut source)
from prelude.Numeric.Backprop import _coconut_op_U5e_U5e_U3f_U21  #34 (line in Coconut source)
from prelude.Numeric.Backprop.Op import acoshOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import acosOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import addOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import asinhOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import asinOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import atanhOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import atanOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import composeOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import coshOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import cosOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import divOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import expOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import logBaseOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import logOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import mulOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import negateOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import _coconut_op_U7e_U2e  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import powOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import recipOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import sinhOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import sinOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import sqrtOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import subOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import tanhOp  #37 (line in Coconut source)
from prelude.Numeric.Backprop.Op import tanOp  #37 (line in Coconut source)
from prelude.tests.helpers import raised  #64 (line in Coconut source)


_FUNCTIONS: T.List[(_coconut.typing.Callable[[T.Any], T.Any])] = [  #67 (line in Coconut source)
    exp, log, sqrt, sin, cos, tan, asin, acos, atan, sinh, cosh, tanh, asinh, atanh,  #68 (line in Coconut source)
    lambda x: x**3 - 2 / x + abs(x), lambda x: 2**x * x, lambda x: x**x, lambda x: -x / (1 + x)]  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


@pytest.mark.parametrize("x", [0.3, 0.8])  #73 (line in Coconut source)
def test_like_ad(x):  #74 (line in Coconut source)
    assert [gradBP(f, x) for f in _FUNCTIONS] == [  #75 (line in Coconut source)
        pytest.approx(diff(f, x)) for f in _FUNCTIONS]  #76 (line in Coconut source)
    assert gradBP(acosh, 1 + x) == pytest.approx(diff(acosh, 1 + x))  #78 (line in Coconut source)
    assert [evalBP(f, x) for f in _FUNCTIONS] == [  #79 (line in Coconut source)
        pytest.approx(f(x)) for f in _FUNCTIONS]  #80 (line in Coconut source)



def test_two():  #84 (line in Coconut source)
    assert backprop2(lambda x, y: x * y + x, 3.0, 5.0) == (18.0, (6.0, 3.0))  #85 (line in Coconut source)
    assert gradBP2(lambda x, y: x / y, 1.0, 2.0) == (0.5, -0.25)  #86 (line in Coconut source)
    assert evalBP2(lambda x, y: x / y, 1.0, 2.0) == 0.5  #87 (line in Coconut source)
    z, gradient = backpropWith2(lambda x, y: x * y, 3.0, 5.0)  #88 (line in Coconut source)
    assert (z, gradient(2.0)) == (15.0, (10.0, 6.0))  #89 (line in Coconut source)
    # one that isn't used
    assert gradBP2(lambda x, y: x, 1.0, 2.0) == (1.0, 0.0)  #91 (line in Coconut source)



def test_many():  #94 (line in Coconut source)
    assert backpropN(lambda vs: vs[0] * vs[1] * vs[2], [2.0, 3.0, 4.0]) == (  #95 (line in Coconut source)
        24.0,  #96 (line in Coconut source)
        [12.0, 8.0, 6.0])  #97 (line in Coconut source)
    assert gradBPN(lambda vs: vs[0] * vs[0], [2.0, 3.0]) == [4.0, 0.0]  #99 (line in Coconut source)
    assert evalBPN(lambda vs: vs[0] + vs[1], [2.0, 3.0]) == 5.0  #100 (line in Coconut source)



def test_constants():  #103 (line in Coconut source)
    assert backprop(lambda x: 5.0, 1.0) == (5.0, 0.0)  #104 (line in Coconut source)
    assert backprop(lambda x: constVar(5.0) * 2, 1.0) == (10.0, 0.0)  #105 (line in Coconut source)
    assert gradBP(lambda x: auto(5.0) * x, 1.0) == 5.0  #106 (line in Coconut source)
    assert backpropWith(lambda x: 5.0, [1.0, 2.0])[1](1.0) == [0.0, 0.0]  #107 (line in Coconut source)


# Records:



class Line(_coconut.NamedTuple("Line", [("slope", 'T.Any'), ("start", 'T.Any')])):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('slope', 'start')  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        slope: T.Any  #113 (line in Coconut source)
        start: T.Any  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slope, start,) = _coconut.data_field_getters(2)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slope', 'start'))  #113 (line in Coconut source)


class Net(_coconut.NamedTuple("Net", [("weights", 'T.List[T.List[float]]'), ("biases", 'T.List[float]')])):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('weights', 'biases')  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        weights: T.List[T.List[float]]  #116 (line in Coconut source)
        biases: T.List[float]  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (weights, biases,) = _coconut.data_field_getters(2)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('weights', 'biases'))  #116 (line in Coconut source)


class Deep(_coconut.NamedTuple("Deep", [("first", 'Net'), ("line", 'Line'), ("name", 'str')])):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('first', 'line', 'name')  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        first: Net  #119 (line in Coconut source)
        line: Line  #119 (line in Coconut source)
        name: str  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, line, name,) = _coconut.data_field_getters(3)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'line', 'name'))  #119 (line in Coconut source)


def test_records():  #122 (line in Coconut source)
    points = [(1, 3), (2, 5)]  #123 (line in Coconut source)
    loss = lambda line: sum(((line.slope * x + line.start - y)**2 for x, y in points))  #124 (line in Coconut source)
    assert gradBP(loss, Line(0.0, 0.0)) == Line(-26.0, -16.0)  #125 (line in Coconut source)
    assert backprop(lambda line: line.slope * 2, Line(3.0, 0.0)) == (6.0, Line(2.0, 0.0))  #126 (line in Coconut source)



def test_nested_records():  #129 (line in Coconut source)
    deep = Deep(Net([[1.0, 2.0], [3.0, 4.0]], [5.0,]), Line(6.0, 7.0), "deep")  #130 (line in Coconut source)
    assert gradBP(lambda v: v.first.weights[1][0]**2 * v.line.start, deep) == Deep(  #131 (line in Coconut source)
        Net([[0.0, 0.0], [42.0, 0.0]], [0.0,]), Line(0.0, 9.0), "")  #132 (line in Coconut source)
    exc = raised(lambda: gradBP(((lambda _coconut_obj: _coconut_obj.missing) if TYPE_CHECKING else _coconut.operator.attrgetter("missing")), deep))  #134 (line in Coconut source)
    assert (isinstance)(exc, AttributeError)  #135 (line in Coconut source)
    assert "missing" in str(exc)  #136 (line in Coconut source)



def test_elements():  #139 (line in Coconut source)
    assert gradBP(lambda v: v[0] * v[-1] * v[-1], (2.0, 3.0)) == (9.0, 12.0)  #140 (line in Coconut source)
    assert gradBP(lambda v: v["a"] * 3 * v["b"], {"a": 1.0, "b": 2.0, "c": 0.0}) == {  #141 (line in Coconut source)
        "a": 6.0, "b": 3.0, "c": 0.0}  #142 (line in Coconut source)
    assert gradBP(lambda v: B.sum(v[1:3]) * v[0], [2.0, 3.0, 4.0, 5.0]) == [  #144 (line in Coconut source)
        7.0,  #145 (line in Coconut source)
        2.0,  #146 (line in Coconut source)
        2.0,  #147 (line in Coconut source)
        0.0]  #148 (line in Coconut source)
    assert len(auto([1, 2, 3])) == 3  #150 (line in Coconut source)



def _pair(v: T.Any) -> T.Any:  #153 (line in Coconut source)
    _coconut_where_a_0, _coconut_where_b_0 = v  #155 (line in Coconut source)


    return _coconut_where_a_0 * _coconut_where_a_0 + _coconut_where_b_0  #154 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pair)  #153 (line in Coconut source)


def test_taken_apart():  #158 (line in Coconut source)
    assert gradBP(_pair, (3.0, 4.0)) == (6.0, 1.0)  #159 (line in Coconut source)
    assert gradBP(lambda v: sum((x * x for x in v)), [1.0, 2.0]) == [2.0, 4.0]  #160 (line in Coconut source)
    assert gradBP(lambda v: _pair(T2(v, v * 2)), 3.0) == 8.0  #161 (line in Coconut source)
    assert backprop(lambda v: T3(v, v * v, 1.0), 3.0) == ((3.0, 9.0, 1.0), 7.0)  #162 (line in Coconut source)



def test_results_made_of_variables():  #165 (line in Coconut source)
    assert backprop(lambda v: [v * 2, v * 3], 1.0) == ([2.0, 3.0], 5.0)  #166 (line in Coconut source)
    assert backprop(lambda v: {"a": (v, 1.0)}, 1.0) == ({"a": (1.0, 1.0)}, 1.0)  #167 (line in Coconut source)
    assert backprop(lambda v: Line(v, v * v), 3.0) == (Line(3.0, 9.0), 7.0)  #168 (line in Coconut source)



@_coconut_tco  #171 (line in Coconut source)
def _swapped(line: T.Any) -> T.Any:  #171 (line in Coconut source)
    _coconut_where_parts_0 = splitBV(line)  #173 (line in Coconut source)


    return _coconut_tail_call_of(joinBV)(Line(_coconut_where_parts_0.start * 2, _coconut_where_parts_0.slope))  #172 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swapped)  #171 (line in Coconut source)


def test_split():  #176 (line in Coconut source)
    assert backpropWith(_swapped, Line(1.0, 2.0))[0] == Line(4.0, 1.0)  #177 (line in Coconut source)
    assert backpropWith(_swapped, Line(1.0, 2.0))[1](Line(1.0, 10.0)) == Line(10.0, 2.0)  #178 (line in Coconut source)


# Lenses:



def test_lenses():  #184 (line in Coconut source)
    assert gradBP(lambda v: (_coconut_op_U5e_U5e_U2e)(v, field("slope")), Line(1.0, 2.0)) == Line(1.0, 0.0)  #185 (line in Coconut source)
    assert gradBP(lambda v: ((_coconut_op_U5e_U5e_U2e)(v, _1)) * ((_coconut_op_U5e_U5e_U2e)(v, _2)), (3.0, 4.0)) == (4.0, 3.0)  #186 (line in Coconut source)
    # the part that's replaced doesn't matter any more
    assert gradBP(lambda v: _pair((((_coconut_op_U2e_U7e_U7e)(_1, ((_coconut_op_U5e_U5e_U2e)(v, _2)))))(v)), (3.0, 4.0)) == (0.0, 9.0)  #188 (line in Coconut source)
    assert gradBP(lambda v: _pair((((_coconut_op_U25_U7e_U7e)(_1, (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())))))(v)), (3.0, 4.0)) == (600.0, 1.0)  #189 (line in Coconut source)
    assert gradBP(lambda v: product_((_coconut_op_U5e_U5e_U2e_U2e)(v, both)), (3.0, 4.0)) == (4.0, 3.0)  #190 (line in Coconut source)
    assert gradBP(lambda v: ((_coconut_op_U5e_U5e_U3f_U21)(v, both)) * 2, (3.0, 4.0)) == (2.0, 0.0)  #191 (line in Coconut source)
    assert ((_coconut_op_U5e_U5e_U3f)(auto([]), traversed)) == nothing  #192 (line in Coconut source)
    assert "Empty traversal" in str(raised(lambda: (_coconut_op_U5e_U5e_U3f_U21)(auto([]), traversed)))  #193 (line in Coconut source)



@_coconut_tco  #196 (line in Coconut source)
def product_(vs: T.List[T.Any]) -> T.Any:  #196 (line in Coconut source)
    return _coconut_tail_call_of(reduce)((_coconut.operator.mul), vs)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product_)  #196 (line in Coconut source)


def test_sequence():  #199 (line in Coconut source)
    tree = Node(2.0, [Node(3.0, []), Node(4.0, [])])  #200 (line in Coconut source)
    assert gradBP(B.product, tree) == Node(12.0, [Node(8.0, []), Node(6.0, [])])  #201 (line in Coconut source)
    assert gradBP(B.sum, Just(3.0)) == Just(1.0)  #202 (line in Coconut source)
    assert backprop(lambda v: collectVar([x * 2 for x in sequenceVar(v)]), [1.0, 2.0]) == (  #203 (line in Coconut source)
        [2.0, 4.0], [2.0, 2.0])  #204 (line in Coconut source)


# Vectors:



def test_vectors():  #211 (line in Coconut source)
    v = V3(1.0, 2.0, 3.0)  #212 (line in Coconut source)
    w = V3(4.0, 5.0, 6.0)  #213 (line in Coconut source)
    assert gradBP2(lambda x, y: B.sum(x * y), v, w) == (w, v)  #214 (line in Coconut source)
    assert gradBP(lambda x: B.sum(x * w + w * x), v) == w * 2  #215 (line in Coconut source)
    assert gradBP(lambda x: B.sum(exp(x) / 2), v) == exp(v) / 2  #216 (line in Coconut source)
    assert gradBP(lambda x: x.y**2, v) == V3(0.0, 4.0, 0.0)  #217 (line in Coconut source)
    assert gradBP(lambda x: B.sum(x**2), v) == v * 2  #218 (line in Coconut source)
    # a number that's used for each of the elements
    assert gradBP2(lambda k, x: B.sum(k * x), 2.0, v) == (6.0, V3(2.0, 2.0, 2.0))  #220 (line in Coconut source)
    assert gradBP(lambda k: B.sum(v * k), 2.0) == 6.0  #221 (line in Coconut source)



def test_lists_arent_numbers():  #224 (line in Coconut source)
    exc = raised(lambda: gradBP(lambda v: v + v, [1.0,]))  #225 (line in Coconut source)
    assert (isinstance)(exc, TypeError)  #226 (line in Coconut source)


# Calls inside of others:



def test_higher_derivatives():  #232 (line in Coconut source)
    assert gradBP(lambda x: gradBP(lambda y: y**3, x), 2.0) == pytest.approx(12.0)  #233 (line in Coconut source)
    assert (  #234 (line in Coconut source)
        gradBP(  #235 (line in Coconut source)
            lambda x: gradBP(  #236 (line in Coconut source)
                lambda y: gradBP(lambda z: z**4, y), x),  #237 (line in Coconut source)
            2.0)  #239 (line in Coconut source)
        == pytest.approx(48.0))  #241 (line in Coconut source)
    # y is a constant in the inner call
    assert gradBP(lambda x: gradBP(lambda y: x * y, 5.0) * x, 3.0) == 6.0  #244 (line in Coconut source)
    assert gradBP(lambda x: diff(lambda y: y**3 * x, x), 2.0) == pytest.approx(36.0)  #245 (line in Coconut source)
    assert diff(lambda x: gradBP(lambda y: y**3 * x, x), 2.0) == pytest.approx(36.0)  #246 (line in Coconut source)
    # the gradient's gradient, of a pair
    assert gradBP(_inner, (2.0, 3.0)) == pytest.approx((72.0, 16.0))  #248 (line in Coconut source)



def _inner(v: T.Any) -> T.Any:  #251 (line in Coconut source)
    # 2 a b * a ** 2, whose gradient is (6 a ** 2 b, 2 a ** 3)
    _coconut_where_g_0 = gradBP(lambda w: w[0]**2 * w[1], v)  #254 (line in Coconut source)


    # Ops:


    return _coconut_where_g_0[0] * _coconut_where_g_0[1]  #253 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inner)  #251 (line in Coconut source)


_dot = op2(lambda xs, ys: (  #260 (line in Coconut source)
    sum(map((_coconut.operator.mul), xs, ys)), lambda d: ([d * y for y in ys], [d * x for x in xs])))  #261 (line in Coconut source)


def test_ops():  #265 (line in Coconut source)
    assert runOp(_dot, [[1, 2], [3, 4]]) == (11, [[3, 4], [1, 2]])  #266 (line in Coconut source)
    assert gradOp(_dot, [[1, 2], [3, 4]]) == [[3, 4], [1, 2]]  #267 (line in Coconut source)
    assert gradOpWith(_dot, [[1, 2], [3, 4]], 10) == [[30, 40], [10, 20]]  #268 (line in Coconut source)
    assert evalOp(_dot, [[1, 2], [3, 4]]) == 11  #269 (line in Coconut source)
    assert gradBP(lambda xs: liftOp2(_dot, xs, xs), [1.0, 2.0]) == [2.0, 4.0]  #270 (line in Coconut source)
    assert gradBP(lambda xs: liftOp2(_dot, xs, [3.0, 4.0])**2, [1.0, 2.0]) == [66.0, 88.0]  #271 (line in Coconut source)



def test_op_makers():  #274 (line in Coconut source)
    assert runOp(op0(5), []) == (5, [])  #275 (line in Coconut source)
    assert runOp(opConst(5), [1.0, 2]) == (5, [0.0, 0])  #276 (line in Coconut source)
    assert runOp(idOp, [5,]) == (5, [1,])  #277 (line in Coconut source)
    assert runOp(op3(lambda x, y, z: (x * y * z, lambda d: (d * y * z, d * x * z, d * x * y))), [2, 3, 4]) == (  #278 (line in Coconut source)
        24, [12, 8, 6])  #279 (line in Coconut source)
    assert gradOpWith(opTup, [1, 2], (3, 4)) == [3, 4]  #281 (line in Coconut source)
    assert gradOpWith(opLens(_2), [(1, 2),], 5) == [(0, 5),]  #282 (line in Coconut source)
    assert gradOpWith(opCoerce(Sum[int], int), [3,], Sum(5)) == [5,]  #283 (line in Coconut source)
    assert evalOp(noGrad1((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), [1,]) == 2  #284 (line in Coconut source)
    assert "no gradient" in str(raised(lambda: gradOp(noGrad1((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), [1,])))  #285 (line in Coconut source)
    assert "no gradient" in str(raised(lambda: gradOp(noGrad((_coconut.operator.add)), [1, 2])))  #286 (line in Coconut source)



_OPS: T.List[(_coconut.typing.Tuple[Op[T.Any], (_coconut.typing.Callable[[T.Any], T.Any])])] = [  #289 (line in Coconut source)
    (negateOp, (_coconut_minus)),  #290 (line in Coconut source)
    (recipOp, (_coconut_left_section(_coconut.operator.truediv, 1))),  #291 (line in Coconut source)
    (expOp, exp),  #292 (line in Coconut source)
    (logOp, log),  #293 (line in Coconut source)
    (sqrtOp, sqrt),  #294 (line in Coconut source)
    (sinOp, sin),  #295 (line in Coconut source)
    (cosOp, cos),  #296 (line in Coconut source)
    (tanOp, tan),  #297 (line in Coconut source)
    (asinOp, asin),  #298 (line in Coconut source)
    (acosOp, acos),  #299 (line in Coconut source)
    (atanOp, atan),  #300 (line in Coconut source)
    (sinhOp, sinh),  #301 (line in Coconut source)
    (coshOp, cosh), (tanhOp, tanh), (asinhOp, asinh), (atanhOp, atanh)]  #302 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #289 (line in Coconut source)


_OPS_OF_TWO: T.List[(_coconut.typing.Tuple[Op[T.Any], (_coconut.typing.Callable[[T.Any, T.Any], T.Any])])] = [  #306 (line in Coconut source)
    (addOp, (_coconut.operator.add)), (subOp, (_coconut_minus)), (mulOp, (_coconut.operator.mul)), (divOp, (_coconut.operator.truediv)), (powOp, (_coconut.operator.pow)),  #307 (line in Coconut source)
    (logBaseOp, lambda b, x: log(x) / log(b))]  #308 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #306 (line in Coconut source)


def test_arithmetic_ops():  #312 (line in Coconut source)
    assert [runOp(o, [0.4,]) for o, _ in _OPS] == [  #313 (line in Coconut source)
        (pytest.approx(f(0.4)), [pytest.approx(diff(f, 0.4)),]) for _, f in _OPS]  #314 (line in Coconut source)
    assert [runOp(o, [0.4, 1.7]) for o, _ in _OPS_OF_TWO] == [  #316 (line in Coconut source)
        (pytest.approx(f(0.4, 1.7)), pytest.approx(grad(lambda xs: f(*xs), [0.4, 1.7])))  #317 (line in Coconut source)
        for _, f in _OPS_OF_TWO]  #318 (line in Coconut source)
    assert gradOp(acoshOp, [1.5,]) == [pytest.approx(diff(acosh, 1.5)),]  #320 (line in Coconut source)



def test_composed_ops():  #323 (line in Coconut source)
    assert runOp((_coconut_op_U7e_U2e)(sinOp, mulOp), [0.5, 2.0]) == (  #324 (line in Coconut source)
        pytest.approx(sin(1.0)), pytest.approx([2 * cos(1.0), 0.5 * cos(1.0)]))  #325 (line in Coconut source)
    assert runOp(composeOp([mulOp, addOp], mulOp), [2.0, 3.0]) == (30.0, [21.0, 16.0])  #327 (line in Coconut source)
    assert runOp(bpOp(lambda vs: vs[0] * vs[1]), [2.0, 3.0]) == (6.0, [3.0, 2.0])  #328 (line in Coconut source)



def test_isos():  #331 (line in Coconut source)
    assert gradBP(lambda v: isoVar(lambda xs: V2(*xs), tuple, v).y, (1.0, 2.0)) == (0.0, 1.0)  #332 (line in Coconut source)
    pair = lambda x, y: isoVar2(V2, tuple, x, y)  #333 (line in Coconut source)
    assert gradBP2(lambda x, y: pair(x, y).x * 5, 1.0, 2.0) == (5.0, 0.0)  #334 (line in Coconut source)
    assert gradBPN(lambda vs: isoVar3(V3, tuple, *vs).z, [1.0, 2.0, 3.0]) == [0.0, 0.0, 1.0]  #335 (line in Coconut source)
    assert gradBPN(lambda vs: isoVarN(list, ident, vs)[1], [1.0, 2.0, 3.0]) == [0.0, 1.0, 0.0]  #336 (line in Coconut source)
    assert gradBP(lambda v: coerceVar(float, Sum[float], v) * 3, Sum(2.0)) == Sum(3.0)  #337 (line in Coconut source)


# What gradients are:



def test_class():  #343 (line in Coconut source)
    assert zero([1, 2.0, (3, None)]) == [0, 0.0, (0, None)]  #344 (line in Coconut source)
    assert one({"a": [1, 2]}) == {"a": [1, 1]}  #345 (line in Coconut source)
    assert add([1, 2], [3,]) == [4, 2]  #346 (line in Coconut source)
    assert add([3,], [1, 2]) == [4, 2]  #347 (line in Coconut source)
    assert add(Just(1), nothing) == Just(1)  #348 (line in Coconut source)
    assert add(Just(1), Just(2)) == Just(3)  #349 (line in Coconut source)
    assert add({"a": 1}, {"a": 2, "b": 3}) == {"a": 3, "b": 3}  #350 (line in Coconut source)
    assert add(Line(1, 2), Line(3, 4)) == Line(4, 6)  #351 (line in Coconut source)
    assert add(NumBP(2), NumBP(3)) == NumBP(5)  #352 (line in Coconut source)
    assert (zero(NumBP(2)), one(NumBP(2))) == (NumBP(0), NumBP(1))  #353 (line in Coconut source)


# The Prelude's functions:



def test_prelude():  #359 (line in Coconut source)
    xs = [1.0, 2.0, 4.0]  #360 (line in Coconut source)
    assert backprop(B.product, [0.0, 2.0, 4.0]) == (0.0, [8.0, 0.0, 0.0])  #361 (line in Coconut source)
    assert backprop(B.maximum, xs) == (4.0, [0.0, 0.0, 1.0])  #362 (line in Coconut source)
    assert backprop(B.minimum, xs) == (1.0, [1.0, 0.0, 0.0])  #363 (line in Coconut source)
    assert backprop(lambda v: B.length(v) * 2, xs) == (6, [0.0, 0.0, 0.0])  #364 (line in Coconut source)
    assert backprop(lambda v: B.fmap((_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ())), v), xs) == ([1.0, 4.0, 16.0], [2.0, 4.0, 8.0])  #365 (line in Coconut source)
    assert backprop(lambda v: B.foldr(lambda x, y: x + y * 2, 0.0, v), xs) == (  #366 (line in Coconut source)
        21.0,  #367 (line in Coconut source)
        [1.0, 2.0, 4.0])  #368 (line in Coconut source)
    assert backprop(lambda v: B.foldl_(lambda y, x: x + y * 2, 0.0, v), xs) == (  #370 (line in Coconut source)
        12.0,  #371 (line in Coconut source)
        [4.0, 2.0, 1.0])  #372 (line in Coconut source)
    assert backprop(lambda x: B.pure(x, [None,]), 3.0) == ([3.0,], 1.0)  #374 (line in Coconut source)
    assert backprop(lambda x: B.fmapConst(x, xs), 3.0) == ([3.0,] * 3, 3.0)  #375 (line in Coconut source)
    assert backprop(lambda v: B.traverse(lambda x: Just(x * x), v), xs) == (  #376 (line in Coconut source)
        Just([1.0, 4.0, 16.0]),  #377 (line in Coconut source)
        [2.0, 4.0, 8.0])  #378 (line in Coconut source)
    assert backprop2(_coconut_partial(B.liftA2, (_coconut.operator.mul)), Just(2.0), Just(3.0)) == (  #380 (line in Coconut source)
        Just(6.0),  #381 (line in Coconut source)
        (Just(3.0), Just(2.0)))  #382 (line in Coconut source)
    assert backpropN(lambda vs: B.liftA3(lambda x, y, z: x * y * z, *vs), [Just(2.0), Just(3.0), Just(4.0)]) == (  #384 (line in Coconut source)
        Just(24.0), [Just(12.0), Just(8.0), Just(6.0)])  #385 (line in Coconut source)
    assert backprop(lambda v: B.mapAccumL(lambda s, x: (s + x, s * x), 0.0, v)[1], xs)[0] == [  #387 (line in Coconut source)
        0.0,  #388 (line in Coconut source)
        2.0,  #389 (line in Coconut source)
        12.0]  #390 (line in Coconut source)
    assert backprop(lambda v: B.mapAccumR(lambda s, x: (s + x, s * x), 0.0, v)[0], xs) == (  #392 (line in Coconut source)
        7.0,  #393 (line in Coconut source)
        [1.0,] * 3)  #394 (line in Coconut source)
    assert backprop(lambda v: B.round(v) * 3, 2.6) == (9, 3.0)  #396 (line in Coconut source)
    assert backprop(_coconut_partial(B.coerce, float, Sum[float]), Sum(2.0)) == (2.0, Sum(1.0))  #397 (line in Coconut source)


# A network that learns xor:



def _layer(net: T.Any, xs: T.Any) -> T.List[T.Any]:  #403 (line in Coconut source)
    return [  #404 (line in Coconut source)
        tanh(sum((w * x for w, x in zip(row, xs))) + bias)  #405 (line in Coconut source)
        for row, bias in zip(net.weights, net.biases)]  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layer)  #403 (line in Coconut source)


_XOR = [([0.0, 0.0], 0.0), ([0.0, 1.0], 1.0), ([1.0, 0.0], 1.0), ([1.0, 1.0], 0.0)]  #410 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def _loss(nets: T.Any) -> T.Any:  #413 (line in Coconut source)
    return _coconut_tail_call_of(sum)(  #414 (line in Coconut source)
        ((reduce(lambda xs, net: _layer(net, xs), nets, inputs)[0] - wanted)**2  #415 (line in Coconut source)
        for inputs, wanted in _XOR))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loss)  #413 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def _improved(nets: T.Any) -> T.Any:  #420 (line in Coconut source)
    return _coconut_tail_call_of(add)(nets, _scaled(-0.1, gradBP(_loss, nets)))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_improved)  #420 (line in Coconut source)


if TYPE_CHECKING:  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    def _scaled(k: float, x: T.Any) -> T.Any:  #423 (line in Coconut source)

        if _coconut.isinstance(x, float):  #425 (line in Coconut source)
            _coconut_case_x_0 = x  #425 (line in Coconut source)
            return k * _coconut_case_x_0  #425 (line in Coconut source)
        return (  #426 (line in Coconut source)
            fmap(_coconut_partial(_scaled, k), x) if (isinstance)(x, list) else type(x)(*map(_coconut_partial(_scaled, k), x)))  #427 (line in Coconut source)


else:  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    @_coconut_match_params('0 k, x', {"k": 'float', "x": 'T.Any', "return": 'T.Any'})  #423 (line in Coconut source)
    def _scaled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #423 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #423 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #423 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #423 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #423 (line in Coconut source)
        if not _coconut_match_check_0:  #425 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #425 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #425 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #425 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #425 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_0  #425 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, float):  #425 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #425 (line in Coconut source)
                    if not _coconut_match_kwargs:  #425 (line in Coconut source)
                        _coconut_match_check_0 = True  #425 (line in Coconut source)
            if _coconut_match_check_0:  #425 (line in Coconut source)
                k = _coconut_match_set_name_k  #425 (line in Coconut source)
                x = _coconut_match_set_name_x  #425 (line in Coconut source)

                return k * x  #425 (line in Coconut source)

        if not _coconut_match_check_0:  #426 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #426 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #426 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #426 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #426 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_2  #426 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #426 (line in Coconut source)
                if not _coconut_match_kwargs:  #426 (line in Coconut source)
                    _coconut_match_check_0 = True  #426 (line in Coconut source)
            if _coconut_match_check_0:  #426 (line in Coconut source)
                k = _coconut_match_set_name_k  #426 (line in Coconut source)
                x = _coconut_match_set_name_x  #426 (line in Coconut source)

                if (isinstance)(x, list):  #427 (line in Coconut source)
                    return _coconut_tail_call_of(fmap)(_coconut_partial(_scaled, k), x)  #427 (line in Coconut source)
                return _coconut_tail_call_of(type(x))(*map(_coconut_partial(_scaled, k), x))  #427 (line in Coconut source)



        if _coconut_match_check_0 is False:  #423 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scaled', _coconut_match_args, _coconut_match_kwargs)  #423 (line in Coconut source)




def test_learning():  #431 (line in Coconut source)
    rng = random.Random(1)  #432 (line in Coconut source)
    start = [  #433 (line in Coconut source)
        Net(  #434 (line in Coconut source)
            [[rng.uniform(-1, 1) for _ in range(ins)] for _ in range(outs)], [0.0,] * outs)  #435 (line in Coconut source)
        for ins, outs in [(2, 4), (4, 1)]]  #437 (line in Coconut source)
    learned = _coconut_iter_getitem(iterate(_improved, start), 300)  #439 (line in Coconut source)
    assert evalBP(_loss, start) > 0.5  #440 (line in Coconut source)
    assert evalBP(_loss, learned) < 0.05  #441 (line in Coconut source)



def test_long_computations():  #444 (line in Coconut source)
    # (neither a deep one nor one with many ways through it takes long)
    assert gradBP(lambda x: reduce(lambda y, _: y + x, range(20000), x), 1.0) == 20001.0  #446 (line in Coconut source)
    assert gradBP(lambda x: reduce(lambda y, _: y + y, range(100), x), 1.0) == 2.0**100  #447 (line in Coconut source)
