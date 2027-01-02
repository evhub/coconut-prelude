#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x20f70be4

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Copilot/Language/Operators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Copilot.Language.Operators: streams, and everything that works on them
(Copilot.Language.Stream and Copilot.Language.Operators.* in Haskell).

A stream has a value of one type at each step. Arithmetic and comparisons work
on streams, and so do exp, sin, and the Prelude's other functions of numbers;
a plain number, or a bool, is a stream that's always the same:

    temp = externW8("temperature", nothing)
    celsius = unsafeCast(Float, temp) * (150.0 / 255.0) - 50.0
    tooCold = celsius < 18.0    # a stream of bools

xs ++ ys starts with the values of a list, and goes on with a stream. A stream
that's defined by itself needs a function there, since Python isn't lazy, and
numbers that say what type they're from:

    nats: Stream[Word32] = [Word32(0)] ++ (() => nats + 1)

Coconut's operators from Haskell (++, &&, ||, ==>) all have the same precedence, lower than
Python's own: a == b && c == d needs no parentheses, but [True] ++ (a && b) does.

What's [] and # in Haskell is Python's: xs[i] is an array's element, and
battery.volts a struct's field. To change one, (xs !! i) =. y and
(battery !! "volts") =. y are the array and struct with y there, and =$ gives
what was there to a function.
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



if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #28 (line in Coconut source)

from prelude.base.num import FloatingNumber  #30 (line in Coconut source)
from prelude.base.types import Just  #31 (line in Coconut source)
from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import Nothing  #31 (line in Coconut source)
from prelude.Copilot import Core as _C  #32 (line in Coconut source)
from prelude.Copilot.Core import asType  #33 (line in Coconut source)
from prelude.Copilot.Core import badUsage  #33 (line in Coconut source)
from prelude.Copilot.Core import conformed  #33 (line in Coconut source)
from prelude.Copilot.Core import Float  #33 (line in Coconut source)
from prelude.Copilot.Core import isArray  #33 (line in Coconut source)
from prelude.Copilot.Core import isFloating  #33 (line in Coconut source)
from prelude.Copilot.Core import isIntegral  #33 (line in Coconut source)
from prelude.Copilot.Core import isStruct  #33 (line in Coconut source)
from prelude.Copilot.Core import showPython  #33 (line in Coconut source)
from prelude.Copilot.Core import structFields  #33 (line in Coconut source)
from prelude.Copilot.Core import typeOf  #33 (line in Coconut source)
from prelude.Data.Int import Int16  #46 (line in Coconut source)
from prelude.Data.Int import Int32  #46 (line in Coconut source)
from prelude.Data.Int import Int64  #46 (line in Coconut source)
from prelude.Data.Int import Int8  #46 (line in Coconut source)
from prelude.Data.Word import Word16  #47 (line in Coconut source)
from prelude.Data.Word import Word32  #47 (line in Coconut source)
from prelude.Data.Word import Word64  #47 (line in Coconut source)
from prelude.Data.Word import Word8  #47 (line in Coconut source)
from prelude.typevars import TypeForm  #48 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #60 (line in Coconut source)
class Stream(FloatingNumber, _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
    """
    data Stream a
    -- what a stream has at each step is worked out when it's interpreted, or by the C
    --  that it's compiled to, so x == y isn't True or False, but a stream of them
    """  #65 (line in Coconut source)
    __slots__ = ("streamType", "streamNode")  #66 (line in Coconut source)

    def __init__(self, streamType: T.Any, streamNode: "Node"):  #68 (line in Coconut source)
        object.__setattr__(self, "streamType", streamType)  # NOQA (initialization)  #69 (line in Coconut source)
        object.__setattr__(self, "streamNode", streamNode)  # NOQA (initialization)  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __add__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #72 (line in Coconut source)
        return _coconut_tail_call_of(_add)(self, other)  #72 (line in Coconut source)

    @_coconut_tco  #73 (line in Coconut source)
    def __radd__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #73 (line in Coconut source)
        return _coconut_tail_call_of(_add)(other, self)  #73 (line in Coconut source)

    @_coconut_tco  #74 (line in Coconut source)
    def __sub__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #74 (line in Coconut source)
        return _coconut_tail_call_of(_sub)(self, other)  #74 (line in Coconut source)

    @_coconut_tco  #75 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #75 (line in Coconut source)
        return _coconut_tail_call_of(_sub)(other, self)  #75 (line in Coconut source)

    @_coconut_tco  #76 (line in Coconut source)
    def __mul__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #76 (line in Coconut source)
        return _coconut_tail_call_of(_mul)(self, other)  #76 (line in Coconut source)

    @_coconut_tco  #77 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #77 (line in Coconut source)
        return _coconut_tail_call_of(_mul)(other, self)  #77 (line in Coconut source)

    @_coconut_tco  #78 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #78 (line in Coconut source)
        return _coconut_tail_call_of(_fdiv)(self, other)  #78 (line in Coconut source)

    @_coconut_tco  #79 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #79 (line in Coconut source)
        return _coconut_tail_call_of(_fdiv)(other, self)  #79 (line in Coconut source)

    @_coconut_tco  #80 (line in Coconut source)
    def __mod__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #80 (line in Coconut source)
        return _coconut_tail_call_of(mod)(self, other)  #80 (line in Coconut source)

    @_coconut_tco  #81 (line in Coconut source)
    def __rmod__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #81 (line in Coconut source)
        return _coconut_tail_call_of(mod)(other, self)  #81 (line in Coconut source)

    @_coconut_tco  #82 (line in Coconut source)
    def __pow__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #82 (line in Coconut source)
        return _coconut_tail_call_of(_power)(self, other)  #82 (line in Coconut source)

    @_coconut_tco  #83 (line in Coconut source)
    def __rpow__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #83 (line in Coconut source)
        return _coconut_tail_call_of(_power)(other, self)  #83 (line in Coconut source)

    @_coconut_tco  #84 (line in Coconut source)
    def __neg__(self) -> Stream[_coconut_typevar_A_0]:  #84 (line in Coconut source)
        return _coconut_tail_call_of(_sub)(0, self)  #84 (line in Coconut source)

    def __pos__(self) -> Stream[_coconut_typevar_A_0]:  #85 (line in Coconut source)
        return self  #85 (line in Coconut source)

    @_coconut_tco  #86 (line in Coconut source)
    def __abs__(self) -> Stream[_coconut_typevar_A_0]:  #86 (line in Coconut source)
        return _coconut_tail_call_of(_abs)(self)  #86 (line in Coconut source)

    @_coconut_tco  #87 (line in Coconut source)
    def __signum__(self) -> Stream[_coconut_typevar_A_0]:  #87 (line in Coconut source)
        return _coconut_tail_call_of(_signum)(self)  #87 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def __and__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #89 (line in Coconut source)
        return _coconut_tail_call_of(_bits)(_C.BwAnd, self, other)  #89 (line in Coconut source)

    @_coconut_tco  #90 (line in Coconut source)
    def __rand__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #90 (line in Coconut source)
        return _coconut_tail_call_of(_bits)(_C.BwAnd, other, self)  #90 (line in Coconut source)

    @_coconut_tco  #91 (line in Coconut source)
    def __or__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #91 (line in Coconut source)
        return _coconut_tail_call_of(_bits)(_C.BwOr, self, other)  #91 (line in Coconut source)

    @_coconut_tco  #92 (line in Coconut source)
    def __ror__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #92 (line in Coconut source)
        return _coconut_tail_call_of(_bits)(_C.BwOr, other, self)  #92 (line in Coconut source)

    @_coconut_tco  #93 (line in Coconut source)
    def __xor__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #93 (line in Coconut source)
        return _coconut_tail_call_of(_bits)(_C.BwXor, self, other)  #93 (line in Coconut source)

    @_coconut_tco  #94 (line in Coconut source)
    def __rxor__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #94 (line in Coconut source)
        return _coconut_tail_call_of(_bits)(_C.BwXor, other, self)  #94 (line in Coconut source)

    @_coconut_tco  #95 (line in Coconut source)
    def __invert__(self) -> Stream[_coconut_typevar_A_0]:  #95 (line in Coconut source)
        return _coconut_tail_call_of(complement)(self)  #95 (line in Coconut source)

    @_coconut_tco  #96 (line in Coconut source)
    def __lshift__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #96 (line in Coconut source)
        return _coconut_tail_call_of(_shift)(_C.BwShiftL, self, other)  #96 (line in Coconut source)

    @_coconut_tco  #97 (line in Coconut source)
    def __rlshift__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #97 (line in Coconut source)
        return _coconut_tail_call_of(_shift)(_C.BwShiftL, other, self)  #97 (line in Coconut source)

    @_coconut_tco  #98 (line in Coconut source)
    def __rshift__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #98 (line in Coconut source)
        return _coconut_tail_call_of(_shift)(_C.BwShiftR, self, other)  #98 (line in Coconut source)

    @_coconut_tco  #99 (line in Coconut source)
    def __rrshift__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #99 (line in Coconut source)
        return _coconut_tail_call_of(_shift)(_C.BwShiftR, other, self)  #99 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #101 (line in Coconut source)
    def __eq__(self, other: T.Any) -> Stream[bool]:  # type: ignore[override]  #101 (line in Coconut source)
        return _coconut_tail_call_of(_compared)(_C.Eq, (_coconut.operator.eq), self, other)  # type: ignore[override]  #101 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #102 (line in Coconut source)
    def __ne__(self, other: T.Any) -> Stream[bool]:  # type: ignore[override]  #102 (line in Coconut source)
        return _coconut_tail_call_of(_compared)(_C.Ne, (_coconut.operator.ne), self, other)  # type: ignore[override]  #102 (line in Coconut source)

    @_coconut_tco  #103 (line in Coconut source)
    def __lt__(self, other: T.Any) -> Stream[bool]:  #103 (line in Coconut source)
        return _coconut_tail_call_of(_compared)(_C.Lt, (_coconut.operator.lt), self, other)  #103 (line in Coconut source)

    @_coconut_tco  #104 (line in Coconut source)
    def __le__(self, other: T.Any) -> Stream[bool]:  #104 (line in Coconut source)
        return _coconut_tail_call_of(_compared)(_C.Le, (_coconut.operator.le), self, other)  #104 (line in Coconut source)

    @_coconut_tco  #105 (line in Coconut source)
    def __gt__(self, other: T.Any) -> Stream[bool]:  #105 (line in Coconut source)
        return _coconut_tail_call_of(_compared)(_C.Gt, (_coconut.operator.gt), self, other)  #105 (line in Coconut source)

    @_coconut_tco  #106 (line in Coconut source)
    def __ge__(self, other: T.Any) -> Stream[bool]:  #106 (line in Coconut source)
        return _coconut_tail_call_of(_compared)(_C.Ge, (_coconut.operator.ge), self, other)  #106 (line in Coconut source)

    @_coconut_tco  #107 (line in Coconut source)
    def __hash__(self) -> int:  #107 (line in Coconut source)
        return _coconut_tail_call_of(object.__hash__)(self)  #107 (line in Coconut source)


    @_coconut_tco  #109 (line in Coconut source)
    def __exp__(self) -> Stream[_coconut_typevar_A_0]:  #109 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Exp, self)  #109 (line in Coconut source)

    @_coconut_tco  #110 (line in Coconut source)
    def __sqrt__(self) -> Stream[_coconut_typevar_A_0]:  #110 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Sqrt, self)  #110 (line in Coconut source)

    @_coconut_tco  #111 (line in Coconut source)
    def __log__(self) -> Stream[_coconut_typevar_A_0]:  #111 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Log, self)  #111 (line in Coconut source)

    @_coconut_tco  #112 (line in Coconut source)
    def __sin__(self) -> Stream[_coconut_typevar_A_0]:  #112 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Sin, self)  #112 (line in Coconut source)

    @_coconut_tco  #113 (line in Coconut source)
    def __tan__(self) -> Stream[_coconut_typevar_A_0]:  #113 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Tan, self)  #113 (line in Coconut source)

    @_coconut_tco  #114 (line in Coconut source)
    def __cos__(self) -> Stream[_coconut_typevar_A_0]:  #114 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Cos, self)  #114 (line in Coconut source)

    @_coconut_tco  #115 (line in Coconut source)
    def __asin__(self) -> Stream[_coconut_typevar_A_0]:  #115 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Asin, self)  #115 (line in Coconut source)

    @_coconut_tco  #116 (line in Coconut source)
    def __atan__(self) -> Stream[_coconut_typevar_A_0]:  #116 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Atan, self)  #116 (line in Coconut source)

    @_coconut_tco  #117 (line in Coconut source)
    def __acos__(self) -> Stream[_coconut_typevar_A_0]:  #117 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Acos, self)  #117 (line in Coconut source)

    @_coconut_tco  #118 (line in Coconut source)
    def __sinh__(self) -> Stream[_coconut_typevar_A_0]:  #118 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Sinh, self)  #118 (line in Coconut source)

    @_coconut_tco  #119 (line in Coconut source)
    def __tanh__(self) -> Stream[_coconut_typevar_A_0]:  #119 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Tanh, self)  #119 (line in Coconut source)

    @_coconut_tco  #120 (line in Coconut source)
    def __cosh__(self) -> Stream[_coconut_typevar_A_0]:  #120 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Cosh, self)  #120 (line in Coconut source)

    @_coconut_tco  #121 (line in Coconut source)
    def __asinh__(self) -> Stream[_coconut_typevar_A_0]:  #121 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Asinh, self)  #121 (line in Coconut source)

    @_coconut_tco  #122 (line in Coconut source)
    def __atanh__(self) -> Stream[_coconut_typevar_A_0]:  #122 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Atanh, self)  #122 (line in Coconut source)

    @_coconut_tco  #123 (line in Coconut source)
    def __acosh__(self) -> Stream[_coconut_typevar_A_0]:  #123 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Acosh, self)  #123 (line in Coconut source)

    @_coconut_tco  #124 (line in Coconut source)
    def __ceil__(self) -> Stream[_coconut_typevar_A_0]:  #124 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Ceiling, self)  #124 (line in Coconut source)

    @_coconut_tco  #125 (line in Coconut source)
    def __floor__(self) -> Stream[_coconut_typevar_A_0]:  #125 (line in Coconut source)
        return _coconut_tail_call_of(_floating)(_C.Floor, self)  #125 (line in Coconut source)

    @_coconut_tco  #126 (line in Coconut source)
    def __atan2__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #126 (line in Coconut source)
        return _coconut_tail_call_of(_floating2)(_C.Atan2, self, other)  #126 (line in Coconut source)

    @_coconut_tco  #127 (line in Coconut source)
    def __ratan2__(self, other: T.Any) -> Stream[_coconut_typevar_A_0]:  #127 (line in Coconut source)
        return _coconut_tail_call_of(_floating2)(_C.Atan2, other, self)  #127 (line in Coconut source)


    @_coconut_tco  #129 (line in Coconut source)
    def __getitem__(self, i: T.Any) -> Stream[T.Any]:  #129 (line in Coconut source)
        return _coconut_tail_call_of(_element)(self, i)  #129 (line in Coconut source)

    @_coconut_tco  #130 (line in Coconut source)
    def __getattr__(self, name: str) -> Stream[T.Any]:  #130 (line in Coconut source)
        return _coconut_tail_call_of(_field)(self, name)  #130 (line in Coconut source)


    def __bool__(self) -> bool:  #132 (line in Coconut source)
        raise TypeError(  #133 (line in Coconut source)
            "a stream isn't true or false: use &&, ||, not_, and mux rather than and, or, not, and if")  #134 (line in Coconut source)


    def __iter__(self) -> T.Any:  #137 (line in Coconut source)
        raise TypeError("a stream's elements aren't known yet")  #138 (line in Coconut source)


    def __contains__(self, x: T.Any) -> T.Any:  #140 (line in Coconut source)
        raise TypeError("a stream's elements aren't known yet")  #141 (line in Coconut source)


    def __repr__(self) -> str:  #143 (line in Coconut source)
        return f"<Stream of {showPython(self.streamType)}>"  #143 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #143 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #143 (line in Coconut source)

class _coconut_union_Node(_coconut.union_base):  #146 (line in Coconut source)
    """What a stream is made of: the constructors of Haskell's Stream."""  #147 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Append], _coconut.typing.Type[Const], _coconut.typing.Type[Drop], _coconut.typing.Type[Extern], _coconut.typing.Type[Local], _coconut.typing.Type[Var], _coconut.typing.Type[Op1], _coconut.typing.Type[Op2], _coconut.typing.Type[Op3], _coconut.typing.Type[Label]], ...]]'  #146 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Node]]'  #146 (line in Coconut source)
    else:  #146 (line in Coconut source)
        _coconut_union_variants = ('Append', 'Const', 'Drop', 'Extern', 'Local', 'Var', 'Op1', 'Op2', 'Op3', 'Label')  #146 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Node = _coconut.class_named(_coconut_py_str('Node'))(_coconut_union_Node)  #146 (line in Coconut source)
class Append(_coconut_union_Node, _coconut.NamedTuple("Append", [("buffer", '_coconut.typing.Sequence[T.Any]'), ("rest", '_coconut.typing.Callable[[], Stream[T.Any]]')]), _coconut.union_variant):  #148 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('buffer', 'rest')  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        buffer: _coconut.typing.Sequence[T.Any]  #148 (line in Coconut source)
        rest: _coconut.typing.Callable[[], Stream[T.Any]]  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (buffer, rest,) = _coconut.data_field_getters(2)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('buffer', 'rest'))  #148 (line in Coconut source)
class Const(_coconut_union_Node, _coconut.NamedTuple("Const", [("value", 'T.Any')]), _coconut.union_variant):  #149 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('value',)  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        value: T.Any  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #149 (line in Coconut source)
class Drop(_coconut_union_Node, _coconut.NamedTuple("Drop", [("amount", 'int'), ("stream", 'Stream[T.Any]')]), _coconut.union_variant):  #150 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('amount', 'stream')  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        amount: int  #150 (line in Coconut source)
        stream: Stream[T.Any]  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount, stream,) = _coconut.data_field_getters(2)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount', 'stream'))  #150 (line in Coconut source)
class Extern(_coconut_union_Node, _coconut.NamedTuple("Extern", [("name", 'str'), ("samples", 'T.Any')]), _coconut.union_variant):  #151 (line in Coconut source)
    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ('name', 'samples')  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        name: str  #151 (line in Coconut source)
        samples: T.Any  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, samples,) = _coconut.data_field_getters(2)  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'samples'))  #151 (line in Coconut source)
class Local(_coconut_union_Node, _coconut.NamedTuple("Local", [("bound", 'Stream[T.Any]'), ("token", 'object'), ("body", 'Stream[T.Any]')]), _coconut.union_variant):  #152 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('bound', 'token', 'body')  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        bound: Stream[T.Any]  #152 (line in Coconut source)
        token: object  #152 (line in Coconut source)
        body: Stream[T.Any]  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bound, token, body,) = _coconut.data_field_getters(3)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bound', 'token', 'body'))  #152 (line in Coconut source)
class Var(_coconut_union_Node, _coconut.NamedTuple("Var", [("token", 'object')]), _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('token',)  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        token: object  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (token,) = _coconut.data_field_getters(1)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('token',))  #153 (line in Coconut source)
class Op1(_coconut_union_Node, _coconut.NamedTuple("Op1", [("op", '_C.AnyOp1'), ("x", 'Stream[T.Any]')]), _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('op', 'x')  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        op: _C.AnyOp1  #154 (line in Coconut source)
        x: Stream[T.Any]  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, x,) = _coconut.data_field_getters(2)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'x'))  #154 (line in Coconut source)
class Op2(_coconut_union_Node, _coconut.NamedTuple("Op2", [("op", '_C.AnyOp2'), ("x", 'Stream[T.Any]'), ("y", 'Stream[T.Any]')]), _coconut.union_variant):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ('op', 'x', 'y')  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        op: _C.AnyOp2  #155 (line in Coconut source)
        x: Stream[T.Any]  #155 (line in Coconut source)
        y: Stream[T.Any]  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, x, y,) = _coconut.data_field_getters(3)  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'x', 'y'))  #155 (line in Coconut source)
class Op3(_coconut_union_Node, _coconut.NamedTuple("Op3", [("op", '_C.AnyOp3'), ("x", 'Stream[T.Any]'), ("y", 'Stream[T.Any]'), ("z", 'Stream[T.Any]')]), _coconut.union_variant):  #156 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('op', 'x', 'y', 'z')  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        op: _C.AnyOp3  #156 (line in Coconut source)
        x: Stream[T.Any]  #156 (line in Coconut source)
        y: Stream[T.Any]  #156 (line in Coconut source)
        z: Stream[T.Any]  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, x, y, z,) = _coconut.data_field_getters(4)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'x', 'y', 'z'))  #156 (line in Coconut source)
class Label(_coconut_union_Node, _coconut.NamedTuple("Label", [("text", 'str'), ("stream", 'Stream[T.Any]')]), _coconut.union_variant):  #157 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ('text', 'stream')  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        text: str  #157 (line in Coconut source)
        stream: Stream[T.Any]  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, stream,) = _coconut.data_field_getters(2)  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'stream'))  #157 (line in Coconut source)


if TYPE_CHECKING:  #146 (line in Coconut source)
    Node: _coconut.typing.TypeAlias = Append | Const | Drop | Extern | Local | Var | Op1 | Op2 | Op3 | Label  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    _coconut_union_Node.__union_variants__ = (Append, Const, Drop, Extern, Local, Var, Op1, Op2, Op3, Label)  #146 (line in Coconut source)
    _coconut_union_Node.__union__ = _coconut_union_Node  #146 (line in Coconut source)
    Node = _coconut_union_Node  #146 (line in Coconut source)

if TYPE_CHECKING:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def asStream(tp: T.Any, x: T.Any) -> Stream[T.Any]:  #160 (line in Coconut source)
        """A stream of a type: one that has to be already, or one that's always the same."""  #160 (line in Coconut source)

        _coconut_case_item_0 = x  #163 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Stream, _coconut.typing.cast(Stream, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #163 (line in Coconut source)
        if _coconut.bool():  #163 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #163 (line in Coconut source)
            _coconut_case_tp_0 = tp  #163 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_0  #163 (line in Coconut source)
            if _coconut_case_x_0.streamType == _coconut_case_tp_0:  #163 (line in Coconut source)
                return _coconut_case_x_0  #163 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Stream, _coconut.typing.cast(Stream, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #164 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #164 (line in Coconut source)
            _coconut_case_x_1 = x  #164 (line in Coconut source)
            return badUsage(  #164 (line in Coconut source)
                f"this needs a stream of {showPython(tp)}, rather than of "  #165 (line in Coconut source)
                + f"{showPython(_coconut_case_x_1.streamType)}; cast and unsafeCast make one from another")  #166 (line in Coconut source)
        return Stream(tp, Const(conformed(tp, x)))  #168 (line in Coconut source)


else:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    @_coconut_match_params('0 tp, x', {"tp": 'T.Any', "x": 'T.Any', "return": 'Stream[T.Any]'})  #160 (line in Coconut source)
    def asStream(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)
        """A stream of a type: one that has to be already, or one that's always the same."""  #160 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #160 (line in Coconut source)
        if not _coconut_match_check_0:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #163 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #163 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #163 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, Stream):  #163 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_0 = True  #163 (line in Coconut source)
            if _coconut_match_check_0:  #163 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #163 (line in Coconut source)
                x = _coconut_match_set_name_x  #163 (line in Coconut source)
                if x.streamType == tp:  #163 (line in Coconut source)

                    return x  #163 (line in Coconut source)
                else:  #163 (line in Coconut source)
                    _coconut_match_check_0 = False  #163 (line in Coconut source)

        if not _coconut_match_check_0:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #164 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #164 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #164 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, Stream):  #164 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #164 (line in Coconut source)
                x = _coconut_match_set_name_x  #164 (line in Coconut source)

                return _coconut_tail_call_of(badUsage)(  #164 (line in Coconut source)
                    f"this needs a stream of {showPython(tp)}, rather than of "  #165 (line in Coconut source)
                    + f"{showPython(x.streamType)}; cast and unsafeCast make one from another")  #166 (line in Coconut source)

        if not _coconut_match_check_0:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #168 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #168 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_4  #168 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_0 = True  #168 (line in Coconut source)
            if _coconut_match_check_0:  #168 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #168 (line in Coconut source)
                x = _coconut_match_set_name_x  #168 (line in Coconut source)

                return Stream(tp, Const(conformed(tp, x)))  #168 (line in Coconut source)



        if _coconut_match_check_0 is False:  #160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asStream', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)




if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def _together(x: T.Any, y: T.Any) -> (_coconut.typing.Tuple[Stream[T.Any], Stream[T.Any]]):  #171 (line in Coconut source)
        """Two streams of the same type, one of which can be a value."""  #171 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(Stream, _coconut.typing.cast(Stream, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #174 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #174 (line in Coconut source)
            _coconut_case_x_2 = x  #174 (line in Coconut source)
            return (_coconut_case_x_2, asStream(_coconut_case_x_2.streamType, y))  #174 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Stream, _coconut.typing.cast(Stream, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #175 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_3):  #175 (line in Coconut source)
            _coconut_case_y_0 = y  #175 (line in Coconut source)
            return (asStream(_coconut_case_y_0.streamType, x), _coconut_case_y_0)  #175 (line in Coconut source)
        return _together(constant(x), y)  #176 (line in Coconut source)


else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": '(_coconut.typing.Tuple[Stream[T.Any], Stream[T.Any]])'})  #171 (line in Coconut source)
    def _together(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
        """Two streams of the same type, one of which can be a value."""  #171 (line in Coconut source)
        while True:  #171 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #171 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #171 (line in Coconut source)
            if not _coconut_match_check_1:  #174 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #174 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #174 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_6, Stream):  #174 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #174 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_7  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_1 = True  #174 (line in Coconut source)
                if _coconut_match_check_1:  #174 (line in Coconut source)
                    x = _coconut_match_set_name_x  #174 (line in Coconut source)
                    y = _coconut_match_set_name_y  #174 (line in Coconut source)

                    return (x, asStream(x.streamType, y))  #174 (line in Coconut source)

            if not _coconut_match_check_1:  #175 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #175 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #175 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #175 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_9, Stream):  #175 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_9  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_1 = True  #175 (line in Coconut source)
                if _coconut_match_check_1:  #175 (line in Coconut source)
                    x = _coconut_match_set_name_x  #175 (line in Coconut source)
                    y = _coconut_match_set_name_y  #175 (line in Coconut source)

                    return (asStream(y.streamType, x), y)  #175 (line in Coconut source)

            if not _coconut_match_check_1:  #176 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #176 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #176 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #176 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #176 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_11  #176 (line in Coconut source)
                    if not _coconut_match_kwargs:  #176 (line in Coconut source)
                        _coconut_match_check_1 = True  #176 (line in Coconut source)
                if _coconut_match_check_1:  #176 (line in Coconut source)
                    x = _coconut_match_set_name_x  #176 (line in Coconut source)
                    y = _coconut_match_set_name_y  #176 (line in Coconut source)

                    try:  #176 (line in Coconut source)
                        _coconut_tre_check_0 = _together is _coconut_recursive_func_0  #176 (line in Coconut source)
                    except _coconut.NameError:  #176 (line in Coconut source)
                        _coconut_tre_check_0 = False  #176 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #176 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (constant(x), y,), {}  #176 (line in Coconut source)
                        continue  #176 (line in Coconut source)
                    else:  #176 (line in Coconut source)
                        return _coconut_tail_call_of(_together)(constant(x), y)  #176 (line in Coconut source)




            if _coconut_match_check_1 is False:  #171 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _together', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)
            return None  #171 (line in Coconut source)

    _coconut_recursive_func_0 = _together  #171 (line in Coconut source)



if TYPE_CHECKING:  #179 (line in Coconut source)
    def _constant_of(x: Stream[T.Any]) -> T.Any:  #179 (line in Coconut source)
        """The value of a stream that's always the same, or None."""  #179 (line in Coconut source)

        if (_coconut.isinstance)(x.streamNode, Const):  #182 (line in Coconut source)
            return T.cast(T.Any, x.streamNode).value  #182 (line in Coconut source)
        return None  #183 (line in Coconut source)


else:  #179 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'Stream[T.Any]', "return": 'T.Any'})  #179 (line in Coconut source)
    def _constant_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)
        """The value of a stream that's always the same, or None."""  #179 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #179 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #179 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #179 (line in Coconut source)
        if not _coconut_match_check_2:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #182 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_2 = True  #182 (line in Coconut source)
            if _coconut_match_check_2:  #182 (line in Coconut source)
                x = _coconut_match_set_name_x  #182 (line in Coconut source)
                if (_coconut.isinstance)(x.streamNode, Const):  #182 (line in Coconut source)

                    return T.cast(T.Any, x.streamNode).value  #182 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut_match_check_2 = False  #182 (line in Coconut source)

        if not _coconut_match_check_2:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #183 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_2 = True  #183 (line in Coconut source)
            if _coconut_match_check_2:  #183 (line in Coconut source)
                x = _coconut_match_set_name_x  #183 (line in Coconut source)

                return None  #183 (line in Coconut source)



        if _coconut_match_check_2 is False:  #179 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _constant_of', _coconut_match_args, _coconut_match_kwargs)  #179 (line in Coconut source)




def _check(ok: _coconut.typing.Callable[[T.Any], bool], what: str, x: Stream[T.Any]) -> T.Any:  #186 (line in Coconut source)
    if not ok(x.streamType):  #187 (line in Coconut source)
        badUsage(f"{what} isn't for streams of {showPython(x.streamType)}")  #188 (line in Coconut source)
    return x.streamType  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #186 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def _isNumber(tp: T.Any) -> bool:  #192 (line in Coconut source)
    if TYPE_CHECKING:  #192 (line in Coconut source)
        return isIntegral(tp) or isFloating(tp)  #192 (line in Coconut source)
    else:  #192 (line in Coconut source)
        _coconut_tail_operand_0 = isIntegral(tp)  #192 (line in Coconut source)
        if _coconut_tail_operand_0:  #192 (line in Coconut source)
            return _coconut_tail_operand_0  #192 (line in Coconut source)
        return _coconut_tail_call_of(isFloating)(tp)  #192 (line in Coconut source)



# Arithmetic, which is done here already if it's known what to do it with:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isNumber)  #192 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def _add(a: T.Any, b: T.Any) -> Stream[T.Any]:  #198 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_y_0 = _together(a, b)  #203 (line in Coconut source)
    _coconut_where_tp_0 = _check(_isNumber, "+", _coconut_where_x_0)  #204 (line in Coconut source)
    _coconut_where_p_0, _coconut_where_q_0 = _constant_of(_coconut_where_x_0), _constant_of(_coconut_where_y_0)  #205 (line in Coconut source)


    if _coconut_where_p_0 is not None and _coconut_where_q_0 is None and _coconut_where_p_0 == 0:  #201 (line in Coconut source)
        return _coconut_where_y_0  #201 (line in Coconut source)
    if _coconut_where_q_0 is not None and _coconut_where_p_0 is None and _coconut_where_q_0 == 0:  #201 (line in Coconut source)
        return _coconut_where_x_0  #201 (line in Coconut source)
    return _coconut_tail_call_of(_op2)(_coconut_where_tp_0, _C.Add(_coconut_where_tp_0), _coconut_where_x_0, _coconut_where_y_0, (_coconut.operator.add))  #201 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add)  #198 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _sub(a: T.Any, b: T.Any) -> Stream[T.Any]:  #208 (line in Coconut source)
    _coconut_where_x_1, _coconut_where_y_1 = _together(a, b)  #212 (line in Coconut source)
    _coconut_where_tp_1 = _check(_isNumber, "-", _coconut_where_x_1)  #213 (line in Coconut source)
    _coconut_where_p_1, _coconut_where_q_1 = _constant_of(_coconut_where_x_1), _constant_of(_coconut_where_y_1)  #214 (line in Coconut source)


    if _coconut_where_q_1 is not None and _coconut_where_p_1 is None and _coconut_where_q_1 == 0:  #210 (line in Coconut source)
        return _coconut_where_x_1  #210 (line in Coconut source)
    return _coconut_tail_call_of(_op2)(_coconut_where_tp_1, _C.Sub(_coconut_where_tp_1), _coconut_where_x_1, _coconut_where_y_1, (_coconut_minus))  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sub)  #208 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _mul(a: T.Any, b: T.Any) -> Stream[T.Any]:  #217 (line in Coconut source)
    _coconut_where_x_2, _coconut_where_y_2 = _together(a, b)  #223 (line in Coconut source)
    _coconut_where_tp_2 = _check(_isNumber, "*", _coconut_where_x_2)  #224 (line in Coconut source)
    _coconut_where_p_2, _coconut_where_q_2 = _constant_of(_coconut_where_x_2), _constant_of(_coconut_where_y_2)  #225 (line in Coconut source)


    if (_coconut_where_p_2 is  #217 (line in Coconut source)
        None) == (_coconut_where_q_2 is None):  #218 (line in Coconut source)
        return _coconut_tail_call_of(_op2)(_coconut_where_tp_2, _C.Mul(_coconut_where_tp_2), _coconut_where_x_2, _coconut_where_y_2, (_coconut.operator.mul))  #217 (line in Coconut source)
    if _coconut_where_p_2 == 0 or _coconut_where_q_2 == 1:  #217 (line in Coconut source)
        return _coconut_where_x_2  #217 (line in Coconut source)
    if _coconut_where_q_2 == 0 or _coconut_where_p_2 == 1:  #217 (line in Coconut source)
        return _coconut_where_y_2  #217 (line in Coconut source)
    return _coconut_tail_call_of(_op2)(_coconut_where_tp_2, _C.Mul(_coconut_where_tp_2), _coconut_where_x_2, _coconut_where_y_2, (_coconut.operator.mul))  #217 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mul)  #217 (line in Coconut source)


def _op2(  #228 (line in Coconut source)
    tp: T.Any,  #229 (line in Coconut source)
    op: T.Any,  #230 (line in Coconut source)
    x: Stream[T.Any],  #231 (line in Coconut source)
    y: Stream[T.Any],  #232 (line in Coconut source)
    known: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #233 (line in Coconut source)
    ) -> Stream[T.Any]:  #234 (line in Coconut source)
    """An operator, unless both of its arguments are known."""  #235 (line in Coconut source)
    _coconut_where_p_3, _coconut_where_q_3 = _constant_of(x), _constant_of(y)  #240 (line in Coconut source)


    return (  #236 (line in Coconut source)
        Stream(tp, Op2(op, x, y)) if _coconut_where_p_3 is None or _coconut_where_q_3 is None  #237 (line in Coconut source)
        else Stream(tp, Const(tp(known(_coconut_where_p_3, _coconut_where_q_3)))))  #238 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_op2)  #228 (line in Coconut source)


def _op1(op: T.Any, x: Stream[T.Any], known: _coconut.typing.Callable[[T.Any], T.Any]) -> Stream[T.Any]:  #243 (line in Coconut source)
    return (Stream(x.streamType, Op1(op, x)) if (value := _constant_of(x)) is None  #244 (line in Coconut source)
        else Stream(x.streamType, Const(x.streamType(known(value)))))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_op1)  #243 (line in Coconut source)


def _fdiv(a: T.Any, b: T.Any) -> Stream[T.Any]:  #249 (line in Coconut source)
    _coconut_where_x_3, _coconut_where_y_3 = _together(a, b)  #251 (line in Coconut source)
    _coconut_where_tp_3 = _check(isFloating, "/", _coconut_where_x_3)  #252 (line in Coconut source)


    return Stream(_coconut_where_tp_3, Op2(_C.Fdiv(_coconut_where_tp_3), _coconut_where_x_3, _coconut_where_y_3))  #250 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fdiv)  #249 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def _abs(x: Stream[T.Any]) -> Stream[T.Any]:  #255 (line in Coconut source)
    return _coconut_tail_call_of(_op1)(  #255 (line in Coconut source)
        _C.Abs(_check(_isNumber, "abs", x)), x, abs)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abs)  #255 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def _signum(x: Stream[T.Any]) -> Stream[T.Any]:  #260 (line in Coconut source)
    return _coconut_tail_call_of(_op1)(  #260 (line in Coconut source)
        _C.Sign(_check(_isNumber, "signum", x)),  #261 (line in Coconut source)
        x,  #262 (line in Coconut source)
        (lambda value: 1 if value > 0 else -1 if value < 0 else value))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signum)  #260 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #267 (line in Coconut source)

def recip(x: Stream[_coconut_typevar_A_1]) -> Stream[_coconut_typevar_A_1]:  #267 (line in Coconut source)
    """
    recip :: Stream a -> Stream a
    """  #270 (line in Coconut source)
    _coconut_where_tp_4 = _check(isFloating, "recip", x)  #275 (line in Coconut source)


    return (  #271 (line in Coconut source)
        Stream(_coconut_where_tp_4, Op1(_C.Recip(_coconut_where_tp_4), x)) if _constant_of(x) is None or _constant_of(x) == 0  #272 (line in Coconut source)
        else Stream(_coconut_where_tp_4, Const(_coconut_where_tp_4(1 / _constant_of(x)))))  #273 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(recip)  #267 (line in Coconut source)


def _floating(op: T.Any, x: Stream[T.Any]) -> Stream[T.Any]:  #278 (line in Coconut source)
    _coconut_where_tp_5 = _check(isFloating, op.__name__.lower(), x)  #280 (line in Coconut source)


    return Stream(_coconut_where_tp_5, Op1(op(_coconut_where_tp_5), x))  #279 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_floating)  #278 (line in Coconut source)


def _floating2(op: T.Any, a: T.Any, b: T.Any) -> Stream[T.Any]:  #283 (line in Coconut source)
    _coconut_where_x_4, _coconut_where_y_4 = _together(a, b)  #285 (line in Coconut source)
    _coconut_where_tp_6 = _check(isFloating, op.__name__.lower(), _coconut_where_x_4)  #286 (line in Coconut source)


    return Stream(_coconut_where_tp_6, Op2(op(_coconut_where_tp_6), _coconut_where_x_4, _coconut_where_y_4))  #284 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_floating2)  #283 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def logBase(base: T.Any, x: T.Any) -> Stream[T.Any]:  #289 (line in Coconut source)
    """
    logBase :: Stream a -> Stream a -> Stream a
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(_floating2)(_C.Logb, base, x)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logBase)  #289 (line in Coconut source)


def div(a: T.Any, b: T.Any) -> Stream[T.Any]:  #296 (line in Coconut source)
    """
    div :: Stream a -> Stream a -> Stream a
    -- rounds toward 0, as C does (and not down, as Haskell's own div would)
    """  #300 (line in Coconut source)
    x, y = _together(a, b)  #301 (line in Coconut source)
    tp = _check(isIntegral, "div", x)  #302 (line in Coconut source)
    p, q = _constant_of(x), _constant_of(y)  #303 (line in Coconut source)
    if q is not None and q == 0:  #304 (line in Coconut source)
        badUsage("in div: division by zero.")  #305 (line in Coconut source)
    return (  #306 (line in Coconut source)
        x if p is not None and p == 0  #307 (line in Coconut source)
        else x if q is not None and q == 1  #308 (line in Coconut source)
        else Stream(tp, Op2(_C.Div(tp), x, y)))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(div)  #296 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def mod(a: T.Any, b: T.Any) -> Stream[T.Any]:  #313 (line in Coconut source)
    """
    mod :: Stream a -> Stream a -> Stream a
    -- also x % y. The result has the sign of y
    """  #317 (line in Coconut source)
    x, y = _together(a, b)  #318 (line in Coconut source)
    tp = _check(isIntegral, "mod", x)  #319 (line in Coconut source)
    p, q = _constant_of(x), _constant_of(y)  #320 (line in Coconut source)
    if q is not None and q == 0:  #321 (line in Coconut source)
        badUsage("in mod: division by zero.")  #322 (line in Coconut source)
    if p is not None and p == 0:  #323 (line in Coconut source)
        return x  #323 (line in Coconut source)
    return _coconut_tail_call_of(_op2)(tp, _C.Mod(tp), x, y, (_coconut.operator.mod))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mod)  #313 (line in Coconut source)


if TYPE_CHECKING:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    def _power(a: T.Any, b: T.Any) -> Stream[T.Any]:  #326 (line in Coconut source)
        """(**) for numbers with a fraction, and (^) for others."""  #326 (line in Coconut source)

        _coconut_case_item_1 = a  #329 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Stream, _coconut.typing.cast(Stream, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #329 (line in Coconut source)
        if _coconut.bool():  #329 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_4)  #329 (line in Coconut source)
            _coconut_case_a_0 = _coconut_case_item_1  #329 (line in Coconut source)
            _coconut_case_b_0 = b  #329 (line in Coconut source)
            if isFloating(_coconut_case_a_0.streamType):  #329 (line in Coconut source)
                return _floating2(_C.Pow, _coconut_case_a_0, _coconut_case_b_0)  #329 (line in Coconut source)
        _coconut_case_item_2 = b  #330 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Stream, _coconut.typing.cast(Stream, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #330 (line in Coconut source)
        if _coconut.bool():  #330 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_5)  #330 (line in Coconut source)
            _coconut_case_a_1 = a  #330 (line in Coconut source)
            _coconut_case_b_1 = _coconut_case_item_2  #330 (line in Coconut source)
            if isFloating(_coconut_case_b_1.streamType):  #330 (line in Coconut source)
                return _floating2(_C.Pow, _coconut_case_a_1, _coconut_case_b_1)  #330 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Stream, _coconut.typing.cast(Stream, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #331 (line in Coconut source)
        if _coconut.is_instance(a, _coconut_case_instance_6):  #331 (line in Coconut source)
            _coconut_case_a_2 = a  #331 (line in Coconut source)
            return _int_power(_coconut_case_a_2, _constant_of(_coconut_case_a_2), b)  #331 (line in Coconut source)
        _coconut_where_typed_0 = b.streamType(a) if type(a) is int else a  #333 (line in Coconut source)


        return _int_power(constant(_coconut_where_typed_0), _coconut_where_typed_0, b)  #332 (line in Coconut source)

else:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    @_coconut_match_params('0 a, b', {"a": 'T.Any', "b": 'T.Any', "return": 'Stream[T.Any]'})  #326 (line in Coconut source)
    def _power(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #326 (line in Coconut source)
        """(**) for numbers with a fraction, and (^) for others."""  #326 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #326 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #326 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #326 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #326 (line in Coconut source)
        if not _coconut_match_check_3:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #329 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #329 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_14, Stream):  #329 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_14  #329 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_15  #329 (line in Coconut source)
                    if not _coconut_match_kwargs:  #329 (line in Coconut source)
                        _coconut_match_check_3 = True  #329 (line in Coconut source)
            if _coconut_match_check_3:  #329 (line in Coconut source)
                a = _coconut_match_set_name_a  #329 (line in Coconut source)
                b = _coconut_match_set_name_b  #329 (line in Coconut source)
                if isFloating(a.streamType):  #329 (line in Coconut source)

                    return _coconut_tail_call_of(_floating2)(_C.Pow, a, b)  #329 (line in Coconut source)
                else:  #329 (line in Coconut source)
                    _coconut_match_check_3 = False  #329 (line in Coconut source)

        if not _coconut_match_check_3:  #330 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #330 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #330 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #330 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_16  #330 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_17, Stream):  #330 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_17  #330 (line in Coconut source)
                    if not _coconut_match_kwargs:  #330 (line in Coconut source)
                        _coconut_match_check_3 = True  #330 (line in Coconut source)
            if _coconut_match_check_3:  #330 (line in Coconut source)
                a = _coconut_match_set_name_a  #330 (line in Coconut source)
                b = _coconut_match_set_name_b  #330 (line in Coconut source)
                if isFloating(b.streamType):  #330 (line in Coconut source)

                    return _coconut_tail_call_of(_floating2)(_C.Pow, a, b)  #330 (line in Coconut source)
                else:  #330 (line in Coconut source)
                    _coconut_match_check_3 = False  #330 (line in Coconut source)

        if not _coconut_match_check_3:  #331 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #331 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #331 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #331 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #331 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_18, Stream):  #331 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_18  #331 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_19  #331 (line in Coconut source)
                    if not _coconut_match_kwargs:  #331 (line in Coconut source)
                        _coconut_match_check_3 = True  #331 (line in Coconut source)
            if _coconut_match_check_3:  #331 (line in Coconut source)
                a = _coconut_match_set_name_a  #331 (line in Coconut source)
                b = _coconut_match_set_name_b  #331 (line in Coconut source)

                return _coconut_tail_call_of(_int_power)(a, _constant_of(a), b)  #331 (line in Coconut source)

        if not _coconut_match_check_3:  #332 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #332 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #332 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #332 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #332 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_20  #332 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_21  #332 (line in Coconut source)
                if not _coconut_match_kwargs:  #332 (line in Coconut source)
                    _coconut_match_check_3 = True  #332 (line in Coconut source)
            if _coconut_match_check_3:  #332 (line in Coconut source)
                a = _coconut_match_set_name_a  #332 (line in Coconut source)
                b = _coconut_match_set_name_b  #332 (line in Coconut source)

                _coconut_where_typed_0 = b.streamType(a) if type(a) is int else a  #333 (line in Coconut source)


                return _coconut_tail_call_of(_int_power)(constant(_coconut_where_typed_0), _coconut_where_typed_0, b)  #332 (line in Coconut source)


        if _coconut_match_check_3 is False:  #326 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _power', _coconut_match_args, _coconut_match_kwargs)  #326 (line in Coconut source)




if TYPE_CHECKING:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    def _int_power(x: Stream[T.Any], value: T.Any, n: T.Any) -> Stream[T.Any]:  #336 (line in Coconut source)

        if _coconut.isinstance(n, int):  #338 (line in Coconut source)
            _coconut_case_n_0 = n  #339 (line in Coconut source)
            return (reduce((_coconut.operator.mul), [x,] * _coconut_case_n_0, asStream(x.streamType, 1)) if value is None  #339 (line in Coconut source)
                else Stream(x.streamType, Const(x.streamType(value**_coconut_case_n_0))))  #340 (line in Coconut source)
        _coconut_case_value_0 = value  #342 (line in Coconut source)
        _coconut_case_n_1 = n  #342 (line in Coconut source)
        if _constant_of(_coconut_case_n_1) is not None:  #342 (line in Coconut source)
            return (_int_power(x, _coconut_case_value_0, int(_constant_of(_coconut_case_n_1))))  #343 (line in Coconut source)
        if value == 0:  #345 (line in Coconut source)
            _coconut_case_n_2 = _coconut_sentinel  #345 (line in Coconut source)
            return mux(_coconut_case_n_2 == 0, asStream(x.streamType, 1), 0)  #345 (line in Coconut source)
        if value == 1:  #346 (line in Coconut source)
            return x  #346 (line in Coconut source)
        if value == 2:  #347 (line in Coconut source)
            _coconut_case_n_3 = _coconut_sentinel  #347 (line in Coconut source)
            return asStream(x.streamType, 1) << _coconut_case_n_3  #347 (line in Coconut source)
        return badUsage(  #348 (line in Coconut source)
            "in **: in x ** y, either x must be the constant 2, or y must be a constant, unless "  #349 (line in Coconut source)
            + "they're streams of numbers with fractions.")  #350 (line in Coconut source)


# Bits:


else:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    @_coconut_match_params('0 x, value, n', {"x": 'Stream[T.Any]', "value": 'T.Any', "n": 'T.Any', "return": 'Stream[T.Any]'})  #336 (line in Coconut source)
    def _int_power(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)

        while True:  #336 (line in Coconut source)
            _coconut_match_check_4 = False  # type: _coconut.bool  #336 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #336 (line in Coconut source)
            if not _coconut_match_check_4:  #338 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #338 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #338 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #338 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #338 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #338 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_23  #338 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_24, int):  #338 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_24  #338 (line in Coconut source)
                        if not _coconut_match_kwargs:  #338 (line in Coconut source)
                            _coconut_match_check_4 = True  #338 (line in Coconut source)
                if _coconut_match_check_4:  #338 (line in Coconut source)
                    x = _coconut_match_set_name_x  #338 (line in Coconut source)
                    value = _coconut_match_set_name_value  #338 (line in Coconut source)
                    n = _coconut_match_set_name_n  #338 (line in Coconut source)

                    return (reduce((_coconut.operator.mul), [x,] * n, asStream(x.streamType, 1)) if value is None  #339 (line in Coconut source)
                        else Stream(x.streamType, Const(x.streamType(value**n))))  #340 (line in Coconut source)

            if not _coconut_match_check_4:  #342 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #342 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #342 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #342 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #342 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #342 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #342 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_26  #342 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_27  #342 (line in Coconut source)
                    if not _coconut_match_kwargs:  #342 (line in Coconut source)
                        _coconut_match_check_4 = True  #342 (line in Coconut source)
                if _coconut_match_check_4:  #342 (line in Coconut source)
                    x = _coconut_match_set_name_x  #342 (line in Coconut source)
                    value = _coconut_match_set_name_value  #342 (line in Coconut source)
                    n = _coconut_match_set_name_n  #342 (line in Coconut source)
                    if _constant_of(n) is not None:  #342 (line in Coconut source)

                        try:  #343 (line in Coconut source)
                            _coconut_tre_check_0 = _int_power is _coconut_recursive_func_1  #343 (line in Coconut source)
                        except _coconut.NameError:  #343 (line in Coconut source)
                            _coconut_tre_check_0 = False  #343 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #343 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #342 (line in Coconut source)
                                x, value, int(_constant_of(n)),), {}  #343 (line in Coconut source)
                            continue  #342 (line in Coconut source)
                        else:  #343 (line in Coconut source)
                            return _coconut_tail_call_of(_int_power)(x, value, int(_constant_of(n)))  #343 (line in Coconut source)

                    else:  #342 (line in Coconut source)
                        _coconut_match_check_4 = False  #342 (line in Coconut source)

            if not _coconut_match_check_4:  #345 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #345 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                    if _coconut_match_args[1] == 0:  #345 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #345 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #345 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_28  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_4 = True  #345 (line in Coconut source)
                if _coconut_match_check_4:  #345 (line in Coconut source)
                    x = _coconut_match_set_name_x  #345 (line in Coconut source)
                    n = _coconut_match_set_name_n  #345 (line in Coconut source)

                    return _coconut_tail_call_of(mux)(n == 0, asStream(x.streamType, 1), 0)  #345 (line in Coconut source)

            if not _coconut_match_check_4:  #346 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #346 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #346 (line in Coconut source)
                    if _coconut_match_args[1] == 1:  #346 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #346 (line in Coconut source)
                        if not _coconut_match_kwargs:  #346 (line in Coconut source)
                            _coconut_match_check_4 = True  #346 (line in Coconut source)
                if _coconut_match_check_4:  #346 (line in Coconut source)
                    x = _coconut_match_set_name_x  #346 (line in Coconut source)

                    return x  #346 (line in Coconut source)

            if not _coconut_match_check_4:  #347 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #347 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                    if _coconut_match_args[1] == 2:  #347 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #347 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #347 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_29  #347 (line in Coconut source)
                        if not _coconut_match_kwargs:  #347 (line in Coconut source)
                            _coconut_match_check_4 = True  #347 (line in Coconut source)
                if _coconut_match_check_4:  #347 (line in Coconut source)
                    x = _coconut_match_set_name_x  #347 (line in Coconut source)
                    n = _coconut_match_set_name_n  #347 (line in Coconut source)

                    return asStream(x.streamType, 1) << n  #347 (line in Coconut source)

            if not _coconut_match_check_4:  #348 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #348 (line in Coconut source)
                if _coconut_match_args_len == 3:  #348 (line in Coconut source)
                    if not _coconut_match_kwargs:  #348 (line in Coconut source)
                        _coconut_match_check_4 = True  #348 (line in Coconut source)
                if _coconut_match_check_4:  #348 (line in Coconut source)

                    return _coconut_tail_call_of(badUsage)(  #348 (line in Coconut source)
                        "in **: in x ** y, either x must be the constant 2, or y must be a constant, unless "  #349 (line in Coconut source)
                        + "they're streams of numbers with fractions.")  #350 (line in Coconut source)






            if _coconut_match_check_4 is False:  #336 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _int_power', _coconut_match_args, _coconut_match_kwargs)  #336 (line in Coconut source)
            return None  #336 (line in Coconut source)

    _coconut_recursive_func_1 = _int_power  #336 (line in Coconut source)



def _bits(op: T.Any, a: T.Any, b: T.Any) -> Stream[T.Any]:  #357 (line in Coconut source)
    _coconut_where_x_5, _coconut_where_y_5 = _together(a, b)  #359 (line in Coconut source)
    _coconut_where_tp_7 = _check((lambda tp: tp is bool or isIntegral(tp)), "working on bits", _coconut_where_x_5)  #360 (line in Coconut source)


    return Stream(_coconut_where_tp_7, Op2(op(_coconut_where_tp_7), _coconut_where_x_5, _coconut_where_y_5))  #358 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bits)  #357 (line in Coconut source)


def _shift(op: T.Any, a: T.Any, b: T.Any) -> Stream[T.Any]:  #363 (line in Coconut source)
    _coconut_where_x_6 = a if (_coconut.isinstance)(a, Stream) else constant(a)  #365 (line in Coconut source)
    _coconut_where_tp_8 = _check(isIntegral, "shifting", _coconut_where_x_6)  #366 (line in Coconut source)
    _coconut_where_n_0 = (  #367 (line in Coconut source)
        b  #368 (line in Coconut source)
        if (_coconut.isinstance)(b, Stream)  #369 (line in Coconut source)
        else asStream(_coconut_where_tp_8, b)  #370 (line in Coconut source)
        if type(b) is int  #371 (line in Coconut source)
        else constant(b))  #372 (line in Coconut source)
    _coconut_where___0 = _check(isIntegral, "a number of bits", _coconut_where_n_0)  # NOQA (checked)  #374 (line in Coconut source)


    return Stream(_coconut_where_tp_8, Op2(op(_coconut_where_tp_8, _coconut_where_n_0.streamType), _coconut_where_x_6, _coconut_where_n_0))  #364 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shift)  #363 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #377 (line in Coconut source)

@_coconut_tco  #380 (line in Coconut source)
def ceiling(x: Stream[_coconut_typevar_A_2]) -> Stream[_coconut_typevar_A_2]:  #377 (line in Coconut source)
    """
    ceiling :: (Typed a, RealFrac a) => Stream a -> Stream a
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(x.__ceil__)()  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ceiling)  #377 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #384 (line in Coconut source)

@_coconut_tco  #387 (line in Coconut source)
def floor(x: Stream[_coconut_typevar_A_3]) -> Stream[_coconut_typevar_A_3]:  #384 (line in Coconut source)
    """
    floor :: (Typed a, RealFrac a) => Stream a -> Stream a
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(x.__floor__)()  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floor)  #384 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #391 (line in Coconut source)

def complement(x: Stream[_coconut_typevar_A_4]) -> Stream[_coconut_typevar_A_4]:  #391 (line in Coconut source)
    """
    complement :: Stream a -> Stream a
    -- also ~x
    """  #395 (line in Coconut source)
    _coconut_where_tp_9 = x.streamType if x.streamType is bool else _check(isIntegral, "~", x)  #401 (line in Coconut source)


    # Comparisons, and bools:


    return (  #396 (line in Coconut source)
        T.cast(Stream[_coconut_typevar_A_4], not_(x))  #397 (line in Coconut source)
        if x.streamType is bool  #398 (line in Coconut source)
        else Stream(_coconut_where_tp_9, Op1(_C.BwNot(_coconut_where_tp_9), x)))  #399 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(complement)  #391 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def _compared(  #407 (line in Coconut source)
    op: T.Any,  #408 (line in Coconut source)
    known: _coconut.typing.Callable[[T.Any, T.Any], bool],  #409 (line in Coconut source)
    a: T.Any,  #410 (line in Coconut source)
    b: T.Any  #411 (line in Coconut source)
    ) -> Stream[bool]:  #412 (line in Coconut source)
    x, y = _together(a, b)  #413 (line in Coconut source)
    tp = x.streamType  #414 (line in Coconut source)
    if isArray(tp) or isStruct(tp) or (tp is bool and op not in (_C.Eq, _C.Ne)):  #415 (line in Coconut source)
        badUsage(f"streams of {showPython(tp)} can't be compared like this")  #416 (line in Coconut source)
    return _coconut_tail_call_of(_op2)(bool, op(tp), x, y, known)  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compared)  #407 (line in Coconut source)


true: Stream[bool] = Stream(bool, Const(True))  #420 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #420 (line in Coconut source)
false: Stream[bool] = Stream(bool, Const(False))  #421 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #421 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def _coconut_op_U26_U26(a: T.Any, b: T.Any) -> Stream[bool]:  #424 (line in Coconut source)
    return _coconut_tail_call_of(and_)(a, b)  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U26)  #424 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def _coconut_op_U7c_U7c(a: T.Any, b: T.Any) -> Stream[bool]:  #427 (line in Coconut source)
    return _coconut_tail_call_of(or_)(a, b)  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c)  #427 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(a: T.Any, b: T.Any) -> Stream[bool]:  #430 (line in Coconut source)
    return _coconut_tail_call_of(or_)(not_(a), b)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #430 (line in Coconut source)


def and_(a: T.Any, b: T.Any) -> Stream[bool]:  #433 (line in Coconut source)
    """
    (&&) :: Stream Bool -> Stream Bool -> Stream Bool
    """  #436 (line in Coconut source)
    _coconut_where_x_7, _coconut_where_y_6 = asStream(bool, a), asStream(bool, b)  #443 (line in Coconut source)
    _coconut_where_p_4, _coconut_where_q_4 = _constant_of(_coconut_where_x_7), _constant_of(_coconut_where_y_6)  #444 (line in Coconut source)


    return (  #437 (line in Coconut source)
        false if _coconut_where_p_4 is False or _coconut_where_q_4 is False  #438 (line in Coconut source)
        else _coconut_where_y_6 if _coconut_where_p_4 else _coconut_where_x_7 if  #439 (line in Coconut source)
        _coconut_where_q_4 else Stream(bool, Op2(_C.And(), _coconut_where_x_7, _coconut_where_y_6)))  #441 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #433 (line in Coconut source)


def or_(a: T.Any, b: T.Any) -> Stream[bool]:  #447 (line in Coconut source)
    """
    (||) :: Stream Bool -> Stream Bool -> Stream Bool
    """  #450 (line in Coconut source)
    _coconut_where_x_8, _coconut_where_y_7 = asStream(bool, a), asStream(bool, b)  #457 (line in Coconut source)
    _coconut_where_p_5, _coconut_where_q_5 = _constant_of(_coconut_where_x_8), _constant_of(_coconut_where_y_7)  #458 (line in Coconut source)


    return (  #451 (line in Coconut source)
        true if _coconut_where_p_5 or _coconut_where_q_5 else _coconut_where_y_7 if _coconut_where_p_5 is False else _coconut_where_x_8 if  #452 (line in Coconut source)
        _coconut_where_q_5 is False  #454 (line in Coconut source)
        else Stream(bool, Op2(_C.Or(), _coconut_where_x_8, _coconut_where_y_7)))  #455 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #447 (line in Coconut source)


@_coconut_tco  #461 (line in Coconut source)
def not_(a: T.Any) -> Stream[bool]:  #461 (line in Coconut source)
    return _coconut_tail_call_of(_op1)(_C.Not(), asStream(bool, a), (_coconut.operator.not_))  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(not_)  #461 (line in Coconut source)


@_coconut_tco  #464 (line in Coconut source)
def xor(a: T.Any, b: T.Any) -> Stream[bool]:  #464 (line in Coconut source)
    """
    xor :: Stream Bool -> Stream Bool -> Stream Bool
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U7c_U7c))(((_coconut_op_U26_U26)(not_(a), b)), ((_coconut_op_U26_U26)(a, not_(b))))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xor)  #464 (line in Coconut source)


def mux(cond: T.Any, whenTrue: T.Any, whenFalse: T.Any) -> Stream[T.Any]:  #471 (line in Coconut source)
    """
    mux :: Stream Bool -> Stream a -> Stream a -> Stream a
    -- Haskell's if on streams
    """  #475 (line in Coconut source)
    _coconut_where_test_0 = asStream(bool, cond)  #481 (line in Coconut source)
    _coconut_where_known_0 = _constant_of(_coconut_where_test_0)  #482 (line in Coconut source)
    _coconut_where_x_9, _coconut_where_y_8 = _together(whenTrue, whenFalse)  #483 (line in Coconut source)


    return (  #476 (line in Coconut source)
        Stream(_coconut_where_x_9.streamType, Op3(_C.Mux(_coconut_where_x_9.streamType), _coconut_where_test_0, _coconut_where_x_9, _coconut_where_y_8)) if _coconut_where_known_0 is None  #477 (line in Coconut source)
        else _coconut_where_x_9 if _coconut_where_known_0 else _coconut_where_y_8)  #478 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mux)  #471 (line in Coconut source)


ifThenElse = mux  #486 (line in Coconut source)


# Time:


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #492 (line in Coconut source)

@_coconut_tco  #495 (line in Coconut source)
def append(buffer: _coconut.typing.Iterable[_coconut_typevar_A_5], rest: _coconut.typing.Union[Stream[_coconut_typevar_A_5], (_coconut.typing.Callable[[], Stream[_coconut_typevar_A_5]])]) -> Stream[_coconut_typevar_A_5]:  #492 (line in Coconut source)
    """
    (++) :: [a] -> Stream a -> Stream a
    """  #495 (line in Coconut source)
    return _coconut_tail_call_of(_appended)(tuple(buffer), rest)  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #492 (line in Coconut source)


if TYPE_CHECKING:  #499 (line in Coconut source)
    @_coconut_tco  #499 (line in Coconut source)
    def _appended(buffer: _coconut.typing.Sequence[T.Any], rest: T.Any) -> Stream[T.Any]:  #499 (line in Coconut source)

        _coconut_case_item_3 = buffer  #501 (line in Coconut source)
        if _coconut.bool():  #501 (line in Coconut source)
            return badUsage("a stream needs something to start with")  #501 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Stream, _coconut.typing.cast(Stream, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #502 (line in Coconut source)
        if _coconut.is_instance(rest, _coconut_case_instance_7):  #503 (line in Coconut source)
            _coconut_case_rest_0 = rest  #503 (line in Coconut source)
            _coconut_where_tp_10 = _coconut_case_rest_0.streamType  #505 (line in Coconut source)
            return (Stream(_coconut_where_tp_10, Append(tuple(_coconut.map(_coconut_partial(conformed, _coconut_where_tp_10), buffer)), lambda: _coconut_case_rest_0)))  #503 (line in Coconut source)

        _coconut_where_tp_11 = typeOf(buffer[0])  #510 (line in Coconut source)


        return Stream(_coconut_where_tp_11, Append(  #506 (line in Coconut source)
            tuple(_coconut.map(_coconut_partial(conformed, _coconut_where_tp_11), buffer)),  #507 (line in Coconut source)
            memoize()(lambda: asStream(_coconut_where_tp_11, rest()))))  #508 (line in Coconut source)

else:  #499 (line in Coconut source)
    @_coconut_tco  #499 (line in Coconut source)
    @_coconut_match_params('0 buffer, rest', {"buffer": '_coconut.typing.Sequence[T.Any]', "rest": 'T.Any', "return": 'Stream[T.Any]'})  #499 (line in Coconut source)
    def _appended(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #499 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #499 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #499 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #499 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #499 (line in Coconut source)
        if not _coconut_match_check_5:  #501 (line in Coconut source)
            if _coconut_match_args_len == 2:  #501 (line in Coconut source)
                if _coconut_match_args[0] == ():  #501 (line in Coconut source)
                    if not _coconut_match_kwargs:  #501 (line in Coconut source)
                        _coconut_match_check_5 = True  #501 (line in Coconut source)
            if _coconut_match_check_5:  #501 (line in Coconut source)

                return _coconut_tail_call_of(badUsage)("a stream needs something to start with")  #501 (line in Coconut source)

        if not _coconut_match_check_5:  #502 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #502 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("buffer" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #502 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("buffer")  #502 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #502 (line in Coconut source)
                _coconut_match_set_name_buffer = _coconut_match_temp_30  #502 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_31, Stream):  #502 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_31  #502 (line in Coconut source)
                    if not _coconut_match_kwargs:  #502 (line in Coconut source)
                        _coconut_match_check_5 = True  #502 (line in Coconut source)
            if _coconut_match_check_5:  #502 (line in Coconut source)
                buffer = _coconut_match_set_name_buffer  #502 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #502 (line in Coconut source)

                _coconut_where_tp_10 = rest.streamType  #505 (line in Coconut source)
                return (Stream(_coconut_where_tp_10, Append(tuple(_coconut.map(_coconut_partial(conformed, _coconut_where_tp_10), buffer)), lambda: rest)))  #503 (line in Coconut source)


        if not _coconut_match_check_5:  #506 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #506 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("buffer" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #506 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("buffer")  #506 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #506 (line in Coconut source)
                _coconut_match_set_name_buffer = _coconut_match_temp_32  #506 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_33  #506 (line in Coconut source)
                if not _coconut_match_kwargs:  #506 (line in Coconut source)
                    _coconut_match_check_5 = True  #506 (line in Coconut source)
            if _coconut_match_check_5:  #506 (line in Coconut source)
                buffer = _coconut_match_set_name_buffer  #506 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #506 (line in Coconut source)

                _coconut_where_tp_11 = typeOf(buffer[0])  #510 (line in Coconut source)


                return Stream(_coconut_where_tp_11, Append(  #506 (line in Coconut source)
                    tuple(_coconut.map(_coconut_partial(conformed, _coconut_where_tp_11), buffer)),  #507 (line in Coconut source)
                    memoize()(lambda: asStream(_coconut_where_tp_11, rest()))))  #508 (line in Coconut source)


        if _coconut_match_check_5 is False:  #499 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _appended', _coconut_match_args, _coconut_match_kwargs)  #499 (line in Coconut source)




@_coconut_tco  #513 (line in Coconut source)
def _coconut_op_U2b_U2b(buffer: _coconut.typing.Iterable[T.Any], rest: T.Any) -> Stream[T.Any]:  #513 (line in Coconut source)
    return _coconut_tail_call_of(append)(buffer, rest)  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U2b)  #513 (line in Coconut source)


if TYPE_CHECKING:  #516 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #516 (line in Coconut source)
    @_coconut_tco  #516 (line in Coconut source)
    def drop(n: int, xs: Stream[_coconut_typevar_A_6]) -> Stream[_coconut_typevar_A_6]:  #516 (line in Coconut source)
        """
    drop :: Int -> Stream a -> Stream a
    -- a stream from some steps later on, which only works if it starts with values that
    --  are known for as long, or is made from streams that do
    """  #516 (line in Coconut source)

        if n == 0:  #523 (line in Coconut source)
            return xs  #523 (line in Coconut source)
        return _dropped(n, xs, xs.streamNode)  #524 (line in Coconut source)


else:  #516 (line in Coconut source)
    @_coconut_tco  #516 (line in Coconut source)
    @_coconut_match_params('0 n, xs', {"n": 'int'})  #516 (line in Coconut source)
    def drop(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #516 (line in Coconut source)
        """
    drop :: Int -> Stream a -> Stream a
    -- a stream from some steps later on, which only works if it starts with values that
    --  are known for as long, or is made from streams that do
    """  #516 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #516 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #516 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #516 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #516 (line in Coconut source)
        if not _coconut_match_check_6:  #523 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #523 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #523 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #523 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #523 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_34  #523 (line in Coconut source)
                    if not _coconut_match_kwargs:  #523 (line in Coconut source)
                        _coconut_match_check_6 = True  #523 (line in Coconut source)
            if _coconut_match_check_6:  #523 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #523 (line in Coconut source)

                return xs  #523 (line in Coconut source)

        if not _coconut_match_check_6:  #524 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #524 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #524 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #524 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #524 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_35  #524 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_36  #524 (line in Coconut source)
                if not _coconut_match_kwargs:  #524 (line in Coconut source)
                    _coconut_match_check_6 = True  #524 (line in Coconut source)
            if _coconut_match_check_6:  #524 (line in Coconut source)
                n = _coconut_match_set_name_n  #524 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #524 (line in Coconut source)

                return _coconut_tail_call_of(_dropped)(n, xs, xs.streamNode)  #524 (line in Coconut source)



        if _coconut_match_check_6 is False:  #516 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def drop[A]', _coconut_match_args, _coconut_match_kwargs)  #516 (line in Coconut source)




if TYPE_CHECKING:  #527 (line in Coconut source)
    def _dropped(n: int, xs: Stream[T.Any], node: T.Any) -> Stream[T.Any]:  #527 (line in Coconut source)

        if _coconut.isinstance(node, Const):  #529 (line in Coconut source)
            return xs  #529 (line in Coconut source)
        if _coconut.isinstance(node, Drop):  #530 (line in Coconut source)
            m = node.amount  #530 (line in Coconut source)
            stream = node.stream  #530 (line in Coconut source)
            return Stream(xs.streamType, Drop(n + m, stream))  #530 (line in Coconut source)
        if _coconut.isinstance(node, Op1):  #531 (line in Coconut source)
            _coconut_case_op_0 = node.op  #531 (line in Coconut source)
            _coconut_case_x_3 = node.x  #531 (line in Coconut source)
            return Stream(xs.streamType, Op1(_coconut_case_op_0, drop(n, _coconut_case_x_3)))  #531 (line in Coconut source)
        if _coconut.isinstance(node, Op2):  #532 (line in Coconut source)
            _coconut_case_op_1 = node.op  #532 (line in Coconut source)
            _coconut_case_x_4 = node.x  #532 (line in Coconut source)
            _coconut_case_y_1 = node.y  #532 (line in Coconut source)
            return Stream(xs.streamType, Op2(_coconut_case_op_1, drop(n, _coconut_case_x_4), drop(n, _coconut_case_y_1)))  #532 (line in Coconut source)
        if _coconut.isinstance(node, Op3):  #533 (line in Coconut source)
            _coconut_case_op_2 = node.op  #533 (line in Coconut source)
            _coconut_case_x_5 = node.x  #533 (line in Coconut source)
            _coconut_case_y_2 = node.y  #533 (line in Coconut source)
            z = node.z  #533 (line in Coconut source)
            return (Stream(xs.streamType, Op3(_coconut_case_op_2, drop(n, _coconut_case_x_5), drop(n, _coconut_case_y_2), drop(n, z))))  #534 (line in Coconut source)
        return Stream(xs.streamType, Drop(n, xs))  #536 (line in Coconut source)


# Streams from nothing:


else:  #527 (line in Coconut source)
    @_coconut_match_params('3 n, xs, node', {"n": 'int', "xs": 'Stream[T.Any]', "node": 'T.Any', "return": 'Stream[T.Any]'})  #527 (line in Coconut source)
    def _dropped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #527 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #527 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #527 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #527 (line in Coconut source)
        if not _coconut_match_check_7:  #529 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("xs" not in _coconut_match_kwargs):  #529 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[1]  #529 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[2], Const):  #529 (line in Coconut source)
                    if not _coconut_match_kwargs:  #529 (line in Coconut source)
                        _coconut_match_check_7 = True  #529 (line in Coconut source)
            if _coconut_match_check_7:  #529 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #529 (line in Coconut source)

                return xs  #529 (line in Coconut source)

        if not _coconut_match_check_7:  #530 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs) and ("xs" not in _coconut_match_kwargs):  #530 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #530 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[1]  #530 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2]  #530 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Drop):  #530 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Drop and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, Drop, 'Drop', 2)  #530 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #530 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_38[0]  #530 (line in Coconut source)
                        _coconut_match_set_name_stream = _coconut_match_temp_38[1]  #530 (line in Coconut source)
                        if not _coconut_match_kwargs:  #530 (line in Coconut source)
                            _coconut_match_check_7 = True  #530 (line in Coconut source)
            if _coconut_match_check_7:  #530 (line in Coconut source)
                n = _coconut_match_set_name_n  #530 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #530 (line in Coconut source)
                m = _coconut_match_set_name_m  #530 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #530 (line in Coconut source)

                return Stream(xs.streamType, Drop(n + m, stream))  #530 (line in Coconut source)

        if not _coconut_match_check_7:  #531 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs) and ("xs" not in _coconut_match_kwargs):  #531 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #531 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[1]  #531 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2]  #531 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Op1):  #531 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is Op1 and _coconut.len(_coconut_match_temp_39) == 2 else _coconut_match_data_fields(_coconut_match_temp_39, Op1, 'Op1', 2)  #531 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #531 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_40[0]  #531 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_40[1]  #531 (line in Coconut source)
                        if not _coconut_match_kwargs:  #531 (line in Coconut source)
                            _coconut_match_check_7 = True  #531 (line in Coconut source)
            if _coconut_match_check_7:  #531 (line in Coconut source)
                n = _coconut_match_set_name_n  #531 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #531 (line in Coconut source)
                op = _coconut_match_set_name_op  #531 (line in Coconut source)
                x = _coconut_match_set_name_x  #531 (line in Coconut source)

                return Stream(xs.streamType, Op1(op, drop(n, x)))  #531 (line in Coconut source)

        if not _coconut_match_check_7:  #532 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs) and ("xs" not in _coconut_match_kwargs):  #532 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #532 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[1]  #532 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2]  #532 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Op2):  #532 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Op2 and _coconut.len(_coconut_match_temp_41) == 3 else _coconut_match_data_fields(_coconut_match_temp_41, Op2, 'Op2', 3)  #532 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #532 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_42[0]  #532 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_42[1]  #532 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_42[2]  #532 (line in Coconut source)
                        if not _coconut_match_kwargs:  #532 (line in Coconut source)
                            _coconut_match_check_7 = True  #532 (line in Coconut source)
            if _coconut_match_check_7:  #532 (line in Coconut source)
                n = _coconut_match_set_name_n  #532 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #532 (line in Coconut source)
                op = _coconut_match_set_name_op  #532 (line in Coconut source)
                x = _coconut_match_set_name_x  #532 (line in Coconut source)
                y = _coconut_match_set_name_y  #532 (line in Coconut source)

                return Stream(xs.streamType, Op2(op, drop(n, x), drop(n, y)))  #532 (line in Coconut source)

        if not _coconut_match_check_7:  #533 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs) and ("xs" not in _coconut_match_kwargs):  #533 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #533 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[1]  #533 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2]  #533 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Op3):  #533 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Op3 and _coconut.len(_coconut_match_temp_43) == 4 else _coconut_match_data_fields(_coconut_match_temp_43, Op3, 'Op3', 4)  #533 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #533 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_44[0]  #533 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_44[1]  #533 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_44[2]  #533 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_44[3]  #533 (line in Coconut source)
                        if not _coconut_match_kwargs:  #533 (line in Coconut source)
                            _coconut_match_check_7 = True  #533 (line in Coconut source)
            if _coconut_match_check_7:  #533 (line in Coconut source)
                n = _coconut_match_set_name_n  #533 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #533 (line in Coconut source)
                op = _coconut_match_set_name_op  #533 (line in Coconut source)
                x = _coconut_match_set_name_x  #533 (line in Coconut source)
                y = _coconut_match_set_name_y  #533 (line in Coconut source)
                z = _coconut_match_set_name_z  #533 (line in Coconut source)

                return (Stream(xs.streamType, Op3(op, drop(n, x), drop(n, y), drop(n, z))))  #534 (line in Coconut source)

        if not _coconut_match_check_7:  #536 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs) and ("xs" not in _coconut_match_kwargs):  #536 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #536 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[1]  #536 (line in Coconut source)
                if not _coconut_match_kwargs:  #536 (line in Coconut source)
                    _coconut_match_check_7 = True  #536 (line in Coconut source)
            if _coconut_match_check_7:  #536 (line in Coconut source)
                n = _coconut_match_set_name_n  #536 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #536 (line in Coconut source)

                return Stream(xs.streamType, Drop(n, xs))  #536 (line in Coconut source)






        if _coconut_match_check_7 is False:  #527 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dropped', _coconut_match_args, _coconut_match_kwargs)  #527 (line in Coconut source)




_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #542 (line in Coconut source)

def constant(x: _coconut_typevar_A_7) -> Stream[_coconut_typevar_A_7]:  #542 (line in Coconut source)
    """
    constant :: Typed a => a -> Stream a
    """  #545 (line in Coconut source)
    _coconut_where_tp_12 = typeOf(x)  #547 (line in Coconut source)


    return Stream(_coconut_where_tp_12, Const(conformed(_coconut_where_tp_12, x)))  #546 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(constant)  #542 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def constB(x: bool) -> Stream[bool]:  #550 (line in Coconut source)
    return _coconut_tail_call_of(asStream)(bool, x)  #550 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(constB)  #550 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def constW8(x: int) -> Stream[Word8]:  #551 (line in Coconut source)
    return _coconut_tail_call_of(asStream)(Word8, x)  #551 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(constW8)  #551 (line in Coconut source)


@_coconut_tco  #552 (line in Coconut source)
def constW16(x: int) -> Stream[Word16]:  #552 (line in Coconut source)
    return _coconut_tail_call_of(asStream)(Word16, x)  #552 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(constW16)  #552 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def constW32(x: int) -> Stream[Word32]:  #553 (line in Coconut source)
    return _coconut_tail_call_of(asStream)(Word32, x)  #553 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(constW32)  #553 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def constW64(x: int) -> Stream[Word64]:  #554 (line in Coconut source)
    return _coconut_tail_call_of(asStream)(Word64, x)  #554 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(constW64)  #554 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def constI8(x: int) -> Stream[Int8]:  #555 (line in Coconut source)
    return _coconut_tail_call_of(asStream)(Int8, x)  #555 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(constI8)  #555 (line in Coconut source)


@_coconut_tco  #556 (line in Coconut source)
def constI16(x: int) -> Stream[Int16]:  #556 (line in Coconut source)
    return _coconut_tail_call_of(asStream)(Int16, x)  #556 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(constI16)  #556 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def constI32(x: int) -> Stream[Int32]:  #557 (line in Coconut source)
    return _coconut_tail_call_of(asStream)(Int32, x)  #557 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(constI32)  #557 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def constI64(x: int) -> Stream[Int64]:  #558 (line in Coconut source)
    return _coconut_tail_call_of(asStream)(Int64, x)  #558 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(constI64)  #558 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def constF(x: float) -> Stream[Float]:  #559 (line in Coconut source)
    return _coconut_tail_call_of(asStream)(Float, x)  #559 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(constF)  #559 (line in Coconut source)


@_coconut_tco  #560 (line in Coconut source)
def constD(x: float) -> Stream[float]:  #560 (line in Coconut source)
    return _coconut_tail_call_of(asStream)(float, x)  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constD)  #560 (line in Coconut source)


if TYPE_CHECKING:  #563 (line in Coconut source)
    @_coconut_tco  #563 (line in Coconut source)
    def _samples(given: T.Any) -> T.Any:  #563 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #565 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #566 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #565 (line in Coconut source)
        if _coconut.is_instance(given, _coconut_case_instance_8):  #565 (line in Coconut source)
            return None  #565 (line in Coconut source)
        if _coconut.isinstance(given, Just):  #566 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(given))[0]  #566 (line in Coconut source)
            return _samples(_coconut_case_xs_0)  #566 (line in Coconut source)
        if given is None:  #567 (line in Coconut source)
            return None  #567 (line in Coconut source)
        _coconut_case_xs_1 = given  #568 (line in Coconut source)
        return reiterable(_coconut_case_xs_1)  #568 (line in Coconut source)


else:  #563 (line in Coconut source)
    @_coconut_tco  #563 (line in Coconut source)
    @_coconut_match_params('1 given', {"given": 'T.Any', "return": 'T.Any'})  #563 (line in Coconut source)
    def _samples(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #563 (line in Coconut source)

        while True:  #563 (line in Coconut source)
            _coconut_match_check_8 = False  # type: _coconut.bool  #563 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #563 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #563 (line in Coconut source)
            if not _coconut_match_check_8:  #565 (line in Coconut source)
                if _coconut_match_args_len == 1:  #565 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0]  #565 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #565 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #565 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #565 (line in Coconut source)
                            if not _coconut_match_kwargs:  #565 (line in Coconut source)
                                _coconut_match_check_8 = True  #565 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #565 (line in Coconut source)
                            _coconut_match_check_8 = None  #565 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_45, Nothing, 'Nothing', 0, ())  #565 (line in Coconut source)
                if _coconut_match_check_8:  #565 (line in Coconut source)

                    return None  #565 (line in Coconut source)

            if not _coconut_match_check_8:  #566 (line in Coconut source)
                if _coconut_match_args_len == 1:  #566 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #566 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #566 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Just, 'Just', 1)  # type: _coconut_matched_fields  #566 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #566 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_48[0]  #566 (line in Coconut source)
                            if not _coconut_match_kwargs:  #566 (line in Coconut source)
                                _coconut_match_check_8 = True  #566 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #566 (line in Coconut source)
                            _coconut_match_check_8 = None  #566 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_47, Just, 'Just', 1, ())  #566 (line in Coconut source)
                if _coconut_match_check_8:  #566 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #566 (line in Coconut source)

                    try:  #566 (line in Coconut source)
                        _coconut_tre_check_0 = _samples is _coconut_recursive_func_2  #566 (line in Coconut source)
                    except _coconut.NameError:  #566 (line in Coconut source)
                        _coconut_tre_check_0 = False  #566 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #566 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (xs,), {}  #566 (line in Coconut source)
                        continue  #566 (line in Coconut source)
                    else:  #566 (line in Coconut source)
                        return _coconut_tail_call_of(_samples)(xs)  #566 (line in Coconut source)


            if not _coconut_match_check_8:  #567 (line in Coconut source)
                if _coconut_match_args_len == 1:  #567 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #567 (line in Coconut source)
                        if not _coconut_match_kwargs:  #567 (line in Coconut source)
                            _coconut_match_check_8 = True  #567 (line in Coconut source)
                if _coconut_match_check_8:  #567 (line in Coconut source)

                    return None  #567 (line in Coconut source)

            if not _coconut_match_check_8:  #568 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #568 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #568 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_49  #568 (line in Coconut source)
                    if not _coconut_match_kwargs:  #568 (line in Coconut source)
                        _coconut_match_check_8 = True  #568 (line in Coconut source)
                if _coconut_match_check_8:  #568 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #568 (line in Coconut source)

                    return reiterable(xs)  #568 (line in Coconut source)



            if not _coconut_match_check_8:  #563 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _samples', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_0)  #563 (line in Coconut source)
            return None  #563 (line in Coconut source)

    _coconut_recursive_func_2 = _samples  #563 (line in Coconut source)



_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #571 (line in Coconut source)

def extern(  #571 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_8],  #572 (line in Coconut source)
    name: str,  #573 (line in Coconut source)
    samples: _coconut.typing.Union[Maybe[_coconut.typing.Iterable[_coconut_typevar_A_8]], _coconut.typing.Optional[_coconut.typing.Iterable[_coconut_typevar_A_8]]]=None  #574 (line in Coconut source)
    ) -> Stream[_coconut_typevar_A_8]:  #575 (line in Coconut source)
    """
    extern :: Typed a => String -> Maybe [a] -> Stream a
    -- a variable of the program that's watched, and values of it to try the
    --  specification with (which can go on forever)
    """  #580 (line in Coconut source)
    return Stream(asType(tp), Extern(name, _samples(samples)))  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extern)  #571 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #584 (line in Coconut source)
if TYPE_CHECKING:  #584 (line in Coconut source)
    Samples = _coconut.TypeAliasType("Samples", '_coconut.typing.Union[Maybe[_coconut.typing.Iterable[_coconut_typevar_A_9]], _coconut.typing.Optional[_coconut.typing.Iterable[_coconut_typevar_A_9]]]', type_params=(_coconut_typevar_A_9,))  # type: _coconut.typing.TypeAlias  #584 (line in Coconut source)
else:  #584 (line in Coconut source)
    Samples = _coconut_type_alias('Samples', '_coconut.typing.Union[Maybe[_coconut.typing.Iterable[_coconut_typevar_A_9]], _coconut.typing.Optional[_coconut.typing.Iterable[_coconut_typevar_A_9]]]', _coconut.globals(), None, None, (_coconut_typevar_A_9,))  #584 (line in Coconut source)



@_coconut_tco  #587 (line in Coconut source)
def externB(  #587 (line in Coconut source)
    name: str,  #588 (line in Coconut source)
    samples: Samples[bool]=None  #589 (line in Coconut source)
    ) -> Stream[bool]:  #590 (line in Coconut source)
    return _coconut_tail_call_of(extern)(bool, name, samples)  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(externB)  #587 (line in Coconut source)


@_coconut_tco  #593 (line in Coconut source)
def externW8(  #593 (line in Coconut source)
    name: str,  #594 (line in Coconut source)
    samples: Samples[int]=None  #595 (line in Coconut source)
    ) -> Stream[Word8]:  #596 (line in Coconut source)
    return _coconut_tail_call_of(_extern)(Word8, name, samples)  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(externW8)  #593 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def externW16(  #599 (line in Coconut source)
    name: str,  #600 (line in Coconut source)
    samples: Samples[int]=None  #601 (line in Coconut source)
    ) -> Stream[Word16]:  #602 (line in Coconut source)
    return _coconut_tail_call_of(_extern)(Word16, name, samples)  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(externW16)  #599 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def externW32(  #605 (line in Coconut source)
    name: str,  #606 (line in Coconut source)
    samples: Samples[int]=None  #607 (line in Coconut source)
    ) -> Stream[Word32]:  #608 (line in Coconut source)
    return _coconut_tail_call_of(_extern)(Word32, name, samples)  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(externW32)  #605 (line in Coconut source)


@_coconut_tco  #611 (line in Coconut source)
def externW64(  #611 (line in Coconut source)
    name: str,  #612 (line in Coconut source)
    samples: Samples[int]=None  #613 (line in Coconut source)
    ) -> Stream[Word64]:  #614 (line in Coconut source)
    return _coconut_tail_call_of(_extern)(Word64, name, samples)  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(externW64)  #611 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def externI8(  #617 (line in Coconut source)
    name: str,  #618 (line in Coconut source)
    samples: Samples[int]=None  #619 (line in Coconut source)
    ) -> Stream[Int8]:  #620 (line in Coconut source)
    return _coconut_tail_call_of(_extern)(Int8, name, samples)  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(externI8)  #617 (line in Coconut source)


@_coconut_tco  #623 (line in Coconut source)
def externI16(  #623 (line in Coconut source)
    name: str,  #624 (line in Coconut source)
    samples: Samples[int]=None  #625 (line in Coconut source)
    ) -> Stream[Int16]:  #626 (line in Coconut source)
    return _coconut_tail_call_of(_extern)(Int16, name, samples)  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(externI16)  #623 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def externI32(  #629 (line in Coconut source)
    name: str,  #630 (line in Coconut source)
    samples: Samples[int]=None  #631 (line in Coconut source)
    ) -> Stream[Int32]:  #632 (line in Coconut source)
    return _coconut_tail_call_of(_extern)(Int32, name, samples)  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(externI32)  #629 (line in Coconut source)


@_coconut_tco  #635 (line in Coconut source)
def externI64(  #635 (line in Coconut source)
    name: str,  #636 (line in Coconut source)
    samples: Samples[int]=None  #637 (line in Coconut source)
    ) -> Stream[Int64]:  #638 (line in Coconut source)
    return _coconut_tail_call_of(_extern)(Int64, name, samples)  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(externI64)  #635 (line in Coconut source)


@_coconut_tco  #641 (line in Coconut source)
def externF(  #641 (line in Coconut source)
    name: str,  #642 (line in Coconut source)
    samples: Samples[float]=None  #643 (line in Coconut source)
    ) -> Stream[Float]:  #644 (line in Coconut source)
    return _coconut_tail_call_of(_extern)(Float, name, samples)  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(externF)  #641 (line in Coconut source)


@_coconut_tco  #647 (line in Coconut source)
def externD(  #647 (line in Coconut source)
    name: str,  #648 (line in Coconut source)
    samples: Samples[float]=None  #649 (line in Coconut source)
    ) -> Stream[float]:  #650 (line in Coconut source)
    return _coconut_tail_call_of(_extern)(float, name, samples)  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(externD)  #647 (line in Coconut source)


_extern: T.Any = extern  #653 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #653 (line in Coconut source)


# Names for streams:


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #659 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #659 (line in Coconut source)

def local(x: Stream[_coconut_typevar_A_10], func: _coconut.typing.Callable[[Stream[_coconut_typevar_A_10]], Stream[_coconut_typevar_B_0]]) -> Stream[_coconut_typevar_B_0]:  #659 (line in Coconut source)
    """
    local :: Stream a -> (Stream a -> Stream b) -> Stream b
    -- what's used more than once in func's result is only worked out once
    """  #663 (line in Coconut source)
    _coconut_where_token_0 = object()  #665 (line in Coconut source)
    _coconut_where_body_0 = func(Stream(x.streamType, Var(_coconut_where_token_0)))  #666 (line in Coconut source)


    return Stream(_coconut_where_body_0.streamType, Local(x, _coconut_where_token_0, _coconut_where_body_0))  #664 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(local)  #659 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #669 (line in Coconut source)

def label(text: str, x: Stream[_coconut_typevar_A_11]) -> Stream[_coconut_typevar_A_11]:  #669 (line in Coconut source)
    """
    label :: String -> Stream a -> Stream a
    -- a comment, for what prints a specification
    """  #673 (line in Coconut source)
    return Stream(x.streamType, Label(text, x))  #674 (line in Coconut source)


# Casts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #669 (line in Coconut source)


def _holds(tp: T.Any, other: T.Any) -> bool:  #680 (line in Coconut source)
    """Whether a type of whole numbers has everything that another has."""  #681 (line in Coconut source)
    return (  #682 (line in Coconut source)
        tp.__minBound__() <= int(other.__minBound__())  #683 (line in Coconut source)
        and int(other.__maxBound__()) <= tp.__maxBound__())  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_holds)  #680 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #688 (line in Coconut source)

@_coconut_tco  #692 (line in Coconut source)
def cast(tp: TypeForm[_coconut_typevar_A_12], x: Stream[T.Any]) -> Stream[_coconut_typevar_A_12]:  #688 (line in Coconut source)
    """
    cast :: Cast a b => Stream a -> Stream b
    -- to a type that has all the numbers of the other
    """  #692 (line in Coconut source)
    return _coconut_tail_call_of(_cast)(asType(tp), x.streamType, x)  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cast)  #688 (line in Coconut source)


if TYPE_CHECKING:  #696 (line in Coconut source)
    @_coconut_tco  #696 (line in Coconut source)
    def _cast(tp: T.Any, found: T.Any, x: Stream[T.Any]) -> Stream[T.Any]:  #696 (line in Coconut source)

        _coconut_case_tp_1 = tp  #698 (line in Coconut source)
        _coconut_case_found_0 = found  #698 (line in Coconut source)
        if _coconut_case_tp_1 is _coconut_case_found_0:  #698 (line in Coconut source)
            return x  #698 (line in Coconut source)
        _coconut_case_tp_2 = tp  #699 (line in Coconut source)
        _coconut_case_found_1 = found  #699 (line in Coconut source)
        if _coconut_case_found_1 is bool and isIntegral(_coconut_case_tp_2):  #699 (line in Coconut source)
            return (mux(x, asStream(_coconut_case_tp_2, 1), 0))  #700 (line in Coconut source)
        _coconut_case_tp_3 = tp  #702 (line in Coconut source)
        _coconut_case_found_2 = found  #702 (line in Coconut source)
        if isIntegral(_coconut_case_tp_3) and isIntegral(_coconut_case_found_2) and _holds(_coconut_case_tp_3, _coconut_case_found_2):  #702 (line in Coconut source)
            return (_converted(_coconut_case_tp_3, x))  #703 (line in Coconut source)
        _coconut_case_tp_4 = _coconut_case_found_3 = _coconut_sentinel  #705 (line in Coconut source)
        return badUsage(  #705 (line in Coconut source)
            f"{showPython(_coconut_case_found_3)} can't always be turned into {showPython(_coconut_case_tp_4)}: there's unsafeCast")  #706 (line in Coconut source)


else:  #696 (line in Coconut source)
    @_coconut_tco  #696 (line in Coconut source)
    @_coconut_match_params('0 tp, found, x', {"tp": 'T.Any', "found": 'T.Any', "x": 'Stream[T.Any]', "return": 'Stream[T.Any]'})  #696 (line in Coconut source)
    def _cast(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #696 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #696 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #696 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #696 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #696 (line in Coconut source)
        if not _coconut_match_check_9:  #698 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #698 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #698 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #698 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #698 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #698 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_50  #698 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_51  #698 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_52  #698 (line in Coconut source)
                if not _coconut_match_kwargs:  #698 (line in Coconut source)
                    _coconut_match_check_9 = True  #698 (line in Coconut source)
            if _coconut_match_check_9:  #698 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #698 (line in Coconut source)
                found = _coconut_match_set_name_found  #698 (line in Coconut source)
                x = _coconut_match_set_name_x  #698 (line in Coconut source)
                if tp is found:  #698 (line in Coconut source)

                    return x  #698 (line in Coconut source)
                else:  #698 (line in Coconut source)
                    _coconut_match_check_9 = False  #698 (line in Coconut source)

        if not _coconut_match_check_9:  #699 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #699 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #699 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #699 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #699 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #699 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_53  #699 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_54  #699 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_55  #699 (line in Coconut source)
                if not _coconut_match_kwargs:  #699 (line in Coconut source)
                    _coconut_match_check_9 = True  #699 (line in Coconut source)
            if _coconut_match_check_9:  #699 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #699 (line in Coconut source)
                found = _coconut_match_set_name_found  #699 (line in Coconut source)
                x = _coconut_match_set_name_x  #699 (line in Coconut source)
                if found is bool and isIntegral(tp):  #699 (line in Coconut source)

                    return _coconut_tail_call_of(mux)(x, asStream(tp, 1), 0)  #700 (line in Coconut source)
                else:  #699 (line in Coconut source)
                    _coconut_match_check_9 = False  #699 (line in Coconut source)

        if not _coconut_match_check_9:  #702 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #702 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #702 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #702 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #702 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #702 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_56  #702 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_57  #702 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_58  #702 (line in Coconut source)
                if not _coconut_match_kwargs:  #702 (line in Coconut source)
                    _coconut_match_check_9 = True  #702 (line in Coconut source)
            if _coconut_match_check_9:  #702 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #702 (line in Coconut source)
                found = _coconut_match_set_name_found  #702 (line in Coconut source)
                x = _coconut_match_set_name_x  #702 (line in Coconut source)
                if isIntegral(tp) and isIntegral(found) and _holds(tp, found):  #702 (line in Coconut source)

                    return _coconut_tail_call_of(_converted)(tp, x)  #703 (line in Coconut source)
                else:  #702 (line in Coconut source)
                    _coconut_match_check_9 = False  #702 (line in Coconut source)

        if not _coconut_match_check_9:  #705 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #705 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs) and ("found" not in _coconut_match_kwargs):  #705 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #705 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_args[1]  #705 (line in Coconut source)
                if not _coconut_match_kwargs:  #705 (line in Coconut source)
                    _coconut_match_check_9 = True  #705 (line in Coconut source)
            if _coconut_match_check_9:  #705 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #705 (line in Coconut source)
                found = _coconut_match_set_name_found  #705 (line in Coconut source)

                return _coconut_tail_call_of(badUsage)(  #705 (line in Coconut source)
                    f"{showPython(found)} can't always be turned into {showPython(tp)}: there's unsafeCast")  #706 (line in Coconut source)



        if _coconut_match_check_9 is False:  #696 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cast', _coconut_match_args, _coconut_match_kwargs)  #696 (line in Coconut source)




_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #710 (line in Coconut source)

@_coconut_tco  #715 (line in Coconut source)
def unsafeCast(tp: TypeForm[_coconut_typevar_A_13], x: Stream[T.Any]) -> Stream[_coconut_typevar_A_13]:  #710 (line in Coconut source)
    """
    unsafeCast :: UnsafeCast a b => Stream a -> Stream b
    -- between any types of whole numbers, and from them to Float and float: numbers that
    --  don't fit wrap around, or are rounded
    """  #715 (line in Coconut source)
    _coconut_where_found_0 = asType(tp)  #721 (line in Coconut source)


    if isIntegral(x.streamType) and (isIntegral(_coconut_where_found_0) or isFloating(_coconut_where_found_0)):  #718 (line in Coconut source)
        return _coconut_tail_call_of(_converted)(_coconut_where_found_0, x)  #717 (line in Coconut source)
    return _coconut_tail_call_of(_cast)(_coconut_where_found_0, x.streamType, x)  #719 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeCast)  #710 (line in Coconut source)


def _converted(tp: T.Any, x: Stream[T.Any]) -> Stream[T.Any]:  #724 (line in Coconut source)
    _coconut_where_value_0 = _constant_of(x)  #729 (line in Coconut source)


    # Arrays and structs:


    return (x if x.streamType is tp  #725 (line in Coconut source)
        else Stream(tp, Op1(_C.Cast(x.streamType, tp), x)) if _coconut_where_value_0 is None  #726 (line in Coconut source)
        else Stream(tp, Const(tp(_coconut_where_value_0))))  #727 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_converted)  #724 (line in Coconut source)


def _element(xs: Stream[T.Any], i: T.Any) -> Stream[T.Any]:  #735 (line in Coconut source)
    """
    (!) :: Stream (Array n t) -> Stream Word32 -> Stream t
    """  #738 (line in Coconut source)
    tp = _check(isArray, "[]", xs)  #739 (line in Coconut source)
    size, element = _C.arrayParts(tp)  #740 (line in Coconut source)
    if (_coconut.isinstance)(i, int) and not 0 <= i < size:  #741 (line in Coconut source)
        raise IndexError(f"copilot: there's no element {i} in an array of {size}")  #742 (line in Coconut source)
    return Stream(element, Op2(_C.Index(tp), xs, asStream(Word32, i)))  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_element)  #735 (line in Coconut source)


def _field(x: Stream[T.Any], name: str) -> Stream[T.Any]:  #746 (line in Coconut source)
    """
    (#) :: Stream s -> (s -> Field f t) -> Stream t
    """  #749 (line in Coconut source)
    if name.startswith("__") or not isStruct(x.streamType):  #750 (line in Coconut source)
        raise AttributeError(f"a stream of {showPython(x.streamType)} has no {name!r}")  #751 (line in Coconut source)
    fields = structFields(x.streamType)  #752 (line in Coconut source)
    if name not in fields:  #753 (line in Coconut source)
        raise AttributeError(f"{showPython(x.streamType)} has no field {name!r}")  #754 (line in Coconut source)
    return Stream(fields[name], Op1(_C.GetField(x.streamType, fields[name], name), x))  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #746 (line in Coconut source)


class Projection(_coconut.NamedTuple("Projection", [("projected", 'Stream[T.Any]'), ("position", 'T.Any')])):  #758 (line in Coconut source)
    """
    data Projection d s t
    -- a part of a stream's arrays or structs, to change
    """  #762 (line in Coconut source)


    __slots__ = ()  #758 (line in Coconut source)
    _coconut_is_data = True  #758 (line in Coconut source)
    __match_args__ = ('projected', 'position')  #758 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #758 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #758 (line in Coconut source)
    def __eq__(self, other):  #758 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #758 (line in Coconut source)
    def __hash__(self):  #758 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #758 (line in Coconut source)
    if not TYPE_CHECKING:  #758 (line in Coconut source)
        projected: Stream[T.Any]  #758 (line in Coconut source)
        position: T.Any  #758 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #758 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #758 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #758 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #758 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #758 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (projected, position,) = _coconut.data_field_getters(2)  #758 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #758 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('projected', 'position'))  #758 (line in Coconut source)

def _coconut_op_U21_U21(xs: Stream[T.Any], position: T.Any) -> Projection:  #765 (line in Coconut source)
    return Projection(xs, position)  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U21)  #765 (line in Coconut source)


if TYPE_CHECKING:  #768 (line in Coconut source)
    def _coconut_op_U3d_U2e(place: Projection, x: T.Any) -> Stream[T.Any]:  #768 (line in Coconut source)
        """
    (=:) :: Projectable d s t => Projection d s t -> Stream t -> Stream d
    """  #768 (line in Coconut source)

        if _coconut.isinstance(place, Projection) and _coconut.isinstance(place.position, str) and _coconut.bool():  #773 (line in Coconut source)
            _coconut_case_xs_2 = place.projected  #773 (line in Coconut source)
            name = place.position  #773 (line in Coconut source)
            _coconut_where_tp_13 = _field(_coconut_case_xs_2, name).streamType  #777 (line in Coconut source)
            return Stream(  #773 (line in Coconut source)
                _coconut_case_xs_2.streamType,  #774 (line in Coconut source)
                Op2(_C.UpdateField(_coconut_case_xs_2.streamType, _coconut_where_tp_13, name), _coconut_case_xs_2, asStream(_coconut_where_tp_13, x)))  #775 (line in Coconut source)

        if _coconut.isinstance(place, Projection):  #778 (line in Coconut source)
            i = _coconut_sentinel  #778 (line in Coconut source)
            _coconut_case_xs_3 = place.projected  #778 (line in Coconut source)
            return Stream(  #778 (line in Coconut source)
                _coconut_case_xs_3.streamType,  #779 (line in Coconut source)
                Op3(  #780 (line in Coconut source)
                    _C.UpdateArray(_coconut_case_xs_3.streamType),  #781 (line in Coconut source)
                    _coconut_case_xs_3,  #782 (line in Coconut source)
                    asStream(Word32, i),  #783 (line in Coconut source)
                    asStream(_element(_coconut_case_xs_3, i).streamType, x)))  #784 (line in Coconut source)


        raise _coconut.NotImplementedError  #768 (line in Coconut source)
else:  #768 (line in Coconut source)
    @_coconut_match_params('1 place, x', {"place": 'Projection', "x": 'T.Any', "return": 'Stream[T.Any]'})  #768 (line in Coconut source)
    def _coconut_op_U3d_U2e(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #768 (line in Coconut source)
        """
    (=:) :: Projectable d s t => Projection d s t -> Stream t -> Stream d
    """  #768 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #768 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #768 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #768 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #768 (line in Coconut source)
        if not _coconut_match_check_10:  #773 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #773 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #773 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #773 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #773 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, Projection):  #773 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is Projection and _coconut.len(_coconut_match_temp_59) == 2 else _coconut_match_data_fields(_coconut_match_temp_59, Projection, 'Projection', 2)  #773 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_60  #773 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #773 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_61[0]  #773 (line in Coconut source)
                        if (_coconut.isinstance)(_coconut_match_temp_61[1], str):  #773 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_61[1]  #773 (line in Coconut source)
                            if not _coconut_match_kwargs:  #773 (line in Coconut source)
                                _coconut_match_check_10 = True  #773 (line in Coconut source)
            if _coconut_match_check_10:  #773 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #773 (line in Coconut source)
                name = _coconut_match_set_name_name  #773 (line in Coconut source)
                x = _coconut_match_set_name_x  #773 (line in Coconut source)

                _coconut_where_tp_13 = _field(xs, name).streamType  #777 (line in Coconut source)
                return Stream(  #773 (line in Coconut source)
                    xs.streamType,  #774 (line in Coconut source)
                    Op2(_C.UpdateField(xs.streamType, _coconut_where_tp_13, name), xs, asStream(_coconut_where_tp_13, x)))  #775 (line in Coconut source)


        if not _coconut_match_check_10:  #778 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #778 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #778 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #778 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #778 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, Projection):  #778 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is Projection and _coconut.len(_coconut_match_temp_62) == 2 else _coconut_match_data_fields(_coconut_match_temp_62, Projection, 'Projection', 2)  #778 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_63  #778 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #778 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_64[0]  #778 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_64[1]  #778 (line in Coconut source)
                        if not _coconut_match_kwargs:  #778 (line in Coconut source)
                            _coconut_match_check_10 = True  #778 (line in Coconut source)
            if _coconut_match_check_10:  #778 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #778 (line in Coconut source)
                i = _coconut_match_set_name_i  #778 (line in Coconut source)
                x = _coconut_match_set_name_x  #778 (line in Coconut source)

                return Stream(  #778 (line in Coconut source)
                    xs.streamType,  #779 (line in Coconut source)
                    Op3(  #780 (line in Coconut source)
                        _C.UpdateArray(xs.streamType),  #781 (line in Coconut source)
                        xs,  #782 (line in Coconut source)
                        asStream(Word32, i),  #783 (line in Coconut source)
                        asStream(_element(xs, i).streamType, x)))  #784 (line in Coconut source)



        if _coconut_match_check_10 is False:  #768 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def (=.)', _coconut_match_args, _coconut_match_kwargs)  #768 (line in Coconut source)




@_coconut_tco  #789 (line in Coconut source)
def _coconut_op_U3d_U24(place: Projection, func: T.Any) -> Stream[T.Any]:  #789 (line in Coconut source)
    """
    (=$) :: Projectable d s t => Projection d s t -> (Stream t -> Stream t) -> Stream d
    """  #792 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3d_U2e))(place, func(projected(place)))  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U24)  #789 (line in Coconut source)


if TYPE_CHECKING:  #796 (line in Coconut source)
    @_coconut_tco  #796 (line in Coconut source)
    def projected(place: Projection) -> Stream[T.Any]:  #796 (line in Coconut source)
        """What's in a place now."""  #796 (line in Coconut source)

        if _coconut.isinstance(place, Projection) and _coconut.isinstance(place.position, str) and _coconut.bool():  #799 (line in Coconut source)
            _coconut_case_xs_4 = place.projected  #799 (line in Coconut source)
            name = place.position  #799 (line in Coconut source)
            return _field(_coconut_case_xs_4, name)  #799 (line in Coconut source)
        if _coconut.isinstance(place, Projection):  #800 (line in Coconut source)
            i = _coconut_sentinel  #800 (line in Coconut source)
            _coconut_case_xs_5 = place.projected  #800 (line in Coconut source)
            return _element(_coconut_case_xs_5, i)  #800 (line in Coconut source)


        raise _coconut.NotImplementedError  #796 (line in Coconut source)
else:  #796 (line in Coconut source)
    @_coconut_tco  #796 (line in Coconut source)
    @_coconut_match_params('1 place', {"place": 'Projection', "return": 'Stream[T.Any]'})  #796 (line in Coconut source)
    def projected(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #796 (line in Coconut source)
        """What's in a place now."""  #796 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #796 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #796 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #796 (line in Coconut source)
        if not _coconut_match_check_11:  #799 (line in Coconut source)
            if _coconut_match_args_len == 1:  #799 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #799 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, Projection):  #799 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is Projection and _coconut.len(_coconut_match_temp_65) == 2 else _coconut_match_data_fields(_coconut_match_temp_65, Projection, 'Projection', 2)  #799 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #799 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_66[0]  #799 (line in Coconut source)
                        if (_coconut.isinstance)(_coconut_match_temp_66[1], str):  #799 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_66[1]  #799 (line in Coconut source)
                            if not _coconut_match_kwargs:  #799 (line in Coconut source)
                                _coconut_match_check_11 = True  #799 (line in Coconut source)
            if _coconut_match_check_11:  #799 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #799 (line in Coconut source)
                name = _coconut_match_set_name_name  #799 (line in Coconut source)

                return _coconut_tail_call_of(_field)(xs, name)  #799 (line in Coconut source)

        if not _coconut_match_check_11:  #800 (line in Coconut source)
            if _coconut_match_args_len == 1:  #800 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #800 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, Projection):  #800 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is Projection and _coconut.len(_coconut_match_temp_67) == 2 else _coconut_match_data_fields(_coconut_match_temp_67, Projection, 'Projection', 2)  #800 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #800 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_68[0]  #800 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_68[1]  #800 (line in Coconut source)
                        if not _coconut_match_kwargs:  #800 (line in Coconut source)
                            _coconut_match_check_11 = True  #800 (line in Coconut source)
            if _coconut_match_check_11:  #800 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #800 (line in Coconut source)
                i = _coconut_match_set_name_i  #800 (line in Coconut source)

                return _coconut_tail_call_of(_element)(xs, i)  #800 (line in Coconut source)



        if _coconut_match_check_11 is False:  #796 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def projected', _coconut_match_args, _coconut_match_kwargs)  #796 (line in Coconut source)




__all__ = [  #803 (line in Coconut source)
    "and_",  #804 (line in Coconut source)
    "append",  #805 (line in Coconut source)
    "Append",  #806 (line in Coconut source)
    "asStream",  #807 (line in Coconut source)
    "cast",  #808 (line in Coconut source)
    "ceiling",  #809 (line in Coconut source)
    "complement",  #810 (line in Coconut source)
    "Const",  #811 (line in Coconut source)
    "constant",  #812 (line in Coconut source)
    "constB",  #813 (line in Coconut source)
    "constD",  #814 (line in Coconut source)
    "constF",  #815 (line in Coconut source)
    "constI16",  #816 (line in Coconut source)
    "constI32",  #817 (line in Coconut source)
    "constI64",  #818 (line in Coconut source)
    "constI8",  #819 (line in Coconut source)
    "constW16",  #820 (line in Coconut source)
    "constW32",  #821 (line in Coconut source)
    "constW64",  #822 (line in Coconut source)
    "constW8",  #823 (line in Coconut source)
    "div",  #824 (line in Coconut source)
    "Drop",  #825 (line in Coconut source)
    "drop",  #826 (line in Coconut source)
    "extern",  #827 (line in Coconut source)
    "Extern",  #828 (line in Coconut source)
    "externB",  #829 (line in Coconut source)
    "externD",  #830 (line in Coconut source)
    "externF",  #831 (line in Coconut source)
    "externI16",  #832 (line in Coconut source)
    "externI32",  #833 (line in Coconut source)
    "externI64",  #834 (line in Coconut source)
    "externI8",  #835 (line in Coconut source)
    "externW16",  #836 (line in Coconut source)
    "externW32",  #837 (line in Coconut source)
    "externW64",  #838 (line in Coconut source)
    "externW8",  #839 (line in Coconut source)
    "false",  #840 (line in Coconut source)
    "floor",  #841 (line in Coconut source)
    "ifThenElse",  #842 (line in Coconut source)
    "Label",  #843 (line in Coconut source)
    "label",  #844 (line in Coconut source)
    "local",  #845 (line in Coconut source)
    "Local",  #846 (line in Coconut source)
    "logBase",  #847 (line in Coconut source)
    "mod",  #848 (line in Coconut source)
    "mux",  #849 (line in Coconut source)
    "Node",  #850 (line in Coconut source)
    "not_",  #851 (line in Coconut source)
    "Op1",  #852 (line in Coconut source)
    "Op2",  #853 (line in Coconut source)
    "Op3",  #854 (line in Coconut source)
    "or_",  #855 (line in Coconut source)
    "projected",  #856 (line in Coconut source)
    "Projection",  #857 (line in Coconut source)
    "recip",  #858 (line in Coconut source)
    "Samples",  #859 (line in Coconut source)
    "Stream",  #860 (line in Coconut source)
    "true",  #861 (line in Coconut source)
    "unsafeCast",  #862 (line in Coconut source)
    "Var",  #863 (line in Coconut source)
    "xor", "_coconut_op_U2b_U2b", "_coconut_op_U26_U26", "_coconut_op_U7c_U7c", "_coconut_op_U3d_U3d_U3e", "_coconut_op_U21_U21", "_coconut_op_U3d_U2e", "_coconut_op_U3d_U24"]  #864 (line in Coconut source)
