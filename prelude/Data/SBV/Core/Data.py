#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6ba0197c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/SBV/Core/Data.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Core.Data: symbolic values. A value is an operation with its arguments, which are
symbolic values themselves, down to literals and variables. What's only made of literals is
worked out at once, and making the same thing twice gives the same object.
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



import math as _math  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
from enum import Enum as _Enum  #9 (line in Coconut source)
from fractions import Fraction  #10 (line in Coconut source)
from weakref import WeakValueDictionary  #11 (line in Coconut source)

from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.show import showsPrec  #13 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import symbolicKind  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import constructors  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import Float  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import isEnumeration  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KADT  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KArray  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBool  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBounded  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KChar  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KDouble  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KFloat  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import Kind  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import kindOfType  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KList  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KReal  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KSet  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KString  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KTuple  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KUnbounded  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import sized  #15 (line in Coconut source)


class ArrayModel(_coconut.NamedTuple("ArrayModel", [("assocs", '_coconut.typing.Sequence[T.Any]'), ("default", 'T.Any')])):  #39 (line in Coconut source)
    """data ArrayModel a b = ArrayModel [(a, b)] b -- an array: some of its values, and all others'"""  #40 (line in Coconut source)

    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('assocs', 'default')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        assocs: _coconut.typing.Sequence[T.Any]  #39 (line in Coconut source)
        default: T.Any  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (assocs, default,) = _coconut.data_field_getters(2)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

    def __call__(self, key: T.Any) -> T.Any:  #42 (line in Coconut source)
        return next((value for at, value in self.assocs if at == key), self.default)  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('assocs', 'default'))  #43 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING:  #46 (line in Coconut source)
    class _coconut_data_fields_ComplementSet(_coconut.typing.Tuple['T.FrozenSet[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #46 (line in Coconut source)
        __match_args__ = ('excluded',)  #46 (line in Coconut source)
        def __new__(cls, excluded: 'T.FrozenSet[_coconut_typevar_A_0]'):  #46 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def excluded(self) -> 'T.FrozenSet[_coconut_typevar_A_0]':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    class _coconut_data_fields_ComplementSet(_coconut.NamedTuple("ComplementSet", [("excluded", 'T.FrozenSet[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #46 (line in Coconut source)
        __slots__ = ()  #46 (line in Coconut source)
class ComplementSet(_coconut_data_fields_ComplementSet[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #46 (line in Coconut source)
    """
    data RCSet a = RegularSet (Set a) | ComplementSet (Set a)
    -- everything but some elements, as the value of a symbolic set. Regular ones are frozensets
    """  #50 (line in Coconut source)


    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('excluded',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        excluded: T.FrozenSet[_coconut_typevar_A_0]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (excluded,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('excluded',))  #46 (line in Coconut source)

def asArray(x: T.Any) -> ArrayModel:  #53 (line in Coconut source)
    """A set as an array of conditions; arrays stay the same."""  #54 (line in Coconut source)
    return (  #55 (line in Coconut source)
        x if (_coconut.isinstance)(x, ArrayModel)  #56 (line in Coconut source)
        else ArrayModel(tuple(((y, False) for y in x.excluded)), True)  #57 (line in Coconut source)
        if (_coconut.isinstance)(x, ComplementSet)  #58 (line in Coconut source)
        else ArrayModel(tuple(((y, True) for y in x)), False))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asArray)  #53 (line in Coconut source)


class SBVTypeError(TypeError):  #63 (line in Coconut source)
    """What there is if symbolic values are used in a way that their kinds don't allow."""  #64 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #67 (line in Coconut source)
class SBV(_coconut.typing.Generic[_coconut_typevar_A_1]):  #67 (line in Coconut source)
    """
    newtype SBV a
    -- a symbolic value, which may be a literal. Arithmetic and comparisons work as
    --  for the type's own values, where the other side can be one of those; comparisons (also ==)
    --  give an SBool, and those have &, |, ^, and ~. A condition that isn't
    --  known can't be used in an if, which is what ite is for
    """  #74 (line in Coconut source)

    __slots__ = ("op", "info", "args", "kind", "__weakref__")  #76 (line in Coconut source)

    def __init__(self, op: str, info: T.Any, args: T.Tuple[SBV[T.Any], ...], kind: Kind):  #78 (line in Coconut source)
        self.op = op  # NOQA (initialization)  #79 (line in Coconut source)
        self.info = info  # NOQA (initialization)  #80 (line in Coconut source)
        self.args = args  # NOQA (initialization)  #81 (line in Coconut source)
        self.kind: T.Any = kind  # NOQA (initialization)  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __hash__(self) -> int:  #84 (line in Coconut source)
        return _coconut_tail_call_of(object.__hash__)(self)  #84 (line in Coconut source)


    def __bool__(self) -> bool:  #86 (line in Coconut source)
        if self.kind != KBool():  #87 (line in Coconut source)
            raise SBVTypeError(f"an {symbolicKind(self.kind)} isn't a condition")  #88 (line in Coconut source)
        if self.op != "literal":  #89 (line in Coconut source)
            raise SBVTypeError(  #90 (line in Coconut source)
                "whether a symbolic condition is true isn't known while the program runs: "  #91 (line in Coconut source)
                + "use ite in place of if, sAnd or .&& in place of and, and sAll in place of all")  #92 (line in Coconut source)
        return self.info  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __repr__(self) -> str:  #96 (line in Coconut source)
        return _coconut_tail_call_of(show)(self)  #96 (line in Coconut source)


    def __show__(self) -> str:  #98 (line in Coconut source)
        return (f"{showValue(self.kind, self.info)} :: {symbolicKind(self.kind)}" if self.op == "literal"  #99 (line in Coconut source)
            else f"<symbolic> :: {symbolicKind(self.kind)}")  #100 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #103 (line in Coconut source)
    def __eq__(self, other: T.Any) -> SBV[bool]:  # type: ignore[override]  #103 (line in Coconut source)
        return _coconut_tail_call_of(_equal)(self, lifted(self.kind, other))  # type: ignore[override]  #103 (line in Coconut source)

    def __ne__(self, other: T.Any) -> SBV[bool]:  # type: ignore[override]  #104 (line in Coconut source)
        return ~_equal(self, lifted(self.kind, other))  # type: ignore[override]  #104 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def __lt__(self, other: T.Any) -> SBV[bool]:  #106 (line in Coconut source)
        return _coconut_tail_call_of(compared)(  #106 (line in Coconut source)
            "<", self, lifted(self.kind, other))  #107 (line in Coconut source)


    @_coconut_tco  #110 (line in Coconut source)
    def __gt__(self, other: T.Any) -> SBV[bool]:  #110 (line in Coconut source)
        return _coconut_tail_call_of(compared)(  #110 (line in Coconut source)
            "<", lifted(self.kind, other), self)  #111 (line in Coconut source)


    @_coconut_tco  #114 (line in Coconut source)
    def __le__(self, other: T.Any) -> SBV[bool]:  #114 (line in Coconut source)
        return _coconut_tail_call_of(compared)(  #114 (line in Coconut source)
            "<=", self, lifted(self.kind, other))  #115 (line in Coconut source)


    @_coconut_tco  #118 (line in Coconut source)
    def __ge__(self, other: T.Any) -> SBV[bool]:  #118 (line in Coconut source)
        return _coconut_tail_call_of(compared)(  #118 (line in Coconut source)
            "<=", lifted(self.kind, other), self)  #119 (line in Coconut source)


    @_coconut_tco  #122 (line in Coconut source)
    def __add__(self, other: T.Any) -> SBV[_coconut_typevar_A_1]:  #122 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)("+", self, other)  #122 (line in Coconut source)


    @_coconut_tco  #124 (line in Coconut source)
    def __radd__(self, other: T.Any) -> SBV[_coconut_typevar_A_1]:  #124 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(  #124 (line in Coconut source)
            "+", lifted(self.kind, other), self)  #125 (line in Coconut source)


    @_coconut_tco  #128 (line in Coconut source)
    def __sub__(self, other: T.Any) -> SBV[_coconut_typevar_A_1]:  #128 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)("-", self, other)  #128 (line in Coconut source)


    @_coconut_tco  #130 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> SBV[_coconut_typevar_A_1]:  #130 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(  #130 (line in Coconut source)
            "-", lifted(self.kind, other), self)  #131 (line in Coconut source)


    @_coconut_tco  #134 (line in Coconut source)
    def __pow__(self, n: int) -> T.Any:  #134 (line in Coconut source)
        """A power, whose exponent is known."""  #135 (line in Coconut source)
        if n >= 0:  #136 (line in Coconut source)
            return reduce((_coconut.operator.mul), [self,] * n, literalOf(self.kind, 1))  #136 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #136 (line in Coconut source)
            f"a symbolic value to the power of {n}: exponents can't be negative")  #137 (line in Coconut source)


    @_coconut_tco  #140 (line in Coconut source)
    def __mul__(self, other: T.Any) -> SBV[_coconut_typevar_A_1]:  #140 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)("*", self, other)  #140 (line in Coconut source)


    @_coconut_tco  #142 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> SBV[_coconut_typevar_A_1]:  #142 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(  #142 (line in Coconut source)
            "*", lifted(self.kind, other), self)  #143 (line in Coconut source)


    @_coconut_tco  #146 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> SBV[_coconut_typevar_A_1]:  #146 (line in Coconut source)
        return _coconut_tail_call_of(_divided)(  #146 (line in Coconut source)
            self, lifted(self.kind, other))  #147 (line in Coconut source)


    @_coconut_tco  #150 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> SBV[_coconut_typevar_A_1]:  #150 (line in Coconut source)
        return _coconut_tail_call_of(_divided)(  #150 (line in Coconut source)
            lifted(self.kind, other), self)  #151 (line in Coconut source)


    @_coconut_tco  #154 (line in Coconut source)
    def __neg__(self) -> SBV[_coconut_typevar_A_1]:  #154 (line in Coconut source)
        if (isinstance)(self.kind, (KFloat, KDouble)):  #155 (line in Coconut source)
            return _coconut_tail_call_of(make)("fp.neg", None, (self,), self.kind)  #155 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)("-", literalOf(self.kind, 0), self)  #156 (line in Coconut source)


    def __pos__(self) -> SBV[_coconut_typevar_A_1]:  #159 (line in Coconut source)
        return self  #159 (line in Coconut source)


    @_coconut_tco  #161 (line in Coconut source)
    def __abs__(self) -> SBV[_coconut_typevar_A_1]:  #161 (line in Coconut source)
        if (isinstance)(self.kind, (KFloat, KDouble)):  #162 (line in Coconut source)
            return _coconut_tail_call_of(make)("fp.abs", None, (self,), self.kind)  #162 (line in Coconut source)
        return _coconut_tail_call_of(choose)(self < 0, -self, self)  #163 (line in Coconut source)


    @_coconut_tco  #166 (line in Coconut source)
    def __and__(self, other: T.Any) -> SBV[_coconut_typevar_A_1]:  #166 (line in Coconut source)
        return _coconut_tail_call_of(_bitwise)("and", self, other)  #166 (line in Coconut source)

    @_coconut_tco  #167 (line in Coconut source)
    def __rand__(self, other: T.Any) -> SBV[_coconut_typevar_A_1]:  #167 (line in Coconut source)
        return _coconut_tail_call_of(_bitwise)("and", self, other)  #167 (line in Coconut source)

    @_coconut_tco  #168 (line in Coconut source)
    def __or__(self, other: T.Any) -> SBV[_coconut_typevar_A_1]:  #168 (line in Coconut source)
        return _coconut_tail_call_of(_bitwise)("or", self, other)  #168 (line in Coconut source)

    @_coconut_tco  #169 (line in Coconut source)
    def __ror__(self, other: T.Any) -> SBV[_coconut_typevar_A_1]:  #169 (line in Coconut source)
        return _coconut_tail_call_of(_bitwise)("or", self, other)  #169 (line in Coconut source)

    @_coconut_tco  #170 (line in Coconut source)
    def __xor__(self, other: T.Any) -> SBV[_coconut_typevar_A_1]:  #170 (line in Coconut source)
        return _coconut_tail_call_of(_bitwise)("xor", self, other)  #170 (line in Coconut source)

    @_coconut_tco  #171 (line in Coconut source)
    def __rxor__(self, other: T.Any) -> SBV[_coconut_typevar_A_1]:  #171 (line in Coconut source)
        return _coconut_tail_call_of(_bitwise)("xor", self, other)  #171 (line in Coconut source)

    @_coconut_tco  #172 (line in Coconut source)
    def __invert__(self) -> SBV[_coconut_typevar_A_1]:  #172 (line in Coconut source)
        return _coconut_tail_call_of(make)("not", None, (self,), _has_bits(self).kind)  #172 (line in Coconut source)


    @_coconut_tco  #174 (line in Coconut source)
    def __lshift__(self, n: int) -> SBV[_coconut_typevar_A_1]:  #174 (line in Coconut source)
        return _coconut_tail_call_of(make)(  #175 (line in Coconut source)
                "shl", None, (_bits(self), literalOf(self.kind, _amount(self, n))), self.kind)  #176 (line in Coconut source)


    @_coconut_tco  #180 (line in Coconut source)
    def __rshift__(self, n: int) -> SBV[_coconut_typevar_A_1]:  #180 (line in Coconut source)
        return _coconut_tail_call_of(make)(  #181 (line in Coconut source)
                "shr", None, (_bits(self), literalOf(self.kind, _amount(self, n))), self.kind)  #182 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #180 (line in Coconut source)

if TYPE_CHECKING:  #187 (line in Coconut source)
    SBool = _coconut.TypeAliasType("SBool", 'SBV[bool]')  # type: _coconut.typing.TypeAlias  #187 (line in Coconut source)
else:  #187 (line in Coconut source)
    SBool = _coconut_type_alias('SBool', 'SBV[bool]', _coconut.globals())  #187 (line in Coconut source)



# Making values:


_NODES: WeakValueDictionary[T.Any, SBV[T.Any]] = WeakValueDictionary()  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def _interned(  #196 (line in Coconut source)
    op: str,  #197 (line in Coconut source)
    info: T.Any,  #198 (line in Coconut source)
    args: T.Tuple[SBV[T.Any], ...],  #199 (line in Coconut source)
    kind: Kind,  #200 (line in Coconut source)
    key: T.Any  #201 (line in Coconut source)
    ) -> SBV[T.Any]:  #202 (line in Coconut source)
    _coconut_where_place_0 = (op, key, kind, tuple(_coconut.map(id, args)))  #204 (line in Coconut source)


    if (__coconut_none_coalesce_0__ := _NODES.get(_coconut_where_place_0)) is None:  #203 (line in Coconut source)
        return _coconut_tail_call_of(_NODES.setdefault)(_coconut_where_place_0, SBV(op, info, args, kind))  #203 (line in Coconut source)
    return __coconut_none_coalesce_0__  #203 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interned)  #196 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def make(  #207 (line in Coconut source)
    op: str,  #208 (line in Coconut source)
    info: T.Any,  #209 (line in Coconut source)
    args: T.Tuple[SBV[T.Any], ...],  #210 (line in Coconut source)
    kind: Kind  #211 (line in Coconut source)
    ) -> SBV[T.Any]:  #212 (line in Coconut source)
    """An operation on some values, or a simpler value that's the same."""  #213 (line in Coconut source)
    rule = _SIMPLER.get(op)  #214 (line in Coconut source)
    simpler = None if rule is None else rule(info, kind, *args)  #215 (line in Coconut source)
    if simpler is not None:  #216 (line in Coconut source)
        return simpler  #217 (line in Coconut source)
    evaluated = _EVALUATED.get(op)  #218 (line in Coconut source)
    if evaluated is not None and all((x.op == "literal" for x in args)):  #219 (line in Coconut source)
        return _coconut_tail_call_of(literalOf)(kind, evaluated(info, kind, *args))  #220 (line in Coconut source)
    return _coconut_tail_call_of(_interned)(op, info, args, kind, info)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(make)  #207 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def variable(kind: Kind, name: str) -> SBV[T.Any]:  #224 (line in Coconut source)
    """A variable: the same one for the same name and kind."""  #225 (line in Coconut source)
    return _coconut_tail_call_of(_interned)("variable", name, (), kind, name)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(variable)  #224 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def literalOf(kind: Kind, x: T.Any) -> SBV[T.Any]:  #229 (line in Coconut source)
    """A value that's known, which is converted to the kind's type."""  #230 (line in Coconut source)
    _coconut_where_value_0 = toValue(kind, x)  #234 (line in Coconut source)


    return _coconut_tail_call_of(_interned)(  #231 (line in Coconut source)
        "literal", _coconut_where_value_0, (), kind, repr(_coconut_where_value_0) if _has_floats(kind) else _coconut_where_value_0)  #232 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(literalOf)  #229 (line in Coconut source)


@memoize()  #237 (line in Coconut source)
@_coconut_lazy_annotated  #238 (line in Coconut source)
def _has_floats(kind: Kind) -> bool:  #238 (line in Coconut source)
    return any(  #238 (line in Coconut source)
        (word in str(kind) for word in ("Float", "Double"))) or (isinstance)(kind, KADT)  #239 (line in Coconut source)



@_coconut_tco  #243 (line in Coconut source)
def lifted(kind: Kind, x: T.Any) -> SBV[T.Any]:  #243 (line in Coconut source)
    """A symbolic value of a kind from one, or from a value of its type."""  #244 (line in Coconut source)
    if not (_coconut.isinstance)(x, SBV):  #245 (line in Coconut source)
        return _coconut_tail_call_of(literalOf)(kind, x)  #246 (line in Coconut source)
    if x.kind != kind:  #247 (line in Coconut source)
        raise SBVTypeError(  #248 (line in Coconut source)
            f"expected an {symbolicKind(kind)}, but got an {symbolicKind(x.kind)}")  #249 (line in Coconut source)
    return x  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lifted)  #243 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def literal(x: _coconut_typevar_A_2) -> SBV[_coconut_typevar_A_2]:  #254 (line in Coconut source)
    """
    literal :: SymVal a => a -> SBV a
    -- a value that's known. What kind it has goes by its type: an int is an SInteger, a
    --  float an SDouble, and a str an SString
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(literalOf)(kindOfValue(x), x)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(literal)  #254 (line in Coconut source)


if TYPE_CHECKING:  #263 (line in Coconut source)
    @_coconut_tco  #263 (line in Coconut source)
    def kindOfValue(x: T.Any) -> Kind:  #263 (line in Coconut source)
        """The kind of a value's type."""  #263 (line in Coconut source)

        _coconut_case_x_0 = x  #266 (line in Coconut source)
        if _is_tuple(_coconut_case_x_0):  #266 (line in Coconut source)
            return KTuple(tuple(map(kindOfValue, _coconut_case_x_0)))  #266 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #267 (line in Coconut source)
        _coconut_case_item_0 = x  #267 (line in Coconut source)
        if _coconut.bool():  #267 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #267 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, list)  #267 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #267 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #267 (line in Coconut source)
            return KList(kindOfValue(_coconut_case_x_1))  #267 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Fraction, _coconut.typing.cast(Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #268 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #268 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #268 (line in Coconut source)
            return KReal()  #268 (line in Coconut source)
        if _coconut.isinstance(x, tuple):  #269 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #269 (line in Coconut source)
            return _kind_of_data(_coconut_case_x_3)  #269 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #270 (line in Coconut source)
        return kindOfType(type(_coconut_case_x_4))  #270 (line in Coconut source)


else:  #263 (line in Coconut source)
    @_coconut_tco  #263 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Kind'})  #263 (line in Coconut source)
    def kindOfValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #263 (line in Coconut source)
        """The kind of a value's type."""  #263 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #263 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #263 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #263 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #263 (line in Coconut source)
        if not _coconut_match_check_0:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #266 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #266 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #266 (line in Coconut source)
                if not _coconut_match_kwargs:  #266 (line in Coconut source)
                    _coconut_match_check_0 = True  #266 (line in Coconut source)
            if _coconut_match_check_0:  #266 (line in Coconut source)
                x = _coconut_match_set_name_x  #266 (line in Coconut source)
                if _is_tuple(x):  #266 (line in Coconut source)

                    return _coconut_tail_call_of(KTuple)(tuple(map(kindOfValue, x)))  #266 (line in Coconut source)
                else:  #266 (line in Coconut source)
                    _coconut_match_check_0 = False  #266 (line in Coconut source)

        if not _coconut_match_check_0:  #267 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #267 (line in Coconut source)
            if _coconut_match_args_len == 1:  #267 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], list):  #267 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #267 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) >= 1):  #267 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #267 (line in Coconut source)
                        if not _coconut_match_kwargs:  #267 (line in Coconut source)
                            _coconut_match_check_0 = True  #267 (line in Coconut source)
            if _coconut_match_check_0:  #267 (line in Coconut source)
                x = _coconut_match_set_name_x  #267 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #267 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x] + _ `isinstance` list)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #267 (line in Coconut source)

                return _coconut_tail_call_of(KList)(kindOfValue(x))  #267 (line in Coconut source)

        if not _coconut_match_check_0:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #268 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, Fraction):  #268 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #268 (line in Coconut source)
                    if not _coconut_match_kwargs:  #268 (line in Coconut source)
                        _coconut_match_check_0 = True  #268 (line in Coconut source)
            if _coconut_match_check_0:  #268 (line in Coconut source)
                x = _coconut_match_set_name_x  #268 (line in Coconut source)

                return _coconut_tail_call_of(KReal)()  #268 (line in Coconut source)

        if not _coconut_match_check_0:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #269 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, tuple):  #269 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #269 (line in Coconut source)
                    if not _coconut_match_kwargs:  #269 (line in Coconut source)
                        _coconut_match_check_0 = True  #269 (line in Coconut source)
            if _coconut_match_check_0:  #269 (line in Coconut source)
                x = _coconut_match_set_name_x  #269 (line in Coconut source)

                return _coconut_tail_call_of(_kind_of_data)(x)  #269 (line in Coconut source)

        if not _coconut_match_check_0:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #270 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #270 (line in Coconut source)
                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                    _coconut_match_check_0 = True  #270 (line in Coconut source)
            if _coconut_match_check_0:  #270 (line in Coconut source)
                x = _coconut_match_set_name_x  #270 (line in Coconut source)

                return _coconut_tail_call_of(kindOfType)(type(x))  #270 (line in Coconut source)



        if _coconut_match_check_0 is False:  #263 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def kindOfValue', _coconut_match_args, _coconut_match_kwargs)  #263 (line in Coconut source)




def _is_tuple(x: T.Any) -> bool:  #273 (line in Coconut source)
    return type(x) is tuple  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_tuple)  #273 (line in Coconut source)


def _kind_of_data(x: T.Any) -> Kind:  #276 (line in Coconut source)
    found = safe_call(kindOfType, type(x))  #277 (line in Coconut source)
    if not isEnumeration((KBool() if (__coconut_none_coalesce_1__ := found.result) is None else __coconut_none_coalesce_1__)) or T.cast(KADT, found.result).parts:  #278 (line in Coconut source)
        raise SBVTypeError(  #279 (line in Coconut source)
            f"{x!r} can have several types: use literalOf(kindOfType(tp), x) to say which")  #280 (line in Coconut source)
    return T.cast(KADT, found.result)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind_of_data)  #276 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #285 (line in Coconut source)

def unliteral(x: SBV[_coconut_typevar_A_3]) -> _coconut.typing.Optional[_coconut_typevar_A_3]:  #285 (line in Coconut source)
    """
    unliteral :: SymVal a => SBV a -> Maybe a
    -- a value that's known, or None
    """  #289 (line in Coconut source)
    return x.info if x.op == "literal" else None  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unliteral)  #285 (line in Coconut source)


def isConcrete(x: SBV[T.Any]) -> bool:  #293 (line in Coconut source)
    """
    isConcrete :: SymVal a => SBV a -> Bool
    """  #296 (line in Coconut source)
    return x.op == "literal"  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isConcrete)  #293 (line in Coconut source)


def isSymbolic(x: SBV[T.Any]) -> bool:  #300 (line in Coconut source)
    """
    isSymbolic :: SymVal a => SBV a -> Bool
    """  #303 (line in Coconut source)
    return x.op != "literal"  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSymbolic)  #300 (line in Coconut source)


if TYPE_CHECKING:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    def toValue(kind: Kind, x: T.Any) -> T.Any:  #307 (line in Coconut source)
        """A value as the type that a kind is for: a Word8 from an int, or a tuple from a list."""  #307 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, KBool, 'KBool', 0)  # type: _coconut_matched_fields  #310 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #311 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, KUnbounded, 'KUnbounded', 0)  # type: _coconut_matched_fields  #314 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, KReal, 'KReal', 0)  # type: _coconut_matched_fields  #315 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, KReal, 'KReal', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, KFloat, 'KFloat', 0)  # type: _coconut_matched_fields  #319 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, KDouble, 'KDouble', 0)  # type: _coconut_matched_fields  #320 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, KString, 'KString', 0)  # type: _coconut_matched_fields  #322 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, KList, 'KList', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, KSet, 'KSet', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, KSet, 'KSet', 1)  # type: _coconut_matched_fields  #329 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, KSet, 'KSet', 1)  # type: _coconut_matched_fields  #336 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #343 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, KArray, 'KArray', 2)  # type: _coconut_matched_fields  #346 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #350 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #351 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(KBool, _coconut.typing.cast(KBool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #310 (line in Coconut source)
        _coconut_case_item_1 = x  #310 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_1) and _coconut.bool():  #310 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, bool)  #310 (line in Coconut source)
            _coconut_case_x_5 = _coconut_case_item_1  #310 (line in Coconut source)
            return _coconut_case_x_5  #310 (line in Coconut source)
        _coconut_case_item_2 = x  #311 (line in Coconut source)
        if _coconut.isinstance(kind, KBounded) and _coconut.bool():  #311 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #311 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, int)  #311 (line in Coconut source)
            signed = _coconut.data_fields_tuple(_coconut.fields_of(KBounded)(kind))[0]  #311 (line in Coconut source)
            size = _coconut.data_fields_tuple(_coconut.fields_of(KBounded)(kind))[1]  #311 (line in Coconut source)
            return (_coconut_case_x_6 if type(_coconut_case_x_6) is sized(signed, size) else sized(signed, size)(int(_coconut_case_x_6)))  #312 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(KUnbounded, _coconut.typing.cast(KUnbounded, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #314 (line in Coconut source)
        _coconut_case_item_3 = x  #314 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_2) and _coconut.bool():  #314 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #314 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, int)  #314 (line in Coconut source)
            return int(_coconut_case_x_7)  #314 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(KReal, _coconut.typing.cast(KReal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #315 (line in Coconut source)
        _coconut_case_item_4 = x  #315 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_3) and _coconut.bool():  #315 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #315 (line in Coconut source)
            return Fraction(_coconut_case_x_8)  #315 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(KReal, _coconut.typing.cast(KReal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #316 (line in Coconut source)
        _coconut_case_item_5 = x  #316 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_4) and _coconut.bool():  #317 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #316 (line in Coconut source)
            return (Fraction(repr(_coconut_case_x_9)) if (_coconut.isinstance)(_coconut_case_x_9, float) else _coconut_case_x_9)  #317 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(KFloat, _coconut.typing.cast(KFloat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #319 (line in Coconut source)
        _coconut_case_item_6 = x  #319 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_5) and _coconut.bool():  #319 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #319 (line in Coconut source)
            return Float(_coconut_case_x_10)  #319 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(KDouble, _coconut.typing.cast(KDouble, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #320 (line in Coconut source)
        _coconut_case_item_7 = x  #320 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_6) and _coconut.bool():  #320 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #320 (line in Coconut source)
            return float(_coconut_case_x_11)  #320 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(KChar, _coconut.typing.cast(KChar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #321 (line in Coconut source)
        _coconut_case_item_8 = x  #321 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_7) and _coconut.bool():  #321 (line in Coconut source)
            _coconut_case_x_12 = _coconut_sentinel  #321 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, str)  #321 (line in Coconut source)
            if len(_coconut_case_x_12) == 1:  #321 (line in Coconut source)
                return _coconut_case_x_12  #321 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(KString, _coconut.typing.cast(KString, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #322 (line in Coconut source)
        _coconut_case_item_9 = x  #322 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_8) and _coconut.bool():  #322 (line in Coconut source)
            _coconut_case_x_13 = _coconut_sentinel  #322 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, str)  #322 (line in Coconut source)
            return _coconut_case_x_13  #322 (line in Coconut source)
        _coconut_case_item_10 = x  #323 (line in Coconut source)
        if _coconut.isinstance(kind, KList) and _coconut.bool():  #323 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #323 (line in Coconut source)
            _coconut_case_element_0 = _coconut.data_fields_tuple(_coconut.fields_of(KList)(kind))[0]  #323 (line in Coconut source)
            return tuple(  #323 (line in Coconut source)
                (toValue(_coconut_case_element_0, y) for y in _coconut_case_x_14))  #324 (line in Coconut source)
        _coconut_case_item_11 = x  #326 (line in Coconut source)
        if _coconut.isinstance(kind, KSet) and _coconut.bool():  #326 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #326 (line in Coconut source)
            _coconut_case_element_1 = _coconut.data_fields_tuple(_coconut.fields_of(KSet)(kind))[0]  #326 (line in Coconut source)
            return frozenset(  #326 (line in Coconut source)
                (toValue(_coconut_case_element_1, y) for y in _coconut_case_x_15))  #327 (line in Coconut source)
        _coconut_case_item_12 = x  #329 (line in Coconut source)
        if _coconut.isinstance(kind, KSet) and _coconut.bool():  #329 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, ComplementSet)  #329 (line in Coconut source)
            _coconut_case_element_2 = _coconut.data_fields_tuple(_coconut.fields_of(KSet)(kind))[0]  #329 (line in Coconut source)
            xs = _coconut_case_item_12.excluded  #329 (line in Coconut source)
            _coconut_where_excluded_0 = frozenset((toValue(_coconut_case_element_2, y) for y in xs))  #334 (line in Coconut source)
            _coconut_where_everything_0 = _all_of(_coconut_case_element_2)  #335 (line in Coconut source)
            return (ComplementSet(_coconut_where_excluded_0) if  #332 (line in Coconut source)
                _coconut_where_everything_0 is None  #331 (line in Coconut source)
                else frozenset(_coconut_where_everything_0) - _coconut_where_excluded_0)  #332 (line in Coconut source)

        _coconut_case_item_13 = x  #336 (line in Coconut source)
        if _coconut.isinstance(kind, KSet) and _coconut.bool():  #336 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #336 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, ArrayModel)  #336 (line in Coconut source)
            _coconut_case_element_3 = _coconut.data_fields_tuple(_coconut.fields_of(KSet)(kind))[0]  #337 (line in Coconut source)
            _coconut_case_default_0 = _coconut_case_item_13.default  #337 (line in Coconut source)
            # (what was written last comes first)
            _coconut_where_rest_0 = frozenset(  #340 (line in Coconut source)
                (toValue(_coconut_case_element_3, k) for k, _ in _coconut_case_x_16.assocs if _coconut_case_x_16(k) != _coconut_case_default_0))  #341 (line in Coconut source)
            return (toValue(KSet(_coconut_case_element_3), ComplementSet(_coconut_where_rest_0)) if _coconut_case_default_0 else _coconut_where_rest_0)  #337 (line in Coconut source)

        _coconut_case_item_14 = x  #343 (line in Coconut source)
        if _coconut.isinstance(kind, KTuple) and _coconut.bool():  #343 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #343 (line in Coconut source)
            parts = _coconut.data_fields_tuple(_coconut.fields_of(KTuple)(kind))[0]  #343 (line in Coconut source)
            if len(_coconut_case_x_17) == len(parts):  #343 (line in Coconut source)
                return tuple(  #343 (line in Coconut source)
                    map(toValue, parts, _coconut_case_x_17))  #344 (line in Coconut source)
        _coconut_case_item_15 = x  #346 (line in Coconut source)
        if _coconut.isinstance(kind, KArray) and _coconut.bool():  #346 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, ArrayModel)  #346 (line in Coconut source)
            key = _coconut.data_fields_tuple(_coconut.fields_of(KArray)(kind))[0]  #346 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(KArray)(kind))[1]  #346 (line in Coconut source)
            assocs = _coconut_case_item_15.assocs  #346 (line in Coconut source)
            _coconut_case_default_1 = _coconut_case_item_15.default  #346 (line in Coconut source)
            return _array_model(  #346 (line in Coconut source)
                [(toValue(key, k), toValue(value, v)) for k, v in assocs],  #347 (line in Coconut source)
                toValue(value, _coconut_case_default_1))  #348 (line in Coconut source)
        _coconut_case_item_16 = x  #350 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(_Enum, _coconut.typing.cast(_Enum, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #350 (line in Coconut source)
        if _coconut.isinstance(kind, KADT) and _coconut.bool():  #350 (line in Coconut source)
            _coconut_case_x_18 = _coconut_sentinel  #350 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_16, _coconut_case_instance_9)  #350 (line in Coconut source)
            tp = _coconut.data_fields_tuple(_coconut.fields_of(KADT)(kind))[1]  #350 (line in Coconut source)
            if (isinstance)(_coconut_case_x_18, tp):  #350 (line in Coconut source)
                return _coconut_case_x_18  #350 (line in Coconut source)
        if _coconut.isinstance(kind, KADT):  #351 (line in Coconut source)
            _coconut_case_kind_0 = _coconut_case_x_19 = _coconut_sentinel  #351 (line in Coconut source)
            return _to_data(_coconut_case_kind_0, _coconut_case_x_19)  #351 (line in Coconut source)
        _coconut_case_kind_1 = _coconut_case_x_20 = _coconut_sentinel  #352 (line in Coconut source)
        return _no_literal(_coconut_case_kind_1, _coconut_case_x_20)  #352 (line in Coconut source)


else:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    @_coconut_match_params('0 kind, x', {"kind": 'Kind', "x": 'T.Any', "return": 'T.Any'})  #307 (line in Coconut source)
    def toValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #307 (line in Coconut source)
        """A value as the type that a kind is for: a Word8 from an int, or a tuple from a list."""  #307 (line in Coconut source)
        while True:  #307 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #307 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #307 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #307 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #307 (line in Coconut source)
            if not TYPE_CHECKING:  #307 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_temp_6 = _coconut_sentinel  #307 (line in Coconut source)
            if not _coconut_match_check_1:  #310 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #310 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #310 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #310 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, KBool if TYPE_CHECKING or _coconut_type(KBool) is _coconut_type else _coconut_checkable(KBool)):  #310 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, KBool, 'KBool', 0)  # type: _coconut_matched_fields  #310 (line in Coconut source)
                        if (_coconut_match_temp_9 is not None) and ((_coconut.isinstance)(_coconut_match_temp_8, bool)):  #310 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_8  #310 (line in Coconut source)
                            if not _coconut_match_kwargs:  #310 (line in Coconut source)
                                _coconut_match_check_1 = True  #310 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #310 (line in Coconut source)
                            _coconut_match_check_1 = None  #310 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_7, KBool, 'KBool', 0, ())  #310 (line in Coconut source)
                if _coconut_match_check_1:  #310 (line in Coconut source)
                    x = _coconut_match_set_name_x  #310 (line in Coconut source)

                    return x  #310 (line in Coconut source)

            if not _coconut_match_check_1:  #311 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #311 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #311 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #311 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, KBounded if TYPE_CHECKING or _coconut_type(KBounded) is _coconut_type else _coconut_checkable(KBounded)):  #311 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #311 (line in Coconut source)
                            _coconut_match_set_name_signed = _coconut_match_temp_12[0]  #311 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_12[1]  #311 (line in Coconut source)
                            if (_coconut.isinstance)(_coconut_match_temp_11, int):  #311 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_11  #311 (line in Coconut source)
                                if not _coconut_match_kwargs:  #311 (line in Coconut source)
                                    _coconut_match_check_1 = True  #311 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #311 (line in Coconut source)
                            _coconut_match_check_1 = None  #311 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_10, KBounded, 'KBounded', 2, ())  #311 (line in Coconut source)
                if _coconut_match_check_1:  #311 (line in Coconut source)
                    signed = _coconut_match_set_name_signed  #311 (line in Coconut source)
                    size = _coconut_match_set_name_size  #311 (line in Coconut source)
                    x = _coconut_match_set_name_x  #311 (line in Coconut source)

                    if type(x) is sized(signed, size):  #312 (line in Coconut source)
                        return x  #312 (line in Coconut source)
                    return _coconut_tail_call_of(sized(signed, size))(int(x))  #312 (line in Coconut source)

            if not _coconut_match_check_1:  #314 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #314 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #314 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #314 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, KUnbounded if TYPE_CHECKING or _coconut_type(KUnbounded) is _coconut_type else _coconut_checkable(KUnbounded)):  #314 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, KUnbounded, 'KUnbounded', 0)  # type: _coconut_matched_fields  #314 (line in Coconut source)
                        if (_coconut_match_temp_15 is not None) and ((_coconut.isinstance)(_coconut_match_temp_14, int)):  #314 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_14  #314 (line in Coconut source)
                            if not _coconut_match_kwargs:  #314 (line in Coconut source)
                                _coconut_match_check_1 = True  #314 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #314 (line in Coconut source)
                            _coconut_match_check_1 = None  #314 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_13, KUnbounded, 'KUnbounded', 0, ())  #314 (line in Coconut source)
                if _coconut_match_check_1:  #314 (line in Coconut source)
                    x = _coconut_match_set_name_x  #314 (line in Coconut source)

                    return int(x)  #314 (line in Coconut source)

            if not _coconut_match_check_1:  #315 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #315 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #315 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #315 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, KReal if TYPE_CHECKING or _coconut_type(KReal) is _coconut_type else _coconut_checkable(KReal)):  #315 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_16, KReal, 'KReal', 0)  # type: _coconut_matched_fields  #315 (line in Coconut source)
                        if (_coconut_match_temp_5 is not None) and ((isinstance)(_coconut_match_temp_17, (int, Fraction))):  #315 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_17  #315 (line in Coconut source)
                            if not _coconut_match_kwargs:  #315 (line in Coconut source)
                                _coconut_match_check_1 = True  #315 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #315 (line in Coconut source)
                            _coconut_match_check_1 = None  #315 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_16, KReal, 'KReal', 0, ())  #315 (line in Coconut source)
                if _coconut_match_check_1:  #315 (line in Coconut source)
                    x = _coconut_match_set_name_x  #315 (line in Coconut source)

                    return _coconut_tail_call_of(Fraction)(x)  #315 (line in Coconut source)

            if not _coconut_match_check_1:  #316 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #316 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #316 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #316 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #316 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_5 is _coconut_match_temp_18 or _coconut.isinstance(_coconut_match_temp_18, KReal if TYPE_CHECKING or _coconut_type(KReal) is _coconut_type else _coconut_checkable(KReal))):  #316 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, KReal, 'KReal', 0) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #316 (line in Coconut source)
                        if (_coconut_match_temp_20 is not None) and ((_coconut.isinstance)(_coconut_match_temp_19, (float, AlgReal))):  #316 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_19  #316 (line in Coconut source)
                            if not _coconut_match_kwargs:  #316 (line in Coconut source)
                                _coconut_match_check_1 = True  #316 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #316 (line in Coconut source)
                            _coconut_match_check_1 = None  #316 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_18, KReal, 'KReal', 0, ())  #316 (line in Coconut source)
                if _coconut_match_check_1:  #316 (line in Coconut source)
                    x = _coconut_match_set_name_x  #316 (line in Coconut source)

                    if (_coconut.isinstance)(x, float):  #317 (line in Coconut source)
                        return _coconut_tail_call_of(Fraction)(repr(x))  #317 (line in Coconut source)
                    return x  #317 (line in Coconut source)

            if not _coconut_match_check_1:  #319 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #319 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #319 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #319 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #319 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, KFloat if TYPE_CHECKING or _coconut_type(KFloat) is _coconut_type else _coconut_checkable(KFloat)):  #319 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, KFloat, 'KFloat', 0)  # type: _coconut_matched_fields  #319 (line in Coconut source)
                        if (_coconut_match_temp_23 is not None) and ((isinstance)(_coconut_match_temp_22, (int, float, Fraction))):  #319 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_22  #319 (line in Coconut source)
                            if not _coconut_match_kwargs:  #319 (line in Coconut source)
                                _coconut_match_check_1 = True  #319 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #319 (line in Coconut source)
                            _coconut_match_check_1 = None  #319 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_21, KFloat, 'KFloat', 0, ())  #319 (line in Coconut source)
                if _coconut_match_check_1:  #319 (line in Coconut source)
                    x = _coconut_match_set_name_x  #319 (line in Coconut source)

                    return _coconut_tail_call_of(Float)(x)  #319 (line in Coconut source)

            if not _coconut_match_check_1:  #320 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #320 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #320 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #320 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #320 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, KDouble if TYPE_CHECKING or _coconut_type(KDouble) is _coconut_type else _coconut_checkable(KDouble)):  #320 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, KDouble, 'KDouble', 0)  # type: _coconut_matched_fields  #320 (line in Coconut source)
                        if (_coconut_match_temp_26 is not None) and ((isinstance)(_coconut_match_temp_25, (int, float, Fraction))):  #320 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_25  #320 (line in Coconut source)
                            if not _coconut_match_kwargs:  #320 (line in Coconut source)
                                _coconut_match_check_1 = True  #320 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #320 (line in Coconut source)
                            _coconut_match_check_1 = None  #320 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_24, KDouble, 'KDouble', 0, ())  #320 (line in Coconut source)
                if _coconut_match_check_1:  #320 (line in Coconut source)
                    x = _coconut_match_set_name_x  #320 (line in Coconut source)

                    return float(x)  #320 (line in Coconut source)

            if not _coconut_match_check_1:  #321 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #321 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #321 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #321 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #321 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)):  #321 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                        if (_coconut_match_temp_29 is not None) and ((_coconut.isinstance)(_coconut_match_temp_28, str)):  #321 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_28  #321 (line in Coconut source)
                            if not _coconut_match_kwargs:  #321 (line in Coconut source)
                                _coconut_match_check_1 = True  #321 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #321 (line in Coconut source)
                            _coconut_match_check_1 = None  #321 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_27, KChar, 'KChar', 0, ())  #321 (line in Coconut source)
                if _coconut_match_check_1:  #321 (line in Coconut source)
                    x = _coconut_match_set_name_x  #321 (line in Coconut source)
                    if len(x) == 1:  #321 (line in Coconut source)

                        return x  #321 (line in Coconut source)
                    else:  #321 (line in Coconut source)
                        _coconut_match_check_1 = False  #321 (line in Coconut source)

            if not _coconut_match_check_1:  #322 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #322 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #322 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #322 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #322 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, KString if TYPE_CHECKING or _coconut_type(KString) is _coconut_type else _coconut_checkable(KString)):  #322 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, KString, 'KString', 0)  # type: _coconut_matched_fields  #322 (line in Coconut source)
                        if (_coconut_match_temp_32 is not None) and ((_coconut.isinstance)(_coconut_match_temp_31, str)):  #322 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_31  #322 (line in Coconut source)
                            if not _coconut_match_kwargs:  #322 (line in Coconut source)
                                _coconut_match_check_1 = True  #322 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #322 (line in Coconut source)
                            _coconut_match_check_1 = None  #322 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_30, KString, 'KString', 0, ())  #322 (line in Coconut source)
                if _coconut_match_check_1:  #322 (line in Coconut source)
                    x = _coconut_match_set_name_x  #322 (line in Coconut source)

                    return x  #322 (line in Coconut source)

            if not _coconut_match_check_1:  #323 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #323 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #323 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #323 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #323 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, KList if TYPE_CHECKING or _coconut_type(KList) is _coconut_type else _coconut_checkable(KList)):  #323 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, KList, 'KList', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #323 (line in Coconut source)
                            _coconut_match_set_name_element = _coconut_match_temp_35[0]  #323 (line in Coconut source)
                            if (_coconut.isinstance)(_coconut_match_temp_34, (list, tuple, str)):  #323 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_34  #323 (line in Coconut source)
                                if not _coconut_match_kwargs:  #323 (line in Coconut source)
                                    _coconut_match_check_1 = True  #323 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #323 (line in Coconut source)
                            _coconut_match_check_1 = None  #323 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_33, KList, 'KList', 1, ())  #323 (line in Coconut source)
                if _coconut_match_check_1:  #323 (line in Coconut source)
                    element = _coconut_match_set_name_element  #323 (line in Coconut source)
                    x = _coconut_match_set_name_x  #323 (line in Coconut source)

                    return tuple(  #323 (line in Coconut source)
                        (toValue(element, y) for y in x))  #324 (line in Coconut source)

            if not _coconut_match_check_1:  #326 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #326 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #326 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #326 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #326 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, KSet if TYPE_CHECKING or _coconut_type(KSet) is _coconut_type else _coconut_checkable(KSet)):  #326 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_36, KSet, 'KSet', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #326 (line in Coconut source)
                            _coconut_match_set_name_element = _coconut_match_temp_6[0]  #326 (line in Coconut source)
                            if (_coconut.isinstance)(_coconut_match_temp_37, (set, frozenset)):  #326 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_37  #326 (line in Coconut source)
                                if not _coconut_match_kwargs:  #326 (line in Coconut source)
                                    _coconut_match_check_1 = True  #326 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #326 (line in Coconut source)
                            _coconut_match_check_1 = None  #326 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_36, KSet, 'KSet', 1, ())  #326 (line in Coconut source)
                if _coconut_match_check_1:  #326 (line in Coconut source)
                    element = _coconut_match_set_name_element  #326 (line in Coconut source)
                    x = _coconut_match_set_name_x  #326 (line in Coconut source)

                    return frozenset(  #326 (line in Coconut source)
                        (toValue(element, y) for y in x))  #327 (line in Coconut source)

            if not _coconut_match_check_1:  #329 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #329 (line in Coconut source)
                if _coconut_match_args_len == 2:  #329 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #329 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1]  #329 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_6 is _coconut_match_temp_38 or _coconut.isinstance(_coconut_match_temp_38, KSet if TYPE_CHECKING or _coconut_type(KSet) is _coconut_type else _coconut_checkable(KSet)))) and (_coconut.isinstance(_coconut_match_temp_39, ComplementSet)):  #329 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, KSet, 'KSet', 1) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_match_temp_38 else _coconut_match_temp_38  # type: _coconut_matched_fields  #329 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is ComplementSet and _coconut.len(_coconut_match_temp_39) == 1 else _coconut_match_data_fields(_coconut_match_temp_39, ComplementSet, 'ComplementSet', 1)  #329 (line in Coconut source)
                        if (_coconut_match_temp_40 is not None) and (_coconut_match_temp_41 is not None):  #329 (line in Coconut source)
                            _coconut_match_set_name_element = _coconut_match_temp_40[0]  #329 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_41[0]  #329 (line in Coconut source)
                            if not _coconut_match_kwargs:  #329 (line in Coconut source)
                                _coconut_match_check_1 = True  #329 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #329 (line in Coconut source)
                            _coconut_match_check_1 = None  #329 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_38, KSet, 'KSet', 1, ())  #329 (line in Coconut source)
                if _coconut_match_check_1:  #329 (line in Coconut source)
                    element = _coconut_match_set_name_element  #329 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #329 (line in Coconut source)

                    _coconut_where_excluded_0 = frozenset((toValue(element, y) for y in xs))  #334 (line in Coconut source)
                    _coconut_where_everything_0 = _all_of(element)  #335 (line in Coconut source)
                    return (ComplementSet(_coconut_where_excluded_0) if  #332 (line in Coconut source)
                        _coconut_where_everything_0 is None  #331 (line in Coconut source)
                        else frozenset(_coconut_where_everything_0) - _coconut_where_excluded_0)  #332 (line in Coconut source)


            if not _coconut_match_check_1:  #336 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #336 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #336 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #336 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #336 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_6 is _coconut_match_temp_42 or _coconut.isinstance(_coconut_match_temp_42, KSet if TYPE_CHECKING or _coconut_type(KSet) is _coconut_type else _coconut_checkable(KSet)))) and (_coconut.isinstance(_coconut_match_temp_43, ArrayModel)):  #336 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, KSet, 'KSet', 1) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_match_temp_42 else _coconut_match_temp_42  # type: _coconut_matched_fields  #336 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_43  #336 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is ArrayModel and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, ArrayModel, 'ArrayModel', 2)  #336 (line in Coconut source)
                        if (_coconut_match_temp_44 is not None) and (_coconut_match_temp_45 is not None):  #336 (line in Coconut source)
                            _coconut_match_set_name_element = _coconut_match_temp_44[0]  #336 (line in Coconut source)
                            _coconut_match_set_name_default = _coconut_match_temp_45[1]  #336 (line in Coconut source)
                            if not _coconut_match_kwargs:  #336 (line in Coconut source)
                                _coconut_match_check_1 = True  #336 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #336 (line in Coconut source)
                            _coconut_match_check_1 = None  #336 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_42, KSet, 'KSet', 1, ())  #336 (line in Coconut source)
                if _coconut_match_check_1:  #336 (line in Coconut source)
                    element = _coconut_match_set_name_element  #336 (line in Coconut source)
                    x = _coconut_match_set_name_x  #336 (line in Coconut source)
                    default = _coconut_match_set_name_default  #336 (line in Coconut source)


                    _coconut_where_rest_0 = frozenset(  #340 (line in Coconut source)
                        (toValue(element, k) for k, _ in x.assocs if x(k) != default))  #341 (line in Coconut source)
                    if default:  #337 (line in Coconut source)
                        try:  #337 (line in Coconut source)
                            _coconut_tre_check_0 = toValue is _coconut_recursive_func_0  #337 (line in Coconut source)
                        except _coconut.NameError:  #337 (line in Coconut source)
                            _coconut_tre_check_0 = False  #337 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #337 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #336 (line in Coconut source)
                                KSet(element), ComplementSet(_coconut_where_rest_0),), {}  #337 (line in Coconut source)
                            continue  #336 (line in Coconut source)
                        else:  #337 (line in Coconut source)
                            return _coconut_tail_call_of(toValue)(KSet(element), ComplementSet(_coconut_where_rest_0))  #337 (line in Coconut source)
                    return _coconut_where_rest_0  #337 (line in Coconut source)


            if not _coconut_match_check_1:  #343 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #343 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #343 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0]  #343 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #343 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_46, KTuple if TYPE_CHECKING or _coconut_type(KTuple) is _coconut_type else _coconut_checkable(KTuple)):  #343 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #343 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #343 (line in Coconut source)
                            _coconut_match_set_name_parts = _coconut_match_temp_48[0]  #343 (line in Coconut source)
                            if (_coconut.isinstance)(_coconut_match_temp_47, (tuple, list)):  #343 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_47  #343 (line in Coconut source)
                                if not _coconut_match_kwargs:  #343 (line in Coconut source)
                                    _coconut_match_check_1 = True  #343 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #343 (line in Coconut source)
                            _coconut_match_check_1 = None  #343 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_46, KTuple, 'KTuple', 1, ())  #343 (line in Coconut source)
                if _coconut_match_check_1:  #343 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #343 (line in Coconut source)
                    x = _coconut_match_set_name_x  #343 (line in Coconut source)
                    if len(x) == len(parts):  #343 (line in Coconut source)

                        return tuple(  #343 (line in Coconut source)
                            map(toValue, parts, x))  #344 (line in Coconut source)
                    else:  #343 (line in Coconut source)
                        _coconut_match_check_1 = False  #343 (line in Coconut source)

            if not _coconut_match_check_1:  #346 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #346 (line in Coconut source)
                if _coconut_match_args_len == 2:  #346 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[0]  #346 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[1]  #346 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_49, KArray if TYPE_CHECKING or _coconut_type(KArray) is _coconut_type else _coconut_checkable(KArray))) and (_coconut.isinstance(_coconut_match_temp_50, ArrayModel)):  #346 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_49, KArray, 'KArray', 2)  # type: _coconut_matched_fields  #346 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is ArrayModel and _coconut.len(_coconut_match_temp_50) == 2 else _coconut_match_data_fields(_coconut_match_temp_50, ArrayModel, 'ArrayModel', 2)  #346 (line in Coconut source)
                        if (_coconut_match_temp_51 is not None) and (_coconut_match_temp_52 is not None):  #346 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_51[0]  #346 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_51[1]  #346 (line in Coconut source)
                            _coconut_match_set_name_assocs = _coconut_match_temp_52[0]  #346 (line in Coconut source)
                            _coconut_match_set_name_default = _coconut_match_temp_52[1]  #346 (line in Coconut source)
                            if not _coconut_match_kwargs:  #346 (line in Coconut source)
                                _coconut_match_check_1 = True  #346 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #346 (line in Coconut source)
                            _coconut_match_check_1 = None  #346 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_49, KArray, 'KArray', 2, ())  #346 (line in Coconut source)
                if _coconut_match_check_1:  #346 (line in Coconut source)
                    key = _coconut_match_set_name_key  #346 (line in Coconut source)
                    value = _coconut_match_set_name_value  #346 (line in Coconut source)
                    assocs = _coconut_match_set_name_assocs  #346 (line in Coconut source)
                    default = _coconut_match_set_name_default  #346 (line in Coconut source)

                    return _coconut_tail_call_of(_array_model)(  #346 (line in Coconut source)
                        [(toValue(key, k), toValue(value, v)) for k, v in assocs],  #347 (line in Coconut source)
                        toValue(value, default))  #348 (line in Coconut source)

            if not _coconut_match_check_1:  #350 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #350 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[0]  #350 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #350 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, KADT if TYPE_CHECKING or _coconut_type(KADT) is _coconut_type else _coconut_checkable(KADT)):  #350 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_53, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #350 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #350 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_55[1]  #350 (line in Coconut source)
                            if (isinstance)(_coconut_match_temp_54, _Enum):  #350 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_54  #350 (line in Coconut source)
                                if not _coconut_match_kwargs:  #350 (line in Coconut source)
                                    _coconut_match_check_1 = True  #350 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #350 (line in Coconut source)
                            _coconut_match_check_1 = None  #350 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_53, KADT, 'KADT', 3, ())  #350 (line in Coconut source)
                if _coconut_match_check_1:  #350 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #350 (line in Coconut source)
                    x = _coconut_match_set_name_x  #350 (line in Coconut source)
                    if (isinstance)(x, tp):  #350 (line in Coconut source)

                        return x  #350 (line in Coconut source)
                    else:  #350 (line in Coconut source)
                        _coconut_match_check_1 = False  #350 (line in Coconut source)

            if not _coconut_match_check_1:  #351 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #351 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #351 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #351 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #351 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, KADT if TYPE_CHECKING or _coconut_type(KADT) is _coconut_type else _coconut_checkable(KADT)):  #351 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_56  #351 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_56, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #351 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_57  #351 (line in Coconut source)
                        if _coconut_match_temp_58 is not None:  #351 (line in Coconut source)
                            if not _coconut_match_kwargs:  #351 (line in Coconut source)
                                _coconut_match_check_1 = True  #351 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_58 is None:  #351 (line in Coconut source)
                            _coconut_match_check_1 = None  #351 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_56, KADT, 'KADT', 3, ())  #351 (line in Coconut source)
                if _coconut_match_check_1:  #351 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #351 (line in Coconut source)
                    x = _coconut_match_set_name_x  #351 (line in Coconut source)

                    return _coconut_tail_call_of(_to_data)(kind, x)  #351 (line in Coconut source)

            if not _coconut_match_check_1:  #352 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #352 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #352 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #352 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #352 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_59  #352 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_60  #352 (line in Coconut source)
                    if not _coconut_match_kwargs:  #352 (line in Coconut source)
                        _coconut_match_check_1 = True  #352 (line in Coconut source)
                if _coconut_match_check_1:  #352 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #352 (line in Coconut source)
                    x = _coconut_match_set_name_x  #352 (line in Coconut source)

                    return _coconut_tail_call_of(_no_literal)(kind, x)  #352 (line in Coconut source)



            if not _coconut_match_check_1:  #307 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toValue', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #307 (line in Coconut source)
            return None  #307 (line in Coconut source)

    _coconut_recursive_func_0 = toValue  #307 (line in Coconut source)



def _all_of(kind: Kind) -> _coconut.typing.Optional[T.List[T.Any]]:  #355 (line in Coconut source)
    """Every value of a kind with only a few, so that each set of them has one representation."""  #356 (line in Coconut source)
    return [False, True] if kind == KBool() else (  #357 (line in Coconut source)
        [toValue(kind, con.make) for con in constructors(kind)]  #358 (line in Coconut source)
        if isEnumeration(kind)  #359 (line in Coconut source)
        else None)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #355 (line in Coconut source)


def _array_model(pairs: _coconut.typing.Sequence[T.Any], default: T.Any) -> ArrayModel:  #364 (line in Coconut source)
    """An array's values in an order of their own, so that equal arrays are equal."""  #365 (line in Coconut source)
    _coconut_where_known_0: T.Dict[T.Any, T.Any] = {k: v for k, v in reversed(list(pairs))}  #367 (line in Coconut source)
    _coconut_where_kept_0 = {k: v for k, v in _coconut_where_known_0.items() if v != default}  #368 (line in Coconut source)


    return ArrayModel(tuple(sorted(_coconut_where_kept_0.items(), key=repr)), default)  #366 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_array_model)  #364 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def _to_data(kind: Kind, x: T.Any) -> T.Any:  #371 (line in Coconut source)
    made = x() if (_coconut.isinstance)(x, type) else x  #372 (line in Coconut source)
    found = [con for con in constructors(kind) if type(made) is con.make]  #373 (line in Coconut source)
    if not found:  #374 (line in Coconut source)
        return _coconut_tail_call_of(_no_literal)(kind, x)  #375 (line in Coconut source)
    con = found[0]  #376 (line in Coconut source)
    return _coconut_tail_call_of(con.make)(*(  #377 (line in Coconut source)
        toValue(field, y) for (_, field), y in zip(con.fields, tuple(made))))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_data)  #371 (line in Coconut source)


def _no_literal(kind: Kind, x: T.Any) -> T.Any:  #382 (line in Coconut source)
    raise SBVTypeError(f"{x!r} isn't a value of an {symbolicKind(kind)}")  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_literal)  #382 (line in Coconut source)


class AlgReal(_coconut.NamedTuple("AlgReal", [("definition", 'str'), ("approximation", 'Fraction')])):  #386 (line in Coconut source)
    """
    data AlgReal
    -- a real number that has no fraction, such as a square root, which only some solvers find:
    --  what it's a solution of, and roughly how much it is
    """  #391 (line in Coconut source)

    __slots__ = ()  #386 (line in Coconut source)
    _coconut_is_data = True  #386 (line in Coconut source)
    __match_args__ = ('definition', 'approximation')  #386 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #386 (line in Coconut source)
    def __eq__(self, other):  #386 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #386 (line in Coconut source)
    def __hash__(self):  #386 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #386 (line in Coconut source)
    if not TYPE_CHECKING:  #386 (line in Coconut source)
        definition: str  #386 (line in Coconut source)
        approximation: Fraction  #386 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #386 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #386 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #386 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #386 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #386 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (definition, approximation,) = _coconut.data_field_getters(2)  #386 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #386 (line in Coconut source)

    def __show__(self) -> str:  #393 (line in Coconut source)
        return f"{self.definition} = {float(self.approximation)}..."  #393 (line in Coconut source)


    # What a literal is shown as:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('definition', 'approximation'))  #393 (line in Coconut source)

if TYPE_CHECKING:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    def showValue(kind: Kind, x: T.Any) -> str:  #399 (line in Coconut source)
        """A value as Haskell shows it, without its type."""  #399 (line in Coconut source)

        _coconut_case_fields_17 = _coconut_match_fields(None, KReal, 'KReal', 0)  # type: _coconut_matched_fields  #402 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, KArray, 'KArray', 2)  # type: _coconut_matched_fields  #403 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, KList, 'KList', 1)  # type: _coconut_matched_fields  #408 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, KSet, 'KSet', 1)  # type: _coconut_matched_fields  #409 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, KSet, 'KSet', 1)  # type: _coconut_matched_fields  #410 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, KSet, 'KSet', 1)  # type: _coconut_matched_fields  #411 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #412 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #413 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #416 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #417 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(KReal, _coconut.typing.cast(KReal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #402 (line in Coconut source)
        _coconut_case_item_17 = x  #402 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(Fraction, _coconut.typing.cast(Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #402 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_10) and _coconut.bool():  #402 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_17, _coconut_case_instance_11)  #402 (line in Coconut source)
            _coconut_case_x_21 = _coconut_case_item_17  #402 (line in Coconut source)
            return showReal(_coconut_case_x_21)  #402 (line in Coconut source)
        _coconut_case_item_18 = x  #403 (line in Coconut source)
        if _coconut.isinstance(kind, KArray) and _coconut.bool():  #403 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_18, ArrayModel)  #403 (line in Coconut source)
            key = _coconut.data_fields_tuple(_coconut.fields_of(KArray)(kind))[0]  #403 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(KArray)(kind))[1]  #403 (line in Coconut source)
            assocs = _coconut_case_item_18.assocs  #403 (line in Coconut source)
            default = _coconut_case_item_18.default  #403 (line in Coconut source)
            _coconut_where_pairs_0 = ",".join(  #404 (line in Coconut source)
                [f"({showValue(key, k)},{showValue(value, v)})" for k, v in assocs])  #405 (line in Coconut source)
            _coconut_where_last_0 = showValue(value, default)  #407 (line in Coconut source)
            return f"([{_coconut_where_pairs_0}], {_coconut_where_last_0})"  #403 (line in Coconut source)

        if _coconut.isinstance(kind, KList):  #408 (line in Coconut source)
            _coconut_case_x_22 = _coconut_sentinel  #408 (line in Coconut source)
            _coconut_case_element_4 = _coconut.data_fields_tuple(_coconut.fields_of(KList)(kind))[0]  #408 (line in Coconut source)
            return f"[{','.join([showValue(_coconut_case_element_4, y) for y in _coconut_case_x_22])}]"  #408 (line in Coconut source)
        _coconut_case_item_19 = x  #409 (line in Coconut source)
        if _coconut.isinstance(kind, KSet) and _coconut.bool():  #409 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, ComplementSet)  #409 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_case_item_19.excluded  #409 (line in Coconut source)
            if not _coconut_case_xs_0:  #409 (line in Coconut source)
                return "U"  #409 (line in Coconut source)
        _coconut_case_item_20 = x  #410 (line in Coconut source)
        if _coconut.isinstance(kind, KSet) and _coconut.bool():  #410 (line in Coconut source)
            _coconut_case_kind_2 = _coconut_case_xs_1 = _coconut_sentinel  #410 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, ComplementSet)  #410 (line in Coconut source)
            return f"U - {showValue(_coconut_case_kind_2, _coconut_case_xs_1)}"  #410 (line in Coconut source)
        if _coconut.isinstance(kind, KSet):  #411 (line in Coconut source)
            _coconut_case_x_23 = _coconut_sentinel  #411 (line in Coconut source)
            _coconut_case_element_5 = _coconut.data_fields_tuple(_coconut.fields_of(KSet)(kind))[0]  #411 (line in Coconut source)
            return f"{{{','.join(sorted((showValue(_coconut_case_element_5, y) for y in _coconut_case_x_23)))}}}"  #411 (line in Coconut source)
        if _coconut.isinstance(kind, KTuple):  #412 (line in Coconut source)
            _coconut_case_x_24 = _coconut_sentinel  #412 (line in Coconut source)
            parts = _coconut.data_fields_tuple(_coconut.fields_of(KTuple)(kind))[0]  #412 (line in Coconut source)
            return f"({','.join(map(showValue, parts, _coconut_case_x_24))})"  #412 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(KChar, _coconut.typing.cast(KChar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #413 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_12):  #413 (line in Coconut source)
            _coconut_case_x_25 = _coconut_sentinel  #413 (line in Coconut source)
            return f"'{show(_coconut_case_x_25)[1:-1]}'" if _coconut_case_x_25 not in ("'", '"') else (  #413 (line in Coconut source)
                "'\"'" if _coconut_case_x_25 == '"' else "'\\''")  #414 (line in Coconut source)
        _coconut_case_item_21 = x  #416 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(_Enum, _coconut.typing.cast(_Enum, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #416 (line in Coconut source)
        if _coconut.isinstance(kind, KADT) and _coconut.bool():  #416 (line in Coconut source)
            _coconut_case_x_26 = _coconut_sentinel  #416 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_21, _coconut_case_instance_13)  #416 (line in Coconut source)
            return _coconut_case_x_26.name  #416 (line in Coconut source)
        if _coconut.isinstance(kind, KADT):  #417 (line in Coconut source)
            _coconut_case_kind_3 = _coconut_case_x_27 = _coconut_sentinel  #417 (line in Coconut source)
            _coconut_where_fields_0 = next((con.fields for con in constructors(_coconut_case_kind_3) if con.make is type(_coconut_case_x_27)))  #421 (line in Coconut source)
            return " ".join([  #417 (line in Coconut source)
                type(_coconut_case_x_27).__name__,  #418 (line in Coconut source)
                *(_as_argument(showValue(field, y)) for (_, field), y in zip(_coconut_where_fields_0, tuple(_coconut_case_x_27)))])  #419 (line in Coconut source)

        _coconut_case_x_28 = _coconut_sentinel  #422 (line in Coconut source)
        return (str)(showsPrec(0, _coconut_case_x_28)(""))  #422 (line in Coconut source)


else:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    @_coconut_match_params('0 kind, x', {"kind": 'Kind', "x": 'T.Any', "return": 'str'})  #399 (line in Coconut source)
    def showValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #399 (line in Coconut source)
        """A value as Haskell shows it, without its type."""  #399 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #399 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #399 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #399 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #399 (line in Coconut source)
        if not TYPE_CHECKING:  #399 (line in Coconut source)
            _coconut_match_temp_61 = _coconut_sentinel  #399 (line in Coconut source)
        if not _coconut_match_check_2:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #402 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #402 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #402 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #402 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, KReal if TYPE_CHECKING or _coconut_type(KReal) is _coconut_type else _coconut_checkable(KReal)):  #402 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_62, KReal, 'KReal', 0)  # type: _coconut_matched_fields  #402 (line in Coconut source)
                    if (_coconut_match_temp_64 is not None) and ((isinstance)(_coconut_match_temp_63, Fraction)):  #402 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_63  #402 (line in Coconut source)
                        if not _coconut_match_kwargs:  #402 (line in Coconut source)
                            _coconut_match_check_2 = True  #402 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_64 is None:  #402 (line in Coconut source)
                        _coconut_match_check_2 = None  #402 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_62, KReal, 'KReal', 0, ())  #402 (line in Coconut source)
            if _coconut_match_check_2:  #402 (line in Coconut source)
                x = _coconut_match_set_name_x  #402 (line in Coconut source)

                return _coconut_tail_call_of(showReal)(x)  #402 (line in Coconut source)

        if not _coconut_match_check_2:  #403 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #403 (line in Coconut source)
            if _coconut_match_args_len == 2:  #403 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #403 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1]  #403 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_65, KArray if TYPE_CHECKING or _coconut_type(KArray) is _coconut_type else _coconut_checkable(KArray))) and (_coconut.isinstance(_coconut_match_temp_66, ArrayModel)):  #403 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_65, KArray, 'KArray', 2)  # type: _coconut_matched_fields  #403 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is ArrayModel and _coconut.len(_coconut_match_temp_66) == 2 else _coconut_match_data_fields(_coconut_match_temp_66, ArrayModel, 'ArrayModel', 2)  #403 (line in Coconut source)
                    if (_coconut_match_temp_67 is not None) and (_coconut_match_temp_68 is not None):  #403 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_67[0]  #403 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_67[1]  #403 (line in Coconut source)
                        _coconut_match_set_name_assocs = _coconut_match_temp_68[0]  #403 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_68[1]  #403 (line in Coconut source)
                        if not _coconut_match_kwargs:  #403 (line in Coconut source)
                            _coconut_match_check_2 = True  #403 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #403 (line in Coconut source)
                        _coconut_match_check_2 = None  #403 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_65, KArray, 'KArray', 2, ())  #403 (line in Coconut source)
            if _coconut_match_check_2:  #403 (line in Coconut source)
                key = _coconut_match_set_name_key  #403 (line in Coconut source)
                value = _coconut_match_set_name_value  #403 (line in Coconut source)
                assocs = _coconut_match_set_name_assocs  #403 (line in Coconut source)
                default = _coconut_match_set_name_default  #403 (line in Coconut source)

                _coconut_where_pairs_0 = ",".join(  #404 (line in Coconut source)
                    [f"({showValue(key, k)},{showValue(value, v)})" for k, v in assocs])  #405 (line in Coconut source)
                _coconut_where_last_0 = showValue(value, default)  #407 (line in Coconut source)
                return f"([{_coconut_where_pairs_0}], {_coconut_where_last_0})"  #403 (line in Coconut source)


        if not _coconut_match_check_2:  #408 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #408 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #408 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #408 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #408 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_69, KList if TYPE_CHECKING or _coconut_type(KList) is _coconut_type else _coconut_checkable(KList)):  #408 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_69, KList, 'KList', 1)  # type: _coconut_matched_fields  #408 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_70  #408 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #408 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_71[0]  #408 (line in Coconut source)
                        if not _coconut_match_kwargs:  #408 (line in Coconut source)
                            _coconut_match_check_2 = True  #408 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_71 is None:  #408 (line in Coconut source)
                        _coconut_match_check_2 = None  #408 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_69, KList, 'KList', 1, ())  #408 (line in Coconut source)
            if _coconut_match_check_2:  #408 (line in Coconut source)
                element = _coconut_match_set_name_element  #408 (line in Coconut source)
                x = _coconut_match_set_name_x  #408 (line in Coconut source)

                return f"[{','.join([showValue(element, y) for y in x])}]"  #408 (line in Coconut source)

        if not _coconut_match_check_2:  #409 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #409 (line in Coconut source)
            if _coconut_match_args_len == 2:  #409 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #409 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1]  #409 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_72, KSet if TYPE_CHECKING or _coconut_type(KSet) is _coconut_type else _coconut_checkable(KSet))) and (_coconut.isinstance(_coconut_match_temp_73, ComplementSet)):  #409 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_72, KSet, 'KSet', 1)  # type: _coconut_matched_fields  #409 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is ComplementSet and _coconut.len(_coconut_match_temp_73) == 1 else _coconut_match_data_fields(_coconut_match_temp_73, ComplementSet, 'ComplementSet', 1)  #409 (line in Coconut source)
                    if (_coconut_match_temp_61 is not None) and (_coconut_match_temp_74 is not None):  #409 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_74[0]  #409 (line in Coconut source)
                        if not _coconut_match_kwargs:  #409 (line in Coconut source)
                            _coconut_match_check_2 = True  #409 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #409 (line in Coconut source)
                        _coconut_match_check_2 = None  #409 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_72, KSet, 'KSet', 1, ())  #409 (line in Coconut source)
            if _coconut_match_check_2:  #409 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #409 (line in Coconut source)
                if not xs:  #409 (line in Coconut source)

                    return "U"  #409 (line in Coconut source)
                else:  #409 (line in Coconut source)
                    _coconut_match_check_2 = False  #409 (line in Coconut source)

        if not _coconut_match_check_2:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #410 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #410 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #410 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0]  #410 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1]  #410 (line in Coconut source)
                if ((not TYPE_CHECKING and _coconut_match_temp_61 is _coconut_match_temp_75 or _coconut.isinstance(_coconut_match_temp_75, KSet if TYPE_CHECKING or _coconut_type(KSet) is _coconut_type else _coconut_checkable(KSet)))) and (_coconut.isinstance(_coconut_match_temp_76, ComplementSet)):  #410 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_75, KSet, 'KSet', 1) if TYPE_CHECKING or _coconut_match_temp_61 is not _coconut_match_temp_75 else _coconut_match_temp_75  # type: _coconut_matched_fields  #410 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is ComplementSet and _coconut.len(_coconut_match_temp_76) == 1 else _coconut_match_data_fields(_coconut_match_temp_76, ComplementSet, 'ComplementSet', 1)  #410 (line in Coconut source)
                    if (_coconut_match_temp_77 is not None) and (_coconut_match_temp_78 is not None):  #410 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_78[0]  #410 (line in Coconut source)
                        if not _coconut_match_kwargs:  #410 (line in Coconut source)
                            _coconut_match_check_2 = True  #410 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_77 is None:  #410 (line in Coconut source)
                        _coconut_match_check_2 = None  #410 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_75, KSet, 'KSet', 1, ())  #410 (line in Coconut source)
            if _coconut_match_check_2:  #410 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #410 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #410 (line in Coconut source)

                return f"U - {showValue(kind, xs)}"  #410 (line in Coconut source)

        if not _coconut_match_check_2:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #411 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #411 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0]  #411 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #411 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_61 is _coconut_match_temp_79 or _coconut.isinstance(_coconut_match_temp_79, KSet if TYPE_CHECKING or _coconut_type(KSet) is _coconut_type else _coconut_checkable(KSet))):  #411 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_79, KSet, 'KSet', 1) if TYPE_CHECKING or _coconut_match_temp_61 is not _coconut_match_temp_79 else _coconut_match_temp_79  # type: _coconut_matched_fields  #411 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_80  #411 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #411 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_81[0]  #411 (line in Coconut source)
                        if not _coconut_match_kwargs:  #411 (line in Coconut source)
                            _coconut_match_check_2 = True  #411 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_81 is None:  #411 (line in Coconut source)
                        _coconut_match_check_2 = None  #411 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_79, KSet, 'KSet', 1, ())  #411 (line in Coconut source)
            if _coconut_match_check_2:  #411 (line in Coconut source)
                element = _coconut_match_set_name_element  #411 (line in Coconut source)
                x = _coconut_match_set_name_x  #411 (line in Coconut source)

                return f"{{{','.join(sorted((showValue(element, y) for y in x)))}}}"  #411 (line in Coconut source)

        if not _coconut_match_check_2:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #412 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #412 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0]  #412 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #412 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_82, KTuple if TYPE_CHECKING or _coconut_type(KTuple) is _coconut_type else _coconut_checkable(KTuple)):  #412 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_82, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #412 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_83  #412 (line in Coconut source)
                    if _coconut_match_temp_84 is not None:  #412 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_84[0]  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_2 = True  #412 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_84 is None:  #412 (line in Coconut source)
                        _coconut_match_check_2 = None  #412 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_82, KTuple, 'KTuple', 1, ())  #412 (line in Coconut source)
            if _coconut_match_check_2:  #412 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #412 (line in Coconut source)
                x = _coconut_match_set_name_x  #412 (line in Coconut source)

                return f"({','.join(map(showValue, parts, x))})"  #412 (line in Coconut source)

        if not _coconut_match_check_2:  #413 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #413 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #413 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0]  #413 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #413 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_85, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)):  #413 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_fields(_coconut_match_temp_85, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #413 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_86  #413 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #413 (line in Coconut source)
                        if not _coconut_match_kwargs:  #413 (line in Coconut source)
                            _coconut_match_check_2 = True  #413 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_87 is None:  #413 (line in Coconut source)
                        _coconut_match_check_2 = None  #413 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_85, KChar, 'KChar', 0, ())  #413 (line in Coconut source)
            if _coconut_match_check_2:  #413 (line in Coconut source)
                x = _coconut_match_set_name_x  #413 (line in Coconut source)

                return f"'{show(x)[1:-1]}'" if x not in ("'", '"') else (  #413 (line in Coconut source)
                    "'\"'" if x == '"' else "'\\''")  #414 (line in Coconut source)

        if not _coconut_match_check_2:  #416 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #416 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #416 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0]  #416 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #416 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, KADT if TYPE_CHECKING or _coconut_type(KADT) is _coconut_type else _coconut_checkable(KADT)):  #416 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_fields(_coconut_match_temp_88, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #416 (line in Coconut source)
                    if (_coconut_match_temp_90 is not None) and ((isinstance)(_coconut_match_temp_89, _Enum)):  #416 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_89  #416 (line in Coconut source)
                        if not _coconut_match_kwargs:  #416 (line in Coconut source)
                            _coconut_match_check_2 = True  #416 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_90 is None:  #416 (line in Coconut source)
                        _coconut_match_check_2 = None  #416 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_88, KADT, 'KADT', 3, ())  #416 (line in Coconut source)
            if _coconut_match_check_2:  #416 (line in Coconut source)
                x = _coconut_match_set_name_x  #416 (line in Coconut source)

                return x.name  #416 (line in Coconut source)

        if not _coconut_match_check_2:  #417 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #417 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #417 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #417 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #417 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_91, KADT if TYPE_CHECKING or _coconut_type(KADT) is _coconut_type else _coconut_checkable(KADT)):  #417 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_91  #417 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_fields(_coconut_match_temp_91, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #417 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_92  #417 (line in Coconut source)
                    if _coconut_match_temp_93 is not None:  #417 (line in Coconut source)
                        if not _coconut_match_kwargs:  #417 (line in Coconut source)
                            _coconut_match_check_2 = True  #417 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_93 is None:  #417 (line in Coconut source)
                        _coconut_match_check_2 = None  #417 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_91, KADT, 'KADT', 3, ())  #417 (line in Coconut source)
            if _coconut_match_check_2:  #417 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #417 (line in Coconut source)
                x = _coconut_match_set_name_x  #417 (line in Coconut source)

                _coconut_where_fields_0 = next((con.fields for con in constructors(kind) if con.make is type(x)))  #421 (line in Coconut source)
                return " ".join([  #417 (line in Coconut source)
                    type(x).__name__,  #418 (line in Coconut source)
                    *(_as_argument(showValue(field, y)) for (_, field), y in zip(_coconut_where_fields_0, tuple(x)))])  #419 (line in Coconut source)


        if not _coconut_match_check_2:  #422 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #422 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #422 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #422 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_94  #422 (line in Coconut source)
                if not _coconut_match_kwargs:  #422 (line in Coconut source)
                    _coconut_match_check_2 = True  #422 (line in Coconut source)
            if _coconut_match_check_2:  #422 (line in Coconut source)
                x = _coconut_match_set_name_x  #422 (line in Coconut source)

                return (str)(showsPrec(0, x)(""))  #422 (line in Coconut source)



        if not _coconut_match_check_2:  #399 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showValue', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #399 (line in Coconut source)




def _as_argument(text: str) -> str:  #425 (line in Coconut source)
    return (f"({text})"  #426 (line in Coconut source)
        if text[0] not in "([{\"'" and (" " in text or text[0] == "-") else text)  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_argument)  #425 (line in Coconut source)


def showReal(x: Fraction) -> str:  #431 (line in Coconut source)
    """A real number's digits if there aren't infinitely many of them, and otherwise a fraction."""  #432 (line in Coconut source)
    _coconut_where_twos_0 = _times(2, x.denominator)  #436 (line in Coconut source)
    _coconut_where_fives_0 = _times(5, x.denominator)  #437 (line in Coconut source)
    _coconut_where_rest_1 = x.denominator // (2**_coconut_where_twos_0 * 5**_coconut_where_fives_0)  #438 (line in Coconut source)
    _coconut_where_places_0 = max(_coconut_where_twos_0, _coconut_where_fives_0, 1)  #439 (line in Coconut source)
    _coconut_where_digits_0 = str(abs(x.numerator) * 10**_coconut_where_places_0 // x.denominator).rjust(  #440 (line in Coconut source)
        _coconut_where_places_0 + 1, "0")  #441 (line in Coconut source)


    return f"{x.numerator} % {x.denominator}" if _coconut_where_rest_1 != 1 else (  #433 (line in Coconut source)
        ("-" if x < 0 else "") + f"{_coconut_where_digits_0[:-_coconut_where_places_0] or '0'}.{_coconut_where_digits_0[-_coconut_where_places_0:]}")  #434 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showReal)  #431 (line in Coconut source)


def _times(prime: int, n: int) -> int:  #445 (line in Coconut source)
    """How often a number can be divided by a prime."""  #446 (line in Coconut source)
    return 0 if n % prime else 1 + _times(prime, n // prime)  #447 (line in Coconut source)


# Operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times)  #445 (line in Coconut source)


TRUE: SBool = literalOf(KBool(), True)  #453 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #453 (line in Coconut source)
FALSE: SBool = literalOf(KBool(), False)  #454 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #454 (line in Coconut source)


if TYPE_CHECKING:  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def _equal(x: SBV[T.Any], y: SBV[T.Any]) -> SBool:  #457 (line in Coconut source)

        if (isinstance)(x.kind, (KFloat, KDouble)):  #459 (line in Coconut source)
            return make(  #459 (line in Coconut source)
                "fp.eq", None, (x, y), KBool())  #460 (line in Coconut source)
        return make("=", None, (x, y), KBool())  #462 (line in Coconut source)


else:  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'SBV[T.Any]', "y": 'SBV[T.Any]', "return": 'SBool'})  #457 (line in Coconut source)
    def _equal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #457 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #457 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #457 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #457 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #457 (line in Coconut source)
        if not _coconut_match_check_3:  #459 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #459 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #459 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #459 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #459 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_95  #459 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_96  #459 (line in Coconut source)
                if not _coconut_match_kwargs:  #459 (line in Coconut source)
                    _coconut_match_check_3 = True  #459 (line in Coconut source)
            if _coconut_match_check_3:  #459 (line in Coconut source)
                x = _coconut_match_set_name_x  #459 (line in Coconut source)
                y = _coconut_match_set_name_y  #459 (line in Coconut source)
                if (isinstance)(x.kind, (KFloat, KDouble)):  #459 (line in Coconut source)

                    return _coconut_tail_call_of(make)(  #459 (line in Coconut source)
                        "fp.eq", None, (x, y), KBool())  #460 (line in Coconut source)
                else:  #459 (line in Coconut source)
                    _coconut_match_check_3 = False  #459 (line in Coconut source)

        if not _coconut_match_check_3:  #462 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #462 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #462 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #462 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #462 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_97  #462 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_98  #462 (line in Coconut source)
                if not _coconut_match_kwargs:  #462 (line in Coconut source)
                    _coconut_match_check_3 = True  #462 (line in Coconut source)
            if _coconut_match_check_3:  #462 (line in Coconut source)
                x = _coconut_match_set_name_x  #462 (line in Coconut source)
                y = _coconut_match_set_name_y  #462 (line in Coconut source)

                return _coconut_tail_call_of(make)("=", None, (x, y), KBool())  #462 (line in Coconut source)



        if _coconut_match_check_3 is False:  #457 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _equal', _coconut_match_args, _coconut_match_kwargs)  #457 (line in Coconut source)




@_coconut_tco  #465 (line in Coconut source)
def sameAs(x: SBV[T.Any], y: SBV[T.Any]) -> SBool:  #465 (line in Coconut source)
    """Whether two values are the same object, which also holds for NaN, but not for 0 and -0."""  #466 (line in Coconut source)
    return _coconut_tail_call_of(make)("=", None, (x, y), KBool())  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sameAs)  #465 (line in Coconut source)


if TYPE_CHECKING:  #470 (line in Coconut source)
    @_coconut_tco  #470 (line in Coconut source)
    def compared(op: str, x: SBV[T.Any], y: SBV[T.Any]) -> SBool:  #470 (line in Coconut source)
        """x < y, or x <= y, for values of the same kind."""  #470 (line in Coconut source)

        if (isinstance)(x.kind, KTuple):  #473 (line in Coconut source)
            return _in_order(  #473 (line in Coconut source)
                op, _fields(x, 0), _fields(y, 0))  #474 (line in Coconut source)
        _coconut_case_x_29 = _coconut_sentinel  #476 (line in Coconut source)
        if (isinstance)(_coconut_case_x_29.kind, KADT):  #476 (line in Coconut source)
            return _data_in_order(op, _coconut_case_x_29, y)  #476 (line in Coconut source)
        _coconut_case_x_30 = _coconut_sentinel  #477 (line in Coconut source)
        if _coconut_case_x_30.kind == KBool():  #477 (line in Coconut source)
            return (~_coconut_case_x_30 & y if op == "<" else ~_coconut_case_x_30 | y)  #477 (line in Coconut source)
        _coconut_case_x_31 = _coconut_sentinel  #478 (line in Coconut source)
        if (isinstance)(_coconut_case_x_31.kind, _ORDERED):  #478 (line in Coconut source)
            return make(op, None, (_coconut_case_x_31, y), KBool())  #478 (line in Coconut source)
        return raise_kind(f"{symbolicKind(x.kind)} values have no order")  #479 (line in Coconut source)


else:  #470 (line in Coconut source)
    @_coconut_tco  #470 (line in Coconut source)
    @_coconut_match_params('0 op, x, y', {"op": 'str', "x": 'SBV[T.Any]', "y": 'SBV[T.Any]', "return": 'SBool'})  #470 (line in Coconut source)
    def compared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #470 (line in Coconut source)
        """x < y, or x <= y, for values of the same kind."""  #470 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #470 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #470 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #470 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #470 (line in Coconut source)
        if not _coconut_match_check_4:  #473 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #473 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #473 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #473 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #473 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #473 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_99  #473 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_100  #473 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_101  #473 (line in Coconut source)
                if not _coconut_match_kwargs:  #473 (line in Coconut source)
                    _coconut_match_check_4 = True  #473 (line in Coconut source)
            if _coconut_match_check_4:  #473 (line in Coconut source)
                op = _coconut_match_set_name_op  #473 (line in Coconut source)
                x = _coconut_match_set_name_x  #473 (line in Coconut source)
                y = _coconut_match_set_name_y  #473 (line in Coconut source)
                if (isinstance)(x.kind, KTuple):  #473 (line in Coconut source)

                    return _coconut_tail_call_of(_in_order)(  #473 (line in Coconut source)
                        op, _fields(x, 0), _fields(y, 0))  #474 (line in Coconut source)
                else:  #473 (line in Coconut source)
                    _coconut_match_check_4 = False  #473 (line in Coconut source)

        if not _coconut_match_check_4:  #476 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #476 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #476 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #476 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #476 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #476 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_102  #476 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_103  #476 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_104  #476 (line in Coconut source)
                if not _coconut_match_kwargs:  #476 (line in Coconut source)
                    _coconut_match_check_4 = True  #476 (line in Coconut source)
            if _coconut_match_check_4:  #476 (line in Coconut source)
                op = _coconut_match_set_name_op  #476 (line in Coconut source)
                x = _coconut_match_set_name_x  #476 (line in Coconut source)
                y = _coconut_match_set_name_y  #476 (line in Coconut source)
                if (isinstance)(x.kind, KADT):  #476 (line in Coconut source)

                    return _coconut_tail_call_of(_data_in_order)(op, x, y)  #476 (line in Coconut source)
                else:  #476 (line in Coconut source)
                    _coconut_match_check_4 = False  #476 (line in Coconut source)

        if not _coconut_match_check_4:  #477 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #477 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #477 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #477 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #477 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #477 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_105  #477 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_106  #477 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_107  #477 (line in Coconut source)
                if not _coconut_match_kwargs:  #477 (line in Coconut source)
                    _coconut_match_check_4 = True  #477 (line in Coconut source)
            if _coconut_match_check_4:  #477 (line in Coconut source)
                op = _coconut_match_set_name_op  #477 (line in Coconut source)
                x = _coconut_match_set_name_x  #477 (line in Coconut source)
                y = _coconut_match_set_name_y  #477 (line in Coconut source)
                if x.kind == KBool():  #477 (line in Coconut source)

                    return (~x & y if op == "<" else ~x | y)  #477 (line in Coconut source)
                else:  #477 (line in Coconut source)
                    _coconut_match_check_4 = False  #477 (line in Coconut source)

        if not _coconut_match_check_4:  #478 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #478 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #478 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #478 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #478 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #478 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_108  #478 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_109  #478 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_110  #478 (line in Coconut source)
                if not _coconut_match_kwargs:  #478 (line in Coconut source)
                    _coconut_match_check_4 = True  #478 (line in Coconut source)
            if _coconut_match_check_4:  #478 (line in Coconut source)
                op = _coconut_match_set_name_op  #478 (line in Coconut source)
                x = _coconut_match_set_name_x  #478 (line in Coconut source)
                y = _coconut_match_set_name_y  #478 (line in Coconut source)
                if (isinstance)(x.kind, _ORDERED):  #478 (line in Coconut source)

                    return _coconut_tail_call_of(make)(op, None, (x, y), KBool())  #478 (line in Coconut source)
                else:  #478 (line in Coconut source)
                    _coconut_match_check_4 = False  #478 (line in Coconut source)

        if not _coconut_match_check_4:  #479 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #479 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #479 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #479 (line in Coconut source)
                if not _coconut_match_kwargs:  #479 (line in Coconut source)
                    _coconut_match_check_4 = True  #479 (line in Coconut source)
            if _coconut_match_check_4:  #479 (line in Coconut source)
                x = _coconut_match_set_name_x  #479 (line in Coconut source)

                return _coconut_tail_call_of(raise_kind)(f"{symbolicKind(x.kind)} values have no order")  #479 (line in Coconut source)



        if _coconut_match_check_4 is False:  #470 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def compared', _coconut_match_args, _coconut_match_kwargs)  #470 (line in Coconut source)




_ORDERED = (KBounded, KUnbounded, KReal, KFloat, KDouble, KChar, KString)  #482 (line in Coconut source)


def raise_kind(message: str) -> T.Any:  #485 (line in Coconut source)
    raise SBVTypeError(message)  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raise_kind)  #485 (line in Coconut source)


def _fields(x: SBV[T.Any], con: int) -> T.List[SBV[T.Any]]:  #489 (line in Coconut source)
    """The fields of a value that's known to have been made with a constructor."""  #490 (line in Coconut source)
    return [field_of(x, con, i) for i in range(len(_kinds_of_fields(x.kind, con)))]  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields)  #489 (line in Coconut source)


if TYPE_CHECKING:  #494 (line in Coconut source)
    def _kinds_of_fields(kind: Kind, con: int) -> T.Tuple[Kind, ...]:  #494 (line in Coconut source)

        _coconut_case_fields_27 = _coconut_match_fields(None, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #496 (line in Coconut source)
        if _coconut.isinstance(kind, KTuple):  #496 (line in Coconut source)
            parts = _coconut.data_fields_tuple(_coconut.fields_of(KTuple)(kind))[0]  #496 (line in Coconut source)
            return parts  #496 (line in Coconut source)
        return tuple((field for _, field in constructors(kind)[con].fields))  #497 (line in Coconut source)


else:  #494 (line in Coconut source)
    @_coconut_match_params('0 kind, con', {"kind": 'Kind', "con": 'int', "return": 'T.Tuple[Kind, ...]'})  #494 (line in Coconut source)
    def _kinds_of_fields(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #494 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #494 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #494 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #494 (line in Coconut source)
        if not _coconut_match_check_5:  #496 (line in Coconut source)
            if _coconut_match_args_len == 2:  #496 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0]  #496 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_111, KTuple if TYPE_CHECKING or _coconut_type(KTuple) is _coconut_type else _coconut_checkable(KTuple)):  #496 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_fields(_coconut_match_temp_111, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #496 (line in Coconut source)
                    if _coconut_match_temp_112 is not None:  #496 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_112[0]  #496 (line in Coconut source)
                        if not _coconut_match_kwargs:  #496 (line in Coconut source)
                            _coconut_match_check_5 = True  #496 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_112 is None:  #496 (line in Coconut source)
                        _coconut_match_check_5 = None  #496 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_111, KTuple, 'KTuple', 1, ())  #496 (line in Coconut source)
            if _coconut_match_check_5:  #496 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #496 (line in Coconut source)

                return parts  #496 (line in Coconut source)

        if not _coconut_match_check_5:  #497 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)):  #497 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #497 (line in Coconut source)
                _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #497 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_113  #497 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_114  #497 (line in Coconut source)
                if not _coconut_match_kwargs:  #497 (line in Coconut source)
                    _coconut_match_check_5 = True  #497 (line in Coconut source)
            if _coconut_match_check_5:  #497 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #497 (line in Coconut source)
                con = _coconut_match_set_name_con  #497 (line in Coconut source)

                return tuple((field for _, field in constructors(kind)[con].fields))  #497 (line in Coconut source)



        if not _coconut_match_check_5:  #494 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _kinds_of_fields', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_2)  #494 (line in Coconut source)




@_coconut_tco  #500 (line in Coconut source)
def _in_order(op: str, xs: _coconut.typing.Sequence[SBV[T.Any]], ys: _coconut.typing.Sequence[SBV[T.Any]]) -> SBool:  #500 (line in Coconut source)
    """Lexicographic order."""  #501 (line in Coconut source)
    if not xs:  #502 (line in Coconut source)
        return _coconut_tail_call_of(literalOf)(KBool(), op == "<=")  #502 (line in Coconut source)
    if len(xs) == 1:  #503 (line in Coconut source)
        return _coconut_tail_call_of(compared)(op, xs[0], ys[0])  #503 (line in Coconut source)
    return compared("<", xs[0], ys[0]) | (  #504 (line in Coconut source)
            _equal(xs[0], ys[0]) & _in_order(op, xs[1:], ys[1:]))  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #500 (line in Coconut source)


def _data_in_order(op: str, x: SBV[T.Any], y: SBV[T.Any]) -> SBool:  #510 (line in Coconut source)
    """The order that Haskell derives: first by the constructors, then by their fields."""  #511 (line in Coconut source)
    _coconut_where_cons_0 = constructors(x.kind)  #519 (line in Coconut source)


    return reduce((_coconut.operator.or_), [  #512 (line in Coconut source)
        made_with(x, i) & (  #513 (line in Coconut source)
            reduce((_coconut.operator.or_), [made_with(y, j) for j in range(i + 1, len(_coconut_where_cons_0))], FALSE)  #514 (line in Coconut source)
            | (made_with(y, i) & _in_order(op, _fields(x, i), _fields(y, i))))  #515 (line in Coconut source)
        for i in range(len(_coconut_where_cons_0))])  #517 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data_in_order)  #510 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #522 (line in Coconut source)

@_coconut_tco  #523 (line in Coconut source)
def choose(test: SBool, yes: SBV[_coconut_typevar_A_4], no: SBV[_coconut_typevar_A_4]) -> SBV[_coconut_typevar_A_4]:  #522 (line in Coconut source)
    """One of two values, by a condition."""  #523 (line in Coconut source)
    return _coconut_tail_call_of(make)("ite", None, (test, yes, no), yes.kind)  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #522 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def made_with(x: SBV[T.Any], con: int) -> SBool:  #527 (line in Coconut source)
    """Whether a value of a data type was made with one of its constructors, by its number."""  #528 (line in Coconut source)
    return _coconut_tail_call_of(make)("is", con, (x,), KBool())  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(made_with)  #527 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def field_of(x: SBV[T.Any], con: int, n: int) -> SBV[T.Any]:  #532 (line in Coconut source)
    """One of the fields of a constructor, or of the parts of a tuple."""  #533 (line in Coconut source)
    return _coconut_tail_call_of(make)("get", (con, n), (x,), _kinds_of_fields(x.kind, con)[n])  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field_of)  #532 (line in Coconut source)


@_coconut_tco  #537 (line in Coconut source)
def construct(kind: Kind, con: int, args: _coconut.typing.Iterable[SBV[T.Any]]) -> SBV[T.Any]:  #537 (line in Coconut source)
    """A value of a data type, from a constructor and its fields; or a tuple."""  #538 (line in Coconut source)
    return _coconut_tail_call_of(make)("make", con, tuple(args), kind)  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(construct)  #537 (line in Coconut source)


@_coconut_tco  #542 (line in Coconut source)
def _arithmetic(op: str, x: SBV[T.Any], other: T.Any) -> SBV[T.Any]:  #542 (line in Coconut source)
    if not (isinstance)(x.kind, _NUMBERS):  #543 (line in Coconut source)
        raise SBVTypeError(f"there's no arithmetic for {symbolicKind(x.kind)} values")  #544 (line in Coconut source)
    return _coconut_tail_call_of(make)(op, None, (x, lifted(x.kind, other)), x.kind)  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arithmetic)  #542 (line in Coconut source)


_NUMBERS = (KBounded, KUnbounded, KReal, KFloat, KDouble)  #548 (line in Coconut source)


if TYPE_CHECKING:  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    def _divided(x: SBV[T.Any], y: SBV[T.Any]) -> SBV[T.Any]:  #551 (line in Coconut source)

        if x.kind == KReal():  #553 (line in Coconut source)
            return choose(  #553 (line in Coconut source)
                _equal(y, literalOf(KReal(), 0)),  #554 (line in Coconut source)
                literalOf(KReal(), 0),  #555 (line in Coconut source)
                make("/", None, (x, y), KReal()))  #556 (line in Coconut source)
        if (isinstance)(x.kind, (KFloat, KDouble)):  #558 (line in Coconut source)
            return make("/", None, (x, y), x.kind)  #558 (line in Coconut source)
        return raise_kind(  #559 (line in Coconut source)
            f"there's no / for {symbolicKind(x.kind)} values: use sDiv and sMod, or sQuot and sRem")  #560 (line in Coconut source)


else:  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'SBV[T.Any]', "y": 'SBV[T.Any]', "return": 'SBV[T.Any]'})  #551 (line in Coconut source)
    def _divided(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #551 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #551 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #551 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #551 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #551 (line in Coconut source)
        if not _coconut_match_check_6:  #553 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #553 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #553 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #553 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #553 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_115  #553 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_116  #553 (line in Coconut source)
                if not _coconut_match_kwargs:  #553 (line in Coconut source)
                    _coconut_match_check_6 = True  #553 (line in Coconut source)
            if _coconut_match_check_6:  #553 (line in Coconut source)
                x = _coconut_match_set_name_x  #553 (line in Coconut source)
                y = _coconut_match_set_name_y  #553 (line in Coconut source)
                if x.kind == KReal():  #553 (line in Coconut source)

                    return _coconut_tail_call_of(choose)(  #553 (line in Coconut source)
                        _equal(y, literalOf(KReal(), 0)),  #554 (line in Coconut source)
                        literalOf(KReal(), 0),  #555 (line in Coconut source)
                        make("/", None, (x, y), KReal()))  #556 (line in Coconut source)
                else:  #553 (line in Coconut source)
                    _coconut_match_check_6 = False  #553 (line in Coconut source)

        if not _coconut_match_check_6:  #558 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #558 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #558 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #558 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #558 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_117  #558 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_118  #558 (line in Coconut source)
                if not _coconut_match_kwargs:  #558 (line in Coconut source)
                    _coconut_match_check_6 = True  #558 (line in Coconut source)
            if _coconut_match_check_6:  #558 (line in Coconut source)
                x = _coconut_match_set_name_x  #558 (line in Coconut source)
                y = _coconut_match_set_name_y  #558 (line in Coconut source)
                if (isinstance)(x.kind, (KFloat, KDouble)):  #558 (line in Coconut source)

                    return _coconut_tail_call_of(make)("/", None, (x, y), x.kind)  #558 (line in Coconut source)
                else:  #558 (line in Coconut source)
                    _coconut_match_check_6 = False  #558 (line in Coconut source)

        if not _coconut_match_check_6:  #559 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #559 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #559 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #559 (line in Coconut source)
                if not _coconut_match_kwargs:  #559 (line in Coconut source)
                    _coconut_match_check_6 = True  #559 (line in Coconut source)
            if _coconut_match_check_6:  #559 (line in Coconut source)
                x = _coconut_match_set_name_x  #559 (line in Coconut source)

                return _coconut_tail_call_of(raise_kind)(  #559 (line in Coconut source)
                    f"there's no / for {symbolicKind(x.kind)} values: use sDiv and sMod, or sQuot and sRem")  #560 (line in Coconut source)



        if _coconut_match_check_6 is False:  #551 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _divided', _coconut_match_args, _coconut_match_kwargs)  #551 (line in Coconut source)




@_coconut_tco  #564 (line in Coconut source)
def _bitwise(op: str, x: SBV[T.Any], other: T.Any) -> SBV[T.Any]:  #564 (line in Coconut source)
    return _coconut_tail_call_of(make)(op, None, (_has_bits(x), lifted(x.kind, other)), x.kind)  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bitwise)  #564 (line in Coconut source)


def _has_bits(x: SBV[T.Any]) -> SBV[T.Any]:  #568 (line in Coconut source)
    if not (isinstance)(x.kind, (KBool, KBounded)):  #569 (line in Coconut source)
        raise SBVTypeError(f"{symbolicKind(x.kind)} values have no bits")  #570 (line in Coconut source)
    return x  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_bits)  #568 (line in Coconut source)


def _bits(x: SBV[T.Any]) -> SBV[T.Any]:  #574 (line in Coconut source)
    if not (isinstance)(x.kind, KBounded):  #575 (line in Coconut source)
        raise SBVTypeError(f"{symbolicKind(x.kind)} values can't be shifted")  #576 (line in Coconut source)
    return x  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bits)  #574 (line in Coconut source)


def _amount(x: SBV[T.Any], n: int) -> int:  #580 (line in Coconut source)
    """How far to shift: what goes further than all the bits is the same as just that far."""  #581 (line in Coconut source)
    return min(n, x.kind.size) if (1 << x.kind.size) > 2 * x.kind.size else min(n, x.kind.size)  #582 (line in Coconut source)


# What's known without a solver:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_amount)  #580 (line in Coconut source)


def _constant(x: SBV[T.Any]) -> T.Any:  #588 (line in Coconut source)
    return x.info if x.op == "literal" else _UNKNOWN  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constant)  #588 (line in Coconut source)


_UNKNOWN: T.Any = object()  #591 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #591 (line in Coconut source)


if TYPE_CHECKING:  #594 (line in Coconut source)
    _Rule = _coconut.TypeAliasType("_Rule", '_coconut.typing.Callable[..., _coconut.typing.Optional[SBV[T.Any]]]')  # type: _coconut.typing.TypeAlias  #594 (line in Coconut source)
else:  #594 (line in Coconut source)
    _Rule = _coconut_type_alias('_Rule', '_coconut.typing.Callable[..., _coconut.typing.Optional[SBV[T.Any]]]', _coconut.globals())  #594 (line in Coconut source)



def _and(_info: T.Any, kind: Kind, x: SBV[T.Any], y: SBV[T.Any]) -> _coconut.typing.Optional[SBV[T.Any]]:  #597 (line in Coconut source)
    if x is y:  #598 (line in Coconut source)
        return x  #599 (line in Coconut source)
    ones, zero = (literalOf(kind, -1), literalOf(kind, 0)) if (  #600 (line in Coconut source)
        (isinstance)(kind, KBounded)  #601 (line in Coconut source)
        ) else (TRUE, FALSE)  #602 (line in Coconut source)
    return (  #603 (line in Coconut source)
        zero if x is zero or y is zero or _opposite(x, y)  #604 (line in Coconut source)
        else y if x is ones  #605 (line in Coconut source)
        else x if y is ones  #606 (line in Coconut source)
        else None)  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and)  #597 (line in Coconut source)


def _or(_info: T.Any, kind: Kind, x: SBV[T.Any], y: SBV[T.Any]) -> _coconut.typing.Optional[SBV[T.Any]]:  #611 (line in Coconut source)
    if x is y:  #612 (line in Coconut source)
        return x  #613 (line in Coconut source)
    ones, zero = (literalOf(kind, -1), literalOf(kind, 0)) if (  #614 (line in Coconut source)
        (isinstance)(kind, KBounded)  #615 (line in Coconut source)
        ) else (TRUE, FALSE)  #616 (line in Coconut source)
    return (  #617 (line in Coconut source)
        ones if x is ones or y is ones or _opposite(x, y)  #618 (line in Coconut source)
        else y if x is zero  #619 (line in Coconut source)
        else x if y is zero  #620 (line in Coconut source)
        else None)  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or)  #611 (line in Coconut source)


def _xor(_info: T.Any, kind: Kind, x: SBV[T.Any], y: SBV[T.Any]) -> _coconut.typing.Optional[SBV[T.Any]]:  #625 (line in Coconut source)
    return (None if (isinstance)(kind, KBounded)  #626 (line in Coconut source)
        else FALSE if x is y  #627 (line in Coconut source)
        else ~x if y is TRUE  #628 (line in Coconut source)
        else ~y if x is TRUE  #629 (line in Coconut source)
        else x if y is FALSE  #630 (line in Coconut source)
        else y if x is FALSE  #631 (line in Coconut source)
        else None)  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_xor)  #625 (line in Coconut source)


def _opposite(x: SBV[T.Any], y: SBV[T.Any]) -> bool:  #636 (line in Coconut source)
    return (x.op == "not" and x.args[0] is y) or (y.op == "not" and y.args[0] is x)  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opposite)  #636 (line in Coconut source)


def _not(_info: T.Any, _kind: Kind, x: SBV[T.Any]) -> _coconut.typing.Optional[SBV[T.Any]]:  #640 (line in Coconut source)
    return x.args[0] if x.op == "not" else None  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not)  #640 (line in Coconut source)


def _ite(  #644 (line in Coconut source)
    _info: T.Any,  #645 (line in Coconut source)
    kind: Kind,  #646 (line in Coconut source)
    test: SBV[T.Any],  #647 (line in Coconut source)
    yes: SBV[T.Any],  #648 (line in Coconut source)
    no: SBV[T.Any]) -> _coconut.typing.Optional[SBV[T.Any]]:  #649 (line in Coconut source)
    return (yes if test is TRUE or yes is no  #651 (line in Coconut source)
        else no if test is FALSE  #652 (line in Coconut source)
        else None if kind != KBool()  #653 (line in Coconut source)
        else test | no if yes is TRUE  #654 (line in Coconut source)
        else ~test & no if yes is FALSE  #655 (line in Coconut source)
        else ~test | yes if no is TRUE  #656 (line in Coconut source)
        else test & yes if no is FALSE  #657 (line in Coconut source)
        else None)  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ite)  #644 (line in Coconut source)


def _same(_info: T.Any, _kind: Kind, x: SBV[T.Any], y: SBV[T.Any]) -> _coconut.typing.Optional[SBV[T.Any]]:  #662 (line in Coconut source)
    return (TRUE if x is y  #663 (line in Coconut source)
        # (literals are only made once)
        else FALSE if x.op == "literal" and y.op == "literal"  #665 (line in Coconut source)
        else None if x.kind != KBool()  #666 (line in Coconut source)
        else y if x is TRUE  #667 (line in Coconut source)
        else x if y is TRUE  #668 (line in Coconut source)
        else ~y if x is FALSE  #669 (line in Coconut source)
        else ~x if y is FALSE  #670 (line in Coconut source)
        else None)  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same)  #662 (line in Coconut source)


def _plus(_info: T.Any, kind: Kind, x: SBV[T.Any], y: SBV[T.Any]) -> _coconut.typing.Optional[SBV[T.Any]]:  #675 (line in Coconut source)
    return (None if (isinstance)(kind, (KFloat, KDouble))  #676 (line in Coconut source)
        else y if _constant(x) == 0  #677 (line in Coconut source)
        else x if _constant(y) == 0  #678 (line in Coconut source)
        else None)  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plus)  #675 (line in Coconut source)


@_coconut_tco  #683 (line in Coconut source)
def _minus(_info: T.Any, kind: Kind, x: SBV[T.Any], y: SBV[T.Any]) -> _coconut.typing.Optional[SBV[T.Any]]:  #683 (line in Coconut source)
    if (isinstance)(kind, (KFloat, KDouble)):  #684 (line in Coconut source)
        return None  #683 (line in Coconut source)
    if x is y:  #685 (line in Coconut source)
        return _coconut_tail_call_of(literalOf)(kind, 0)  #685 (line in Coconut source)
    return x if _constant(y) == 0 else None  #686 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_minus)  #683 (line in Coconut source)


@_coconut_tco  #691 (line in Coconut source)
def _times_(_info: T.Any, kind: Kind, x: SBV[T.Any], y: SBV[T.Any]) -> _coconut.typing.Optional[SBV[T.Any]]:  #691 (line in Coconut source)
    if (isinstance)(kind, (KFloat, KDouble)):  #692 (line in Coconut source)
        return None  #691 (line in Coconut source)
    if _constant(x) == 0 or _constant(y) == 0:  #693 (line in Coconut source)
        return _coconut_tail_call_of(literalOf)(kind, 0)  #693 (line in Coconut source)
    return y if _constant(x) == 1 else x if _constant(y) == 1 else None  #694 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times_)  #691 (line in Coconut source)


def _less(_info: T.Any, _kind: Kind, x: SBV[T.Any], y: SBV[T.Any]) -> _coconut.typing.Optional[SBV[T.Any]]:  #700 (line in Coconut source)
    return FALSE if x is y else None  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_less)  #700 (line in Coconut source)


def _no_more(_info: T.Any, _kind: Kind, x: SBV[T.Any], y: SBV[T.Any]) -> _coconut.typing.Optional[SBV[T.Any]]:  #704 (line in Coconut source)
    return TRUE if x is y and not (isinstance)(x.kind, (KFloat, KDouble)) else None  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_more)  #704 (line in Coconut source)


@_coconut_tco  #708 (line in Coconut source)
def _get(place: (_coconut.typing.Tuple[int, int]), _kind: Kind, x: SBV[T.Any]) -> _coconut.typing.Optional[SBV[T.Any]]:  #708 (line in Coconut source)
    if x.op == "make" and x.info == place[0]:  #709 (line in Coconut source)
        return x.args[place[1]]  #709 (line in Coconut source)
    if x.op == "ite" and any((y.op in ("make", "literal") for y in x.args[1:])) and all(  #712 (line in Coconut source)
            (y.op not in ("make", "literal") or _constructor_of(y) == place[0]  #713 (line in Coconut source)
            for y in x.args[1:])):  #714 (line in Coconut source)
        return _coconut_tail_call_of(choose)(x.args[0], *(  #710 (line in Coconut source)
                field_of(y, *place) for y in x.args[1:]))  #711 (line in Coconut source)
    # (of another constructor, it could be anything)
    if x.op == "literal" and (  #717 (line in Coconut source)
            _constructor_of(x) != place[0]):  #718 (line in Coconut source)
        return _coconut_tail_call_of(make)("unknown", place, (x,), _kind)  #717 (line in Coconut source)
    return None  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #708 (line in Coconut source)


@_coconut_tco  #724 (line in Coconut source)
def _is(con: int, _kind: Kind, x: SBV[T.Any]) -> _coconut.typing.Optional[SBV[T.Any]]:  #724 (line in Coconut source)
    if x.op == "make":  #725 (line in Coconut source)
        return _coconut_tail_call_of(literalOf)(KBool(), x.info == con)  #725 (line in Coconut source)
    if (isinstance)(x.kind, KTuple) or len(constructors(x.kind)) == 1:  #726 (line in Coconut source)
        return TRUE  #726 (line in Coconut source)
    if (x.op == "ite" and any((y.op in ("make", "literal") for y in x.args[1:]))):  #728 (line in Coconut source)
        return _coconut_tail_call_of(choose)(x.args[0], made_with(x.args[1], con), made_with(x.args[2], con))  #727 (line in Coconut source)
    return None  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is)  #724 (line in Coconut source)


if TYPE_CHECKING:  #734 (line in Coconut source)
    @_coconut_tco  #734 (line in Coconut source)
    def _constructor_of(x: SBV[T.Any]) -> int:  #734 (line in Coconut source)
        """Which constructor a value that isn't a variable was made with."""  #734 (line in Coconut source)

        if x.op == "make":  #737 (line in Coconut source)
            return x.info  #737 (line in Coconut source)
        if (isinstance)(x.kind, KTuple):  #738 (line in Coconut source)
            return 0  #738 (line in Coconut source)
        _coconut_case_x_32 = _coconut_sentinel  #739 (line in Coconut source)
        return constructorNumber(_coconut_case_x_32.kind, _coconut_case_x_32.info)  #739 (line in Coconut source)


else:  #734 (line in Coconut source)
    @_coconut_tco  #734 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'SBV[T.Any]', "return": 'int'})  #734 (line in Coconut source)
    def _constructor_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #734 (line in Coconut source)
        """Which constructor a value that isn't a variable was made with."""  #734 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #734 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #734 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #734 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #734 (line in Coconut source)
        if not _coconut_match_check_7:  #737 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #737 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #737 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #737 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_119  #737 (line in Coconut source)
                if not _coconut_match_kwargs:  #737 (line in Coconut source)
                    _coconut_match_check_7 = True  #737 (line in Coconut source)
            if _coconut_match_check_7:  #737 (line in Coconut source)
                x = _coconut_match_set_name_x  #737 (line in Coconut source)
                if x.op == "make":  #737 (line in Coconut source)

                    return x.info  #737 (line in Coconut source)
                else:  #737 (line in Coconut source)
                    _coconut_match_check_7 = False  #737 (line in Coconut source)

        if not _coconut_match_check_7:  #738 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #738 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #738 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #738 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_120  #738 (line in Coconut source)
                if not _coconut_match_kwargs:  #738 (line in Coconut source)
                    _coconut_match_check_7 = True  #738 (line in Coconut source)
            if _coconut_match_check_7:  #738 (line in Coconut source)
                x = _coconut_match_set_name_x  #738 (line in Coconut source)
                if (isinstance)(x.kind, KTuple):  #738 (line in Coconut source)

                    return 0  #738 (line in Coconut source)
                else:  #738 (line in Coconut source)
                    _coconut_match_check_7 = False  #738 (line in Coconut source)

        if not _coconut_match_check_7:  #739 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #739 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #739 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #739 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_121  #739 (line in Coconut source)
                if not _coconut_match_kwargs:  #739 (line in Coconut source)
                    _coconut_match_check_7 = True  #739 (line in Coconut source)
            if _coconut_match_check_7:  #739 (line in Coconut source)
                x = _coconut_match_set_name_x  #739 (line in Coconut source)

                return _coconut_tail_call_of(constructorNumber)(x.kind, x.info)  #739 (line in Coconut source)



        if _coconut_match_check_7 is False:  #734 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _constructor_of', _coconut_match_args, _coconut_match_kwargs)  #734 (line in Coconut source)




def constructorNumber(kind: Kind, x: T.Any) -> int:  #742 (line in Coconut source)
    """Which constructor of a data type a value was made with."""  #743 (line in Coconut source)
    return next(  #744 (line in Coconut source)
        (i for i, con in enumerate(constructors(kind))  #745 (line in Coconut source)
        if con.make is x or type(x) is con.make))  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructorNumber)  #742 (line in Coconut source)


@_coconut_tco  #750 (line in Coconut source)
def _select(_info: T.Any, kind: Kind, array: SBV[T.Any], key: SBV[T.Any]) -> _coconut.typing.Optional[SBV[T.Any]]:  #750 (line in Coconut source)
    if array.op == "store":  #751 (line in Coconut source)
        old, at, value = array.args  #752 (line in Coconut source)
        return _coconut_tail_call_of(choose)(sameAs(at, key), value, make("select", None, (old, key), kind))  #753 (line in Coconut source)
    if array.op == "array":  #754 (line in Coconut source)
        return array.args[0]  #755 (line in Coconut source)
    if array.op == "lambda":  #756 (line in Coconut source)
        return _coconut_tail_call_of(substitute)({array.info: key}, array.args[0])  #757 (line in Coconut source)
    if array.op == "ite":  #758 (line in Coconut source)
        return _coconut_tail_call_of(choose)(array.args[0], *(  #759 (line in Coconut source)
            make("select", None, (x, key), kind) for x in array.args[1:]))  #760 (line in Coconut source)
    if array.op == "literal" and key.op != "literal":  #762 (line in Coconut source)
        model = array.info  #763 (line in Coconut source)
        return reduce(  #764 (line in Coconut source)
            lambda rest, pair: choose(  #765 (line in Coconut source)
                sameAs(key, literalOf(key.kind, pair[0])), literalOf(kind, pair[1]), rest),  #766 (line in Coconut source)
            model.assocs[::-1],  #768 (line in Coconut source)
            literalOf(kind, model.default))  #769 (line in Coconut source)
    return None  #771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_select)  #750 (line in Coconut source)


def _append(_info: T.Any, _kind: Kind, x: SBV[T.Any], y: SBV[T.Any]) -> _coconut.typing.Optional[SBV[T.Any]]:  #774 (line in Coconut source)
    return (y if x.op == "literal" and len(x.info) == 0  #775 (line in Coconut source)
        else x if y.op == "literal" and len(y.info) == 0  #776 (line in Coconut source)
        else None)  #777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_append)  #774 (line in Coconut source)


_SIMPLER: T.Mapping[str, _Rule] = _coconut_frozendict({"and": _and,  #781 (line in Coconut source)
    "or": _or,  #783 (line in Coconut source)
    "xor": _xor,  #784 (line in Coconut source)
    "not": _not,  #785 (line in Coconut source)
    "ite": _ite,  #786 (line in Coconut source)
    "=": _same,  #787 (line in Coconut source)
    "+": _plus,  #788 (line in Coconut source)
    "-": _minus,  #789 (line in Coconut source)
    "*": _times_,  #790 (line in Coconut source)
    "<": _less,  #791 (line in Coconut source)
    "<=": _no_more,  #792 (line in Coconut source)
    "get": _get,  #793 (line in Coconut source)
    "is": _is,  #794 (line in Coconut source)
    "select": _select,  #795 (line in Coconut source)
    "++": _append})  #796 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #781 (line in Coconut source)


# What operations do to literals. Each gets what else the operation says, the kind of the
# result, and the arguments:


def _on_values(func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[..., T.Any]:  #804 (line in Coconut source)
    """An operation that only needs the values themselves."""  #805 (line in Coconut source)
    return lambda _info, _kind, *args: func(*(x.info for x in args))  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_values)  #804 (line in Coconut source)


def _on_ints(func: _coconut.typing.Callable[[int, int], int]) -> _coconut.typing.Callable[..., T.Any]:  #809 (line in Coconut source)
    """An operation on numbers of any size, whose result is wrapped to fit."""  #810 (line in Coconut source)
    return lambda _info, _kind, x, y: func(int(x.info), int(y.info))  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_ints)  #809 (line in Coconut source)


def _arithmetic_of(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> _coconut.typing.Callable[..., T.Any]:  #814 (line in Coconut source)
    return lambda _info, kind, x, y: (  #815 (line in Coconut source)
        func(x.info, y.info) if not (isinstance)(kind, KBounded) else func(  #816 (line in Coconut source)
            int(x.info), int(y.info)))  #817 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arithmetic_of)  #814 (line in Coconut source)


def _quotient(x: int, y: int) -> int:  #822 (line in Coconut source)
    """Division that's rounded toward 0; by 0 it's what solvers have."""  #823 (line in Coconut source)
    return (-1 if x >= 0 else 1) if y == 0 else (  #824 (line in Coconut source)
        abs(x) // abs(y) if (x < 0) == (y < 0) else -(abs(x) // abs(y)))  #825 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quotient)  #822 (line in Coconut source)


def _remainder(x: int, y: int) -> int:  #829 (line in Coconut source)
    return x if y == 0 else x - y * _quotient(x, y)  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remainder)  #829 (line in Coconut source)


def _euclid(x: int, y: int) -> (_coconut.typing.Tuple[int, int]):  #833 (line in Coconut source)
    """Division whose remainder is never negative."""  #834 (line in Coconut source)
    return (0, x) if y == 0 else ((x - x % abs(y)) // y, x % abs(y))  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_euclid)  #833 (line in Coconut source)


def _float_quotient(x: float, y: float) -> float:  #838 (line in Coconut source)
    return (_math.nan if _math.isnan(x) or _math.isnan(y) or (x == 0 and y == 0) or (  #839 (line in Coconut source)
            _math.isinf(x) and _math.isinf(y))  #840 (line in Coconut source)
        else _math.copysign(_math.inf, x) * _math.copysign(1, y) if y == 0  #842 (line in Coconut source)
        else x / y)  #843 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_quotient)  #838 (line in Coconut source)


if TYPE_CHECKING:  #847 (line in Coconut source)
    @_coconut_tco  #847 (line in Coconut source)
    def _quotient_of(_info: T.Any, kind: Kind, x: SBV[T.Any], y: SBV[T.Any]) -> T.Any:  #847 (line in Coconut source)

        _coconut_case_fields_28 = _coconut_match_fields(None, KReal, 'KReal', 0)  # type: _coconut_matched_fields  #849 (line in Coconut source)
        _coconut_case_instance_14 = _coconut.instance_of(KReal, _coconut.typing.cast(KReal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #849 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_14):  #849 (line in Coconut source)
            return Fraction(0) if y.info == 0 else x.info / y.info  #849 (line in Coconut source)
        return _float_quotient(float(x.info), float(y.info))  #850 (line in Coconut source)


else:  #847 (line in Coconut source)
    @_coconut_tco  #847 (line in Coconut source)
    @_coconut_match_params('2 _info, kind, x, y', {"_info": 'T.Any', "kind": 'Kind', "x": 'SBV[T.Any]', "y": 'SBV[T.Any]', "return": 'T.Any'})  #847 (line in Coconut source)
    def _quotient_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #847 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #847 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #847 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #847 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #847 (line in Coconut source)
        if not _coconut_match_check_8:  #849 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #849 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("y" in _coconut_match_kwargs)):  #849 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[1]  #849 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #849 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("y")  #849 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_122, KReal if TYPE_CHECKING or _coconut_type(KReal) is _coconut_type else _coconut_checkable(KReal)):  #849 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_fields(_coconut_match_temp_122, KReal, 'KReal', 0)  # type: _coconut_matched_fields  #849 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_123  #849 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_124  #849 (line in Coconut source)
                    if _coconut_match_temp_125 is not None:  #849 (line in Coconut source)
                        if not _coconut_match_kwargs:  #849 (line in Coconut source)
                            _coconut_match_check_8 = True  #849 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_125 is None:  #849 (line in Coconut source)
                        _coconut_match_check_8 = None  #849 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_122, KReal, 'KReal', 0, ())  #849 (line in Coconut source)
            if _coconut_match_check_8:  #849 (line in Coconut source)
                x = _coconut_match_set_name_x  #849 (line in Coconut source)
                y = _coconut_match_set_name_y  #849 (line in Coconut source)

                if y.info == 0:  #849 (line in Coconut source)
                    return _coconut_tail_call_of(Fraction)(0)  #849 (line in Coconut source)
                return x.info / y.info  #849 (line in Coconut source)

        if not _coconut_match_check_8:  #850 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #850 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("y" in _coconut_match_kwargs)):  #850 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #850 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("y")  #850 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_126  #850 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_127  #850 (line in Coconut source)
                if not _coconut_match_kwargs:  #850 (line in Coconut source)
                    _coconut_match_check_8 = True  #850 (line in Coconut source)
            if _coconut_match_check_8:  #850 (line in Coconut source)
                x = _coconut_match_set_name_x  #850 (line in Coconut source)
                y = _coconut_match_set_name_y  #850 (line in Coconut source)

                return _coconut_tail_call_of(_float_quotient)(float(x.info), float(y.info))  #850 (line in Coconut source)



        if not _coconut_match_check_8:  #847 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _quotient_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_3)  #847 (line in Coconut source)




def _shift_left(_info: T.Any, kind: KBounded, x: SBV[T.Any], y: SBV[T.Any]) -> int:  #853 (line in Coconut source)
    _coconut_where_amount_0 = int(y.info) % (1 << kind.size)  #855 (line in Coconut source)


    return 0 if _coconut_where_amount_0 >= kind.size else int(x.info) << _coconut_where_amount_0  #854 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shift_left)  #853 (line in Coconut source)


def _shift_right(_info: T.Any, kind: KBounded, x: SBV[T.Any], y: SBV[T.Any]) -> int:  #858 (line in Coconut source)
    _coconut_where_amount_1 = int(y.info) % (1 << kind.size)  #860 (line in Coconut source)


    return int(x.info) >> min(_coconut_where_amount_1, kind.size)  #859 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shift_right)  #858 (line in Coconut source)


def _rotated(n: int, kind: KBounded, x: SBV[T.Any]) -> int:  #863 (line in Coconut source)
    _coconut_where_by_0 = n % kind.size  #865 (line in Coconut source)
    _coconut_where_bits_0 = int(x.info) % (1 << kind.size)  #866 (line in Coconut source)


    return (_coconut_where_bits_0 << _coconut_where_by_0 | _coconut_where_bits_0 >> (kind.size - _coconut_where_by_0))  #864 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rotated)  #863 (line in Coconut source)


def _extracted(place: (_coconut.typing.Tuple[int, int]), _kind: Kind, x: SBV[T.Any]) -> int:  #869 (line in Coconut source)
    return int(x.info) >> place[1]  #870 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extracted)  #869 (line in Coconut source)


def _joined(_info: T.Any, _kind: Kind, x: SBV[T.Any], y: SBV[T.Any]) -> int:  #873 (line in Coconut source)
    return (int(x.info) << y.kind.size) | (int(y.info) % (1 << y.kind.size))  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #873 (line in Coconut source)


if TYPE_CHECKING:  #877 (line in Coconut source)
    @_coconut_tco  #877 (line in Coconut source)
    def _converted(info: T.Any, kind: Kind, x: SBV[T.Any]) -> T.Any:  #877 (line in Coconut source)
        """A number of another kind, which wraps around if it doesn't fit."""  #877 (line in Coconut source)

        _coconut_case_fields_29 = _coconut_match_fields(None, KFloat, 'KFloat', 0)  # type: _coconut_matched_fields  #880 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, KDouble, 'KDouble', 0)  # type: _coconut_matched_fields  #880 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, KReal, 'KReal', 0)  # type: _coconut_matched_fields  #881 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #885 (line in Coconut source)
        _coconut_case_instance_15 = _coconut.instance_of(KFloat, _coconut.typing.cast(KFloat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #880 (line in Coconut source)
        _coconut_case_instance_16 = _coconut.instance_of(KDouble, _coconut.typing.cast(KDouble, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #880 (line in Coconut source)
        if (_coconut.is_instance(kind, _coconut_case_instance_15) or _coconut.is_instance(kind, _coconut_case_instance_16)):  #880 (line in Coconut source)
            return _rounded(x.info)  #880 (line in Coconut source)
        _coconut_case_instance_17 = _coconut.instance_of(KReal, _coconut.typing.cast(KReal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #881 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_17):  #882 (line in Coconut source)
            return (Fraction(x.info) if not (_coconut.isinstance)(x.info, float) or _math.isfinite(x.info)  #882 (line in Coconut source)
                else Fraction(0))  #883 (line in Coconut source)
        _coconut_case_instance_18 = _coconut.instance_of(KChar, _coconut.typing.cast(KChar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #885 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_18):  #885 (line in Coconut source)
            return chr(int(x.info))  #885 (line in Coconut source)
        return (  #886 (line in Coconut source)
            ord(x.info) if x.kind == KChar()  #887 (line in Coconut source)
            else _math.floor(x.info) if x.kind == KReal()  #888 (line in Coconut source)
            else int(x.info) if not (_coconut.isinstance)(x.info, float) or _math.isfinite(x.info)  #889 (line in Coconut source)
            else 0)  #890 (line in Coconut source)


else:  #877 (line in Coconut source)
    @_coconut_tco  #877 (line in Coconut source)
    @_coconut_match_params('2 info, kind, x', {"info": 'T.Any', "kind": 'Kind', "x": 'SBV[T.Any]', "return": 'T.Any'})  #877 (line in Coconut source)
    def _converted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #877 (line in Coconut source)
        """A number of another kind, which wraps around if it doesn't fit."""  #877 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #877 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #877 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #877 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #877 (line in Coconut source)
        if not _coconut_match_check_9:  #880 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #880 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #880 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[1]  #880 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #880 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_129  #880 (line in Coconut source)
                if not _coconut_match_kwargs:  #880 (line in Coconut source)
                    _coconut_match_check_9 = True  #880 (line in Coconut source)
            if _coconut_match_check_9:  #880 (line in Coconut source)
                _coconut_match_check_9 = False  #880 (line in Coconut source)
                if not _coconut_match_check_9:  #880 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_128, KFloat if TYPE_CHECKING or _coconut_type(KFloat) is _coconut_type else _coconut_checkable(KFloat)):  #880 (line in Coconut source)
                        _coconut_match_temp_130 = _coconut_match_fields(_coconut_match_temp_128, KFloat, 'KFloat', 0)  # type: _coconut_matched_fields  #880 (line in Coconut source)
                        if _coconut_match_temp_130 is not None:  #880 (line in Coconut source)
                            _coconut_match_check_9 = True  #880 (line in Coconut source)

                if not _coconut_match_check_9:  #880 (line in Coconut source)
                    _coconut_match_temp_131 = _coconut_match_temp_128  #880 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_131, KDouble if TYPE_CHECKING or _coconut_type(KDouble) is _coconut_type else _coconut_checkable(KDouble)):  #880 (line in Coconut source)
                        _coconut_match_temp_132 = _coconut_match_fields(_coconut_match_temp_131, KDouble, 'KDouble', 0)  # type: _coconut_matched_fields  #880 (line in Coconut source)
                        if _coconut_match_temp_132 is not None:  #880 (line in Coconut source)
                            _coconut_match_check_9 = True  #880 (line in Coconut source)

            if _coconut_match_check_9:  #880 (line in Coconut source)
                x = _coconut_match_set_name_x  #880 (line in Coconut source)

                return _coconut_tail_call_of(_rounded)(x.info)  #880 (line in Coconut source)

        if not _coconut_match_check_9:  #881 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #881 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #881 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[1]  #881 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #881 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_133, KReal if TYPE_CHECKING or _coconut_type(KReal) is _coconut_type else _coconut_checkable(KReal)):  #881 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_fields(_coconut_match_temp_133, KReal, 'KReal', 0)  # type: _coconut_matched_fields  #881 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_134  #881 (line in Coconut source)
                    if _coconut_match_temp_135 is not None:  #881 (line in Coconut source)
                        if not _coconut_match_kwargs:  #881 (line in Coconut source)
                            _coconut_match_check_9 = True  #881 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_135 is None:  #881 (line in Coconut source)
                        _coconut_match_check_9 = None  #881 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_133, KReal, 'KReal', 0, ())  #881 (line in Coconut source)
            if _coconut_match_check_9:  #881 (line in Coconut source)
                x = _coconut_match_set_name_x  #881 (line in Coconut source)

                if not (_coconut.isinstance)(x.info, float) or _math.isfinite(x.info):  #882 (line in Coconut source)
                    return _coconut_tail_call_of(Fraction)(x.info)  #882 (line in Coconut source)
                return _coconut_tail_call_of(Fraction)(0)  #882 (line in Coconut source)

        if not _coconut_match_check_9:  #885 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #885 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #885 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[1]  #885 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #885 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_136, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)):  #885 (line in Coconut source)
                    _coconut_match_temp_138 = _coconut_match_fields(_coconut_match_temp_136, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #885 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_137  #885 (line in Coconut source)
                    if _coconut_match_temp_138 is not None:  #885 (line in Coconut source)
                        if not _coconut_match_kwargs:  #885 (line in Coconut source)
                            _coconut_match_check_9 = True  #885 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_138 is None:  #885 (line in Coconut source)
                        _coconut_match_check_9 = None  #885 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_136, KChar, 'KChar', 0, ())  #885 (line in Coconut source)
            if _coconut_match_check_9:  #885 (line in Coconut source)
                x = _coconut_match_set_name_x  #885 (line in Coconut source)

                return chr(int(x.info))  #885 (line in Coconut source)

        if not _coconut_match_check_9:  #886 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #886 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #886 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #886 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_139  #886 (line in Coconut source)
                if not _coconut_match_kwargs:  #886 (line in Coconut source)
                    _coconut_match_check_9 = True  #886 (line in Coconut source)
            if _coconut_match_check_9:  #886 (line in Coconut source)
                x = _coconut_match_set_name_x  #886 (line in Coconut source)

                if x.kind == KChar():  #887 (line in Coconut source)
                    return ord(x.info)  #887 (line in Coconut source)
                if x.kind == KReal():  #888 (line in Coconut source)
                    return _coconut_tail_call_of(_math.floor)(x.info)  #888 (line in Coconut source)
                return int(x.info) if not (_coconut.isinstance)(x.info, float) or _math.isfinite(x.info) else 0  #889 (line in Coconut source)



        if not _coconut_match_check_9:  #877 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _converted', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_4)  #877 (line in Coconut source)




def _rounded(x: T.Any) -> float:  #894 (line in Coconut source)
    try:  #895 (line in Coconut source)
        return float(x)  #896 (line in Coconut source)
    except OverflowError:  #897 (line in Coconut source)
        return _math.inf if x > 0 else -_math.inf  #898 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rounded)  #894 (line in Coconut source)


@_coconut_tco  #901 (line in Coconut source)
def _made(con: int, kind: Kind, *args: SBV[T.Any]) -> T.Any:  #901 (line in Coconut source)
    _coconut_where_values_0 = tuple((x.info for x in args))  #905 (line in Coconut source)
    _coconut_where_made_0: T.Any = None if (isinstance)(kind, KTuple) else constructors(kind)[con].make  #906 (line in Coconut source)


    if (isinstance)(kind, KTuple):  #902 (line in Coconut source)
        return _coconut_where_values_0  #902 (line in Coconut source)
    if (isinstance)(_coconut_where_made_0, _Enum):  #903 (line in Coconut source)
        return _coconut_where_made_0  #903 (line in Coconut source)
    return _coconut_tail_call_of(_coconut_where_made_0)(*_coconut_where_values_0)  #903 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #901 (line in Coconut source)


def _stored(  #909 (line in Coconut source)
    _info: T.Any,  #910 (line in Coconut source)
    _kind: Kind,  #911 (line in Coconut source)
    array: SBV[T.Any],  #912 (line in Coconut source)
    key: SBV[T.Any],  #913 (line in Coconut source)
    value: SBV[T.Any]  #914 (line in Coconut source)
    ) -> ArrayModel:  #915 (line in Coconut source)
    _coconut_where_known_1 = asArray(array.info)  #917 (line in Coconut source)


    return ArrayModel(((key.info, value.info), *_coconut_where_known_1.assocs), _coconut_where_known_1.default)  #916 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stored)  #909 (line in Coconut source)


def _weighed(info: T.Any, _kind: Kind, *args: SBV[T.Any]) -> bool:  #920 (line in Coconut source)
    """Whether the weights of the conditions that are true add up to enough, or not too much."""  #921 (line in Coconut source)
    _coconut_where_op_0, _coconut_where_weights_0, _coconut_where_limit_0 = info  #929 (line in Coconut source)
    _coconut_where_total_0 = sum((weight for weight, x in zip(_coconut_where_weights_0, args) if x.info))  #930 (line in Coconut source)


    return (_coconut_where_total_0 <= _coconut_where_limit_0 if  #922 (line in Coconut source)
        _coconut_where_op_0 == "<="  #924 (line in Coconut source)
        else _coconut_where_total_0 >= _coconut_where_limit_0 if  #925 (line in Coconut source)
        _coconut_where_op_0 == ">="  #926 (line in Coconut source)
        else _coconut_where_total_0 == _coconut_where_limit_0)  #927 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_weighed)  #920 (line in Coconut source)


_EVALUATED: T.Dict[str, _coconut.typing.Callable[..., T.Any]] = {  #933 (line in Coconut source)
    "not": lambda _info, kind, x: not x.info if kind == KBool() else ~x.info,  #934 (line in Coconut source)
    "and": lambda _info, _kind, x, y: x.info & y.info,  #935 (line in Coconut source)
    "or": lambda _info, _kind, x, y: x.info | y.info,  #936 (line in Coconut source)
    "xor": lambda _info, _kind, x, y: x.info ^ y.info,  #937 (line in Coconut source)
    "fp.eq": _on_values((_coconut.operator.eq)),  #938 (line in Coconut source)
    "fp.neg": _on_values((_coconut_minus)),  #939 (line in Coconut source)
    "fp.abs": _on_values(abs),  #940 (line in Coconut source)
    "label": lambda _info, _kind, x: x.info,  #941 (line in Coconut source)
    "<": _on_values((_coconut.operator.lt)),  #942 (line in Coconut source)
    "<=": _on_values((_coconut.operator.le)),  #943 (line in Coconut source)
    "+": _arithmetic_of((_coconut.operator.add)),  #944 (line in Coconut source)
    "-": _arithmetic_of((_coconut_minus)),  #945 (line in Coconut source)
    "*": _arithmetic_of((_coconut.operator.mul)),  #946 (line in Coconut source)
    "/": _quotient_of,  #947 (line in Coconut source)
    "quot": _on_ints(_quotient),  #948 (line in Coconut source)
    "rem": _on_ints(_remainder),  #949 (line in Coconut source)
    "ediv": _on_ints(lambda x, y: _euclid(x, y)[0]),  #950 (line in Coconut source)
    "emod": _on_ints(lambda x, y: _euclid(x, y)[1]),  #951 (line in Coconut source)
    "shl": _shift_left,  #952 (line in Coconut source)
    "shr": _shift_right,  #953 (line in Coconut source)
    "rotate": _rotated,  #954 (line in Coconut source)
    "extract": _extracted,  #955 (line in Coconut source)
    "join": _joined,  #956 (line in Coconut source)
    "convert": _converted,  #957 (line in Coconut source)
    "make": _made,  #958 (line in Coconut source)
    "get": lambda place, _kind, x: tuple(x.info)[place[1]],  #959 (line in Coconut source)
    "is": lambda con, _kind, x: constructorNumber(x.kind, x.info) == con,  #960 (line in Coconut source)
    "select": lambda _info, _kind, x, key: asArray(x.info)(key.info),  #961 (line in Coconut source)
    "store": _stored,  #962 (line in Coconut source)
    "array": lambda _info, _kind, x: ArrayModel((), x.info),  #963 (line in Coconut source)
    "weighed": _weighed}  #964 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #933 (line in Coconut source)


def also_evaluates(table: T.Mapping[str, _coconut.typing.Callable[..., T.Any]]) -> None:  #968 (line in Coconut source)
    """Add what more operations do to literals, for the modules that have them."""  #969 (line in Coconut source)
    _EVALUATED.update(table)  # NOQA (a table that modules add to)  #970 (line in Coconut source)


# Going through values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(also_evaluates)  #968 (line in Coconut source)


class _Walk():  #976 (line in Coconut source)
    """Finds everything that some values are made of, with an operation after its arguments."""  #977 (line in Coconut source)

    def __init__(  #979 (line in Coconut source)
        self,  #980 (line in Coconut source)
        roots: _coconut.typing.Iterable[SBV[T.Any]],  #981 (line in Coconut source)
        closed: T.Tuple[str, ...],  #982 (line in Coconut source)
        outside: _coconut.typing.Optional[T.Tuple[str, ...]]):  #983 (line in Coconut source)
        self.todo: T.List[(_coconut.typing.Tuple[SBV[T.Any], bool])] = [(x, False) for x in roots][::-1]  # NOQA (initialization)  #985 (line in Coconut source)
        self.closed = closed  # NOQA (initialization)  #986 (line in Coconut source)
        self.outside = outside  # NOQA (initialization)  #987 (line in Coconut source)
        self.seen: T.Set[SBV[T.Any]] = set()  # NOQA (initialization)  #988 (line in Coconut source)
        self.found: T.List[SBV[T.Any]] = []  # NOQA (initialization)  #989 (line in Coconut source)


    def step(self) -> None:  #991 (line in Coconut source)
        x, done = self.todo.pop()  # NOQA (a walk's state)  #992 (line in Coconut source)
        if done:  #993 (line in Coconut source)
            self.found.append(x)  # NOQA (a walk's state)  #994 (line in Coconut source)
        elif x not in self.seen:  #995 (line in Coconut source)
            self.seen.add(x)  # NOQA (a walk's state)  #996 (line in Coconut source)
            self.todo.append((x, True))  # NOQA (a walk's state)  #997 (line in Coconut source)
            if x.op not in self.closed and (  #998 (line in Coconut source)
                self.outside is None or x.op in self.outside):  #999 (line in Coconut source)
                self.todo.extend(((y, False) for y in reversed(x.args)))  # NOQA (a walk's state)  #1001 (line in Coconut source)


    def run(self) -> T.List[SBV[T.Any]]:  #1003 (line in Coconut source)
        while self.todo:  #1004 (line in Coconut source)
            self.step()  #1005 (line in Coconut source)
        return self.found  #1006 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1006 (line in Coconut source)

@_coconut_tco  #1009 (line in Coconut source)
def inOrder(  #1009 (line in Coconut source)
    roots: _coconut.typing.Iterable[SBV[T.Any]],  #1010 (line in Coconut source)
    closed: T.Tuple[str, ...]=(),  #1011 (line in Coconut source)
    outside: _coconut.typing.Optional[T.Tuple[str, ...]]=None  #1012 (line in Coconut source)
    ) -> T.List[SBV[T.Any]]:  #1013 (line in Coconut source)
    """
    Everything that some values are made of, once each, and arguments before their operations;
    but not what's inside of the operations that are closed, or that aren't among the outside ones
    if there are any.
    """  #1018 (line in Coconut source)
    return _coconut_tail_call_of(_Walk(roots, closed, outside).run)()  #1019 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inOrder)  #1009 (line in Coconut source)


def substitute(  #1022 (line in Coconut source)
    values: T.Mapping[SBV[T.Any], SBV[T.Any]],  #1023 (line in Coconut source)
    x: SBV[T.Any]  #1024 (line in Coconut source)
    ) -> SBV[T.Any]:  #1025 (line in Coconut source)
    """A value with other values for some of its variables."""  #1026 (line in Coconut source)
    return substituted(values, [x,])[0]  #1027 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(substitute)  #1022 (line in Coconut source)


def substituted(  #1030 (line in Coconut source)
    values: T.Mapping[SBV[T.Any], SBV[T.Any]],  #1031 (line in Coconut source)
    xs: _coconut.typing.Sequence[SBV[T.Any]],  #1032 (line in Coconut source)
    apply: _coconut.typing.Optional[(_coconut.typing.Callable[[T.Any, T.Tuple[SBV[T.Any], ...]], SBV[T.Any]])]=None  #1033 (line in Coconut source)
    ) -> T.List[SBV[T.Any]]:  #1034 (line in Coconut source)
    """
    Several values with other values for some of their variables, and for what the functions
    that aren't known give.
    """  #1038 (line in Coconut source)
    done: T.Dict[SBV[T.Any], SBV[T.Any]] = dict(values)  #1039 (line in Coconut source)

    def work(x: SBV[T.Any]) -> None:  #1041 (line in Coconut source)
        if x not in done:  #1042 (line in Coconut source)
            args = tuple((done[y] for y in x.args))  #1043 (line in Coconut source)
            done[x] = (apply(x.info, args) if x.op == "app" and apply is not None else x if all((a is b for a, b in zip(args, x.args))) else make(x.op, x.info, args, x.kind))  # NOQA (a table that's only used here)  #1044 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(work, None, lambda: {"SBV": lambda: SBV, "T": lambda: T})  #1041 (line in Coconut source)


    (  #1050 (line in Coconut source)
        (consume)(  #1054 (line in Coconut source)
        (map)(work,  #1053 (line in Coconut source)
        (inOrder)(xs))))  #1052 (line in Coconut source)
    return [done[x] for x in xs]  #1056 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(substituted)  #1030 (line in Coconut source)


def variablesOf(xs: _coconut.typing.Iterable[SBV[T.Any]]) -> T.List[SBV[T.Any]]:  #1059 (line in Coconut source)
    """The variables in some values that aren't bound by a quantifier or a lambda."""  #1060 (line in Coconut source)
    _coconut_where_found_0 = inOrder(xs)  #1062 (line in Coconut source)
    _coconut_where_bound_0 = {y for x in _coconut_where_found_0 if x.op in BINDERS for y in _bound(x)}  #1063 (line in Coconut source)


    return [x for x in _coconut_where_found_0 if x.op == "variable" and x not in _coconut_where_bound_0]  #1061 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(variablesOf)  #1059 (line in Coconut source)


BINDERS = ("forall", "exists", "lambda")  #1066 (line in Coconut source)


def _bound(x: SBV[T.Any]) -> T.Tuple[SBV[T.Any], ...]:  #1069 (line in Coconut source)
    return (x.info,) if x.op == "lambda" else x.info  #1070 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bound)  #1069 (line in Coconut source)


__all__ = [  #1073 (line in Coconut source)
    "AlgReal",  #1074 (line in Coconut source)
    "also_evaluates",  #1075 (line in Coconut source)
    "ArrayModel",  #1076 (line in Coconut source)
    "asArray",  #1077 (line in Coconut source)
    "BINDERS",  #1078 (line in Coconut source)
    "choose",  #1079 (line in Coconut source)
    "compared",  #1080 (line in Coconut source)
    "ComplementSet",  #1081 (line in Coconut source)
    "construct",  #1082 (line in Coconut source)
    "constructorNumber",  #1083 (line in Coconut source)
    "FALSE",  #1084 (line in Coconut source)
    "field_of",  #1085 (line in Coconut source)
    "inOrder",  #1086 (line in Coconut source)
    "isConcrete",  #1087 (line in Coconut source)
    "isSymbolic",  #1088 (line in Coconut source)
    "kindOfValue",  #1089 (line in Coconut source)
    "lifted",  #1090 (line in Coconut source)
    "literal",  #1091 (line in Coconut source)
    "literalOf",  #1092 (line in Coconut source)
    "made_with",  #1093 (line in Coconut source)
    "make",  #1094 (line in Coconut source)
    "raise_kind",  #1095 (line in Coconut source)
    "sameAs",  #1096 (line in Coconut source)
    "SBool",  #1097 (line in Coconut source)
    "SBV",  #1098 (line in Coconut source)
    "SBVTypeError",  #1099 (line in Coconut source)
    "showReal",  #1100 (line in Coconut source)
    "showValue",  #1101 (line in Coconut source)
    "substitute",  #1102 (line in Coconut source)
    "substituted",  #1103 (line in Coconut source)
    "toValue",  #1104 (line in Coconut source)
    "TRUE",  #1105 (line in Coconut source)
    "unliteral",  #1106 (line in Coconut source)
    "variable",  #1107 (line in Coconut source)
    "variablesOf"]  #1108 (line in Coconut source)
