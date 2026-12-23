#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8de9c50f

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../prelude-source/Test/Hspec/Core/Spec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Hspec.Core.Spec: what a Spec is, and what can be an example in one.

A Spec is a monad that collects spec items, as in Haskell, so that it can be
written as a do block (@do async def), added up with <>, or, most simply,
given to describe as its arguments.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)
import inspect as _inspect  #10 (line in Coconut source)

from prelude.base.instances import defines  #12 (line in Coconut source)
from prelude.base.instances import method  #12 (line in Coconut source)
from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.base.classes import alt  #13 (line in Coconut source)
from prelude.base.classes import asTypeOf  #13 (line in Coconut source)
from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.foldable import mapM_  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.io import unIO  #15 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.base.do_notation import do  #17 (line in Coconut source)
from prelude.Control.Exception import try_  #18 (line in Coconut source)
from prelude.Data.IORef import IORef  #19 (line in Coconut source)
from prelude.Data.IORef import newIORef  #19 (line in Coconut source)
from prelude.Data.IORef import readIORef  #19 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #19 (line in Coconut source)
from prelude.GHC.Stack import SrcLoc  #20 (line in Coconut source)
from prelude.GHC.Stack import _is_runtime  #20 (line in Coconut source)
from prelude.GHC.Stack import _location  #20 (line in Coconut source)
from prelude.Test.HUnit import HUnitFailure  #21 (line in Coconut source)
from prelude.Test.HUnit import _raise  #21 (line in Coconut source)
import prelude.Test.HUnit as _HUnit  #22 (line in Coconut source)
from prelude.Test.Hspec.Expectations import Expectation  #23 (line in Coconut source)
from prelude.Test.Hspec.Expectations import _call_site  #23 (line in Coconut source)
import prelude.Test.QuickCheck as _QC  #24 (line in Coconut source)


# Results:


class _coconut_union_FailureReason(_coconut.union_base):  #30 (line in Coconut source)
    """
    data FailureReason = NoReason | Reason String | ExpectedButGot (Maybe String) String String | Error (Maybe String) SomeException
    """  #33 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoReason], _coconut.typing.Type[Reason], _coconut.typing.Type[ExpectedButGot], _coconut.typing.Type[Error]], ...]]'  #30 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FailureReason]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('NoReason', 'Reason', 'ExpectedButGot', 'Error')  #30 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FailureReason'))(_coconut_union_FailureReason)  #30 (line in Coconut source)
class NoReason(_coconut_union_FailureReason, _coconut.collections.namedtuple("NoReason", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class Reason(_coconut_union_FailureReason, _coconut.typing.NamedTuple("Reason", [("message", 'str')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('message',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        message: str  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #35 (line in Coconut source)
class ExpectedButGot(_coconut_union_FailureReason, _coconut.typing.NamedTuple("ExpectedButGot", [("preface", 'Maybe[str]'), ("expected", 'str'), ("actual", 'str')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('preface', 'expected', 'actual')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        preface: Maybe[str]  #36 (line in Coconut source)
        expected: str  #36 (line in Coconut source)
        actual: str  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (preface, expected, actual,) = _coconut.data_field_getters(3)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('preface', 'expected', 'actual'))  #36 (line in Coconut source)
class Error(_coconut_union_FailureReason, _coconut.typing.NamedTuple("Error", [("info", 'Maybe[str]'), ("exception", 'BaseException')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('info', 'exception')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        info: Maybe[str]  #37 (line in Coconut source)
        exception: BaseException  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (info, exception,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('info', 'exception'))  #37 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    FailureReason = NoReason | Reason | ExpectedButGot | Error  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_FailureReason.__union_variants__ = (NoReason, Reason, ExpectedButGot, Error)  #30 (line in Coconut source)
    _coconut_union_FailureReason.__union__ = _coconut_union_FailureReason  #30 (line in Coconut source)
    FailureReason = _coconut_union_FailureReason  #30 (line in Coconut source)

class _coconut_union_ResultStatus(_coconut.union_base):  #40 (line in Coconut source)
    """
    data ResultStatus = Success | Pending (Maybe Location) (Maybe String) | Failure (Maybe Location) FailureReason
    """  #43 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[Pending], _coconut.typing.Type[Failure]], ...]]'  #40 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ResultStatus]]'  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        _coconut_union_variants = ('Success', 'Pending', 'Failure')  #40 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ResultStatus'))(_coconut_union_ResultStatus)  #40 (line in Coconut source)
class Success(_coconut_union_ResultStatus, _coconut.collections.namedtuple("Success", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class Pending(_coconut_union_ResultStatus, _coconut.typing.NamedTuple("Pending", [("location", 'Maybe[SrcLoc]'), ("reason", 'Maybe[str]')]), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('location', 'reason')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        location: Maybe[SrcLoc]  #45 (line in Coconut source)
        reason: Maybe[str]  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (location, reason,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('location', 'reason'))  #45 (line in Coconut source)
class Failure(_coconut_union_ResultStatus, _coconut.typing.NamedTuple("Failure", [("location", 'Maybe[SrcLoc]'), ("reason", 'FailureReason')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('location', 'reason')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        location: Maybe[SrcLoc]  #46 (line in Coconut source)
        reason: FailureReason  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (location, reason,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('location', 'reason'))  #46 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    ResultStatus = Success | Pending | Failure  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _coconut_union_ResultStatus.__union_variants__ = (Success, Pending, Failure)  #40 (line in Coconut source)
    _coconut_union_ResultStatus.__union__ = _coconut_union_ResultStatus  #40 (line in Coconut source)
    ResultStatus = _coconut_union_ResultStatus  #40 (line in Coconut source)

class Result(_coconut.typing.NamedTuple("Result", [("resultInfo", 'str'), ("resultStatus", 'ResultStatus')])):  #49 (line in Coconut source)
    """
    data Result = Result {resultInfo :: String, resultStatus :: ResultStatus}
    """  #52 (line in Coconut source)


    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('resultInfo', 'resultStatus')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        resultInfo: str  #49 (line in Coconut source)
        resultStatus: ResultStatus  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resultInfo, resultStatus,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resultInfo', 'resultStatus'))  #49 (line in Coconut source)

_success = Result("", Success())  #55 (line in Coconut source)


class PendingException(Exception):  #58 (line in Coconut source)
    """What pending raises: it has the location and the reason of a Pending."""  #59 (line in Coconut source)

    def __init__(self, location: Maybe[SrcLoc], reason: Maybe[str]) -> None:  #61 (line in Coconut source)
        super().__init__("pending")  #62 (line in Coconut source)
        self.location = location  # NOQA (setting an attribute of a new exception)  #63 (line in Coconut source)
        self.reason = reason  # NOQA  #64 (line in Coconut source)


#: pending :: Expectation
#: -- an example that hasn't been written yet

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA  #64 (line in Coconut source)

pending: Expectation = IO(lambda: _raise(PendingException(nothing, nothing)))  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def pendingWith(reason: str) -> Expectation:  #72 (line in Coconut source)
    """
    pendingWith :: HasCallStack => String -> Expectation
    """  #75 (line in Coconut source)
    _coconut_where_location_0 = _call_site()  #77 (line in Coconut source)


# Examples:


    return _coconut_tail_call_of(IO)(lambda: _raise(PendingException(_coconut_where_location_0, Just(reason))))  #76 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pendingWith)  #72 (line in Coconut source)


class Params(_coconut.typing.NamedTuple("Params", [("paramsQuickCheckArgs", '_QC.Args')])):  #83 (line in Coconut source)
    """
    data Params = Params {paramsQuickCheckArgs :: Args}
    """  #86 (line in Coconut source)


#: how an example gets its argument: Haskell's (a -> IO ()) -> IO ()
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('paramsQuickCheckArgs',)  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        paramsQuickCheckArgs: _QC.Args  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramsQuickCheckArgs,) = _coconut.data_field_getters(1)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    def __new__(cls, paramsQuickCheckArgs: _QC.Args=_QC.stdArgs):  #83 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (paramsQuickCheckArgs,))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #83 (line in Coconut source)
        _field_defaults = {"paramsQuickCheckArgs": __new__.__defaults__[0]}  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramsQuickCheckArgs',))  #83 (line in Coconut source)

if TYPE_CHECKING:  #90 (line in Coconut source)
    Hook = _coconut.TypeAliasType("Hook", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[T.Any]]], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    Hook = _coconut_type_alias('Hook', '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[T.Any]]], IO[T.Any]]', _coconut.globals())  #90 (line in Coconut source)



def _accepts(func: T.Any, *args: T.Tuple[T.Any, ...]) -> bool:  #93 (line in Coconut source)
    return safe_call(lambda: _inspect.signature(func).bind(*args)).error is None  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accepts)  #93 (line in Coconut source)


if TYPE_CHECKING:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def _apply(func: T.Any, arg: T.Any) -> T.Any:  #97 (line in Coconut source)
        """Calls a function with an example's argument, unless it doesn't take one."""  #97 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('0 func, arg', {"func": 'T.Any', "arg": 'T.Any', "return": 'T.Any'})  #98 (line in Coconut source)
    def _apply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
        """Calls a function with an example's argument, unless it doesn't take one."""  #97 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #97 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #97 (line in Coconut source)
        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #100 (line in Coconut source)
                func = _coconut_sentinel  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #100 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #100 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 0):  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                func = _coconut_match_set_name_func  #100 (line in Coconut source)
                if _accepts(func):  #100 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #100 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _apply:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)

                    return _coconut_tail_call_of(func)()  #100 (line in Coconut source)
                else:  #100 (line in Coconut source)
                    _coconut_match_check_0 = False  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #101 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #101 (line in Coconut source)
                func = _coconut_sentinel  #101 (line in Coconut source)
                arg = _coconut_sentinel  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #101 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #101 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_1  #101 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_2  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                func = _coconut_match_set_name_func  #101 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #101 (line in Coconut source)
                if not _accepts(func, arg) and _accepts(func):  #101 (line in Coconut source)

                    return _coconut_tail_call_of(func)()  #101 (line in Coconut source)
                else:  #101 (line in Coconut source)
                    _coconut_match_check_0 = False  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #102 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #102 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #102 (line in Coconut source)
                func = _coconut_sentinel  #102 (line in Coconut source)
                arg = _coconut_sentinel  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #102 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #102 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #102 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_4  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                func = _coconut_match_set_name_func  #102 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #102 (line in Coconut source)

                return _coconut_tail_call_of(func)(arg)  #102 (line in Coconut source)



        if _coconut_match_check_0 is False:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _apply:', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




if TYPE_CHECKING:  #105 (line in Coconut source)
    def _quickcheck_status(result: _QC.Result) -> Result:  #105 (line in Coconut source)
        """The Result of a property."""  #105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    @_coconut_match_params('0 result', {"result": '_QC.Result', "return": 'Result'})  #105 (line in Coconut source)
    def _quickcheck_status(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """The Result of a property."""  #105 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        if TYPE_CHECKING:  #105 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #105 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #105 (line in Coconut source)
        if not _coconut_match_check_1:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #108 (line in Coconut source)
                result = _coconut_sentinel  #108 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #108 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, _QC.Success):  #108 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_5  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_1 = True  #108 (line in Coconut source)
            if _coconut_match_check_1:  #108 (line in Coconut source)
                result = _coconut_match_set_name_result  #108 (line in Coconut source)

                return Result(result.output, Success())  #108 (line in Coconut source)

        if not _coconut_match_check_1:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #109 (line in Coconut source)
                result = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #109 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, _QC.Failure):  #109 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_6  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                result = _coconut_match_set_name_result  #109 (line in Coconut source)

                return Result("", _property_failure(result.theException, result))  #109 (line in Coconut source)

        if not _coconut_match_check_1:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #110 (line in Coconut source)
                result = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #110 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_7  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)
                result = _coconut_match_set_name_result  #110 (line in Coconut source)

                return Result("", Failure(nothing, Reason(result.output.removeprefix("*** ").strip())))  #110 (line in Coconut source)



        if _coconut_match_check_1 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _quickcheck_status:', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




if TYPE_CHECKING:  #113 (line in Coconut source)
    def _property_failure(exc: _coconut.typing.Optional[BaseException], result: T.Any) -> ResultStatus:  #113 (line in Coconut source)
        """Why a property failed, given what it raised."""  #113 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    @_coconut_match_params('0 exc, result', {"exc": '_coconut.typing.Optional[BaseException]', "result": 'T.Any', "return": 'ResultStatus'})  #113 (line in Coconut source)
    def _property_failure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
        """Why a property failed, given what it raised."""  #113 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #113 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

        if TYPE_CHECKING:  #113 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #113 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #113 (line in Coconut source)
        if not _coconut_match_check_2:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #116 (line in Coconut source)
                result = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                if _coconut_match_args[0] is None:  #116 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #116 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_8  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_2 = True  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)
                result = _coconut_match_set_name_result  #116 (line in Coconut source)

                return Failure(  #116 (line in Coconut source)
                    nothing, Reason("\n".join([f"{result.reason} {_numbers(result)}:",] + _arguments(result))))  #117 (line in Coconut source)

        if not _coconut_match_check_2:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #119 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #119 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #119 (line in Coconut source)
                exc = _coconut_sentinel  #119 (line in Coconut source)
                result = _coconut_sentinel  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #119 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #119 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, HUnitFailure):  #119 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_9  #119 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_10  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_2 = True  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #119 (line in Coconut source)
                result = _coconut_match_set_name_result  #119 (line in Coconut source)

                return Failure(exc.location, _with_preface(  #119 (line in Coconut source)
                    "\n".join([f"Falsifiable {_numbers(result)}:",] + _arguments(result)), exc.reason))  #120 (line in Coconut source)

        if not _coconut_match_check_2:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #122 (line in Coconut source)
                exc = _coconut_sentinel  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("exc" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], PendingException):  #122 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_args[0]  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_2 = True  #122 (line in Coconut source)
            if _coconut_match_check_2:  #122 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #122 (line in Coconut source)

                return Pending(exc.location, exc.reason)  #122 (line in Coconut source)

        if not _coconut_match_check_2:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #123 (line in Coconut source)
                exc = _coconut_sentinel  #123 (line in Coconut source)
                result = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #123 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #123 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_11  #123 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_12  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_2 = True  #123 (line in Coconut source)
            if _coconut_match_check_2:  #123 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #123 (line in Coconut source)
                result = _coconut_match_set_name_result  #123 (line in Coconut source)

                return Failure(nothing, Reason(  #123 (line in Coconut source)
                    "\n".join(["uncaught exception: " + formatException(exc), _numbers(result)] + _arguments(result))))  #124 (line in Coconut source)



        if _coconut_match_check_2 is False:  #113 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _property_failure:', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)




if TYPE_CHECKING:  #128 (line in Coconut source)
    def _with_preface(preface: str, reason: _HUnit.FailureReason) -> FailureReason:  #128 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #128 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(preface: str, reason: _HUnit.FailureReason) -> None:  #128 (line in Coconut source)
        if _coconut.isinstance(reason, _coconut.unhandled_data_type(_HUnit.Reason, 1)[0] or _HUnit.Reason) or _coconut.isinstance(reason, _coconut.unhandled_data_type(_HUnit.ExpectedButGot, 3)[0] or _HUnit.ExpectedButGot):  #128 (line in Coconut source)
            pass  #128 (line in Coconut source)
        else:  #128 (line in Coconut source)
            _coconut.match_must_be_total(reason)  #128 (line in Coconut source)

else:  #128 (line in Coconut source)
    @_coconut_match_params('2 preface, reason', {"preface": 'str', "reason": '_HUnit.FailureReason', "return": 'FailureReason'})  #128 (line in Coconut source)
    def _with_preface(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

        if TYPE_CHECKING:  #128 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #128 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        if not _coconut_match_check_3:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_set_name_preface = _coconut_sentinel  #130 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #130 (line in Coconut source)
                preface = _coconut_sentinel  #130 (line in Coconut source)
                msg = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("preface" not in _coconut_match_kwargs):  #130 (line in Coconut source)
                _coconut_match_set_name_preface = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, _HUnit.Reason):  #130 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, _HUnit.Reason, '_HUnit.Reason', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_14[0]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_3 = True  #130 (line in Coconut source)
            if _coconut_match_check_3:  #130 (line in Coconut source)
                preface = _coconut_match_set_name_preface  #130 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #130 (line in Coconut source)

                return Reason(preface + "\n" + msg)  #130 (line in Coconut source)

        if not _coconut_match_check_3:  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #131 (line in Coconut source)
                _coconut_match_set_name_preface = _coconut_sentinel  #131 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_sentinel  #131 (line in Coconut source)
                _coconut_match_set_name_expected = _coconut_sentinel  #131 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_sentinel  #131 (line in Coconut source)
                preface = _coconut_sentinel  #131 (line in Coconut source)
                more = _coconut_sentinel  #131 (line in Coconut source)
                expected = _coconut_sentinel  #131 (line in Coconut source)
                actual = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("preface" not in _coconut_match_kwargs):  #131 (line in Coconut source)
                _coconut_match_set_name_preface = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _HUnit.ExpectedButGot):  #131 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, _HUnit.ExpectedButGot, '_HUnit.ExpectedButGot', 3)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_match_temp_16[0]  #131 (line in Coconut source)
                        _coconut_match_set_name_expected = _coconut_match_temp_16[1]  #131 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_16[2]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_3 = True  #131 (line in Coconut source)
            if _coconut_match_check_3:  #131 (line in Coconut source)
                preface = _coconut_match_set_name_preface  #131 (line in Coconut source)
                more = _coconut_match_set_name_more  #131 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #131 (line in Coconut source)
                actual = _coconut_match_set_name_actual  #131 (line in Coconut source)

                return ExpectedButGot(Just("\n".join([preface,] + list(more))), expected, actual)  #132 (line in Coconut source)



        if _coconut_match_check_3 is False:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_preface:', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)




def _numbers(result: T.Any) -> str:  #135 (line in Coconut source)
    _coconut_where_shrinks_0 = f" and {_plural(result.numShrinks, 'shrink')}" if result.numShrinks else ""  #137 (line in Coconut source)


    return f"(after {_plural(result.numTests, 'test')}{_coconut_where_shrinks_0})"  #136 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers)  #135 (line in Coconut source)


def _arguments(result: T.Any) -> T.List[str]:  #140 (line in Coconut source)
    return ["  " + arg for arg in result.failingTestCase]  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arguments)  #140 (line in Coconut source)


def formatException(exc: BaseException) -> str:  #143 (line in Coconut source)
    """
    formatException :: SomeException -> String
    """  #146 (line in Coconut source)
    return f"{type(exc).__name__}\n{exc}".rstrip("\n")  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatException)  #143 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #150 (line in Coconut source)
    return f"{n} {word}" + ("" if n == 1 else "s")  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #150 (line in Coconut source)


if TYPE_CHECKING:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def _outcome(params: Params, arg: T.Any, example: T.Any) -> IO[Result]:  #153 (line in Coconut source)
        """
    The result of an example, given its argument: a Result, a bool, an
    action, a QuickCheck Property, a function from the argument (or from
    nothing) to any of those, or a list of them that all have to succeed. An
    action or function that gives anything else (such as None) succeeds.
    """  #153 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    @_coconut_match_params('3 params, arg, example', {"params": 'Params', "arg": 'T.Any', "example": 'T.Any', "return": 'IO[Result]'})  #159 (line in Coconut source)
    def _outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)
        """
    The result of an example, given its argument: a Result, a bool, an
    action, a QuickCheck Property, a function from the argument (or from
    nothing) to any of those, or a list of them that all have to succeed. An
    action or function that gives anything else (such as None) succeeds.
    """  #153 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #153 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

        if TYPE_CHECKING:  #153 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #153 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #153 (line in Coconut source)
        if not _coconut_match_check_4:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #161 (line in Coconut source)
                x = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, Result):  #161 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_4 = True  #161 (line in Coconut source)
            if _coconut_match_check_4:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(x)  #161 (line in Coconut source)

        if not _coconut_match_check_4:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #162 (line in Coconut source)
                x = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #162 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, bool):  #162 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_4 = True  #162 (line in Coconut source)
            if _coconut_match_check_4:  #162 (line in Coconut source)
                x = _coconut_match_set_name_x  #162 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(_success if x else Result("", Failure(nothing, NoReason())))  #162 (line in Coconut source)

        if not _coconut_match_check_4:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_sentinel  #163 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_sentinel  #163 (line in Coconut source)
                params = _coconut_sentinel  #163 (line in Coconut source)
                prop = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("params" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("prop" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prop")  #163 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_19, _QC.Property):  #163 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_19  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_4 = True  #163 (line in Coconut source)
            if _coconut_match_check_4:  #163 (line in Coconut source)
                params = _coconut_match_set_name_params  #163 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #163 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_quickcheck_status, _QC.quickCheckWithResult(params.paramsQuickCheckArgs._replace(chatty=False), prop))  #164 (line in Coconut source)

        if not _coconut_match_check_4:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_sentinel  #165 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #165 (line in Coconut source)
                _coconut_match_set_name_io = _coconut_sentinel  #165 (line in Coconut source)
                params = _coconut_sentinel  #165 (line in Coconut source)
                arg = _coconut_sentinel  #165 (line in Coconut source)
                io = _coconut_sentinel  #165 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("io" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("params")  #165 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #165 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("io")  #165 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_20  #165 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_21  #165 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, IO):  #165 (line in Coconut source)
                    _coconut_match_set_name_io = _coconut_match_temp_22  #165 (line in Coconut source)
                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                        _coconut_match_check_4 = True  #165 (line in Coconut source)
            if _coconut_match_check_4:  #165 (line in Coconut source)
                params = _coconut_match_set_name_params  #165 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #165 (line in Coconut source)
                io = _coconut_match_set_name_io  #165 (line in Coconut source)
# (another monad says how to run its actions)
                return _coconut_tail_call_of((bind))(io, _coconut_partial(_outcome, params, arg))  #165 (line in Coconut source)


        if not _coconut_match_check_4:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_sentinel  #167 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #167 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #167 (line in Coconut source)
                params = _coconut_sentinel  #167 (line in Coconut source)
                arg = _coconut_sentinel  #167 (line in Coconut source)
                m = _coconut_sentinel  #167 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("params")  #167 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #167 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #167 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_23  #167 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_24  #167 (line in Coconut source)
                if (defines)(_coconut_match_temp_25, "__evaluateExample__"):  #167 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_25  #167 (line in Coconut source)
                    if not _coconut_match_kwargs:  #167 (line in Coconut source)
                        _coconut_match_check_4 = True  #167 (line in Coconut source)
            if _coconut_match_check_4:  #167 (line in Coconut source)
                params = _coconut_match_set_name_params  #167 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #167 (line in Coconut source)
                m = _coconut_match_set_name_m  #167 (line in Coconut source)

                return _coconut_tail_call_of((bind))(method(m, "__evaluateExample__")(arg), _coconut_partial(_outcome, params, arg))  #167 (line in Coconut source)

        if not _coconut_match_check_4:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #170 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_sentinel  #170 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #170 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #170 (line in Coconut source)
                params = _coconut_sentinel  #170 (line in Coconut source)
                arg = _coconut_sentinel  #170 (line in Coconut source)
                xs = _coconut_sentinel  #170 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("params")  #170 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #170 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #170 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_26  #170 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_27  #170 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, list):  #170 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_28  #170 (line in Coconut source)
                    if not _coconut_match_kwargs:  #170 (line in Coconut source)
                        _coconut_match_check_4 = True  #170 (line in Coconut source)
            if _coconut_match_check_4:  #170 (line in Coconut source)
                params = _coconut_match_set_name_params  #170 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #170 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #170 (line in Coconut source)

                return _coconut_tail_call_of(_all_of)(params, arg, xs)  #170 (line in Coconut source)

        if not _coconut_match_check_4:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #171 (line in Coconut source)
                params = _coconut_sentinel  #171 (line in Coconut source)
                arg = _coconut_sentinel  #171 (line in Coconut source)
                func = _coconut_sentinel  #171 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("params")  #171 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #171 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #171 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_29  #171 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_30  #171 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_31  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_4 = True  #171 (line in Coconut source)
            if _coconut_match_check_4:  #171 (line in Coconut source)
                params = _coconut_match_set_name_params  #171 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #171 (line in Coconut source)
                func = _coconut_match_set_name_func  #171 (line in Coconut source)
                if callable(func):  #171 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(IO(lambda: _apply(func, arg)), _coconut_partial(_outcome, params, arg))  #171 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut_match_check_4 = False  #171 (line in Coconut source)

        if not _coconut_match_check_4:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
            if _coconut_match_args_len == 3:  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_4 = True  #172 (line in Coconut source)
            if _coconut_match_check_4:  #172 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(_success)  #172 (line in Coconut source)



        if _coconut_match_check_4 is False:  #153 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outcome:', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)




@_coconut_tco  #175 (line in Coconut source)
def _all_of(params: Params, arg: T.Any, examples: T.List[T.Any]) -> IO[Result]:  #175 (line in Coconut source)
    if not examples:  #176 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(_success)  #176 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_outcome(params, arg, examples[0]),  #176 (line in Coconut source)
        (lambda result: _all_of(params, arg, examples[1:]) if (isinstance)(result.resultStatus, Success) else pure(result)))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #175 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _hooked_property(hook: Hook, prop: _QC.Property) -> _QC.Property:  #181 (line in Coconut source)
    return _coconut_tail_call_of(_QC.Property)(lambda n, r: _hooked_rose(hook, lambda: prop.rose(n, r)))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hooked_property)  #181 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _hooked_rose(hook: Hook, test: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #185 (line in Coconut source)
    """The outcome of a test that runs inside of a hook, as do those that it shrinks to."""  #186 (line in Coconut source)
    done: IORef[T.Any] = unIO(newIORef(None))  #187 (line in Coconut source)
# (a hook that fails makes the test fail)
    ran = safe_call(lambda: unIO(hook(lambda _: (bind)(IO(test), _coconut_partial(writeIORef, done)))))  #189 (line in Coconut source)
    rose = unIO(readIORef(done))  #190 (line in Coconut source)
    if ran.error is not None:  #192 (line in Coconut source)
        return _coconut_tail_call_of(_QC._Rose)(_QC._Outcome(False, error=ran.error))  #192 (line in Coconut source)
    if rose is None:  #193 (line in Coconut source)
        return rose  #193 (line in Coconut source)
    return _coconut_tail_call_of(rose._replace)(children=lambda: unfold(_coconut_partial(_next_rose, hook), iter(rose.children())))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hooked_rose)  #185 (line in Coconut source)


def _next_rose(hook: Hook, roses: T.Iterator[T.Any]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Iterator[T.Any]])]:  #198 (line in Coconut source)
    _coconut_where_rose_0 = _hooked_rose(hook, lambda: next(roses, None))  #200 (line in Coconut source)


    return (_coconut_where_rose_0, roses) if _coconut_where_rose_0 is not None else None  #199 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_rose)  #198 (line in Coconut source)


@do  #203 (line in Coconut source)
async def evaluateExample(example: T.Any, params: Params, hook: Hook) -> IO[Result]:  #204 (line in Coconut source)
    """
    evaluateExample :: Example e => e -> Params -> (ActionWith (Arg e) -> IO ()) -> ProgressCallback -> IO Result
    -- runs an example inside of its hooks
    -- if example is a QuickCheck property, the hooks run around each test of
    --  it; if it's a function that gives one, they run once around them all
    """  #210 (line in Coconut source)
    if (isinstance)(example, _QC.Property):  #211 (line in Coconut source)
        return _outcome(params, (), _hooked_property(hook, example))  #212 (line in Coconut source)
    ref = await newIORef(_success)  #213 (line in Coconut source)
    await hook(lambda arg: (bind)(_outcome(params, arg, example), _coconut_partial(writeIORef, ref)))  #214 (line in Coconut source)
    return readIORef(ref)  #215 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluateExample)  #203 (line in Coconut source)


if TYPE_CHECKING:  #218 (line in Coconut source)
    def _exception_status(exc: BaseException) -> ResultStatus:  #218 (line in Coconut source)
        """What an exception from an example says about it."""  #218 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #218 (line in Coconut source)
else:  #218 (line in Coconut source)
    @_coconut_match_params('0 exc', {"exc": 'BaseException', "return": 'ResultStatus'})  #218 (line in Coconut source)
    def _exception_status(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #218 (line in Coconut source)
        """What an exception from an example says about it."""  #218 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #218 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #218 (line in Coconut source)

        if TYPE_CHECKING:  #218 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #218 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #218 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #218 (line in Coconut source)
        if not _coconut_match_check_5:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
            if TYPE_CHECKING:  #221 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #221 (line in Coconut source)
                exc = _coconut_sentinel  #221 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #221 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, PendingException):  #221 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_32  #221 (line in Coconut source)
                    if not _coconut_match_kwargs:  #221 (line in Coconut source)
                        _coconut_match_check_5 = True  #221 (line in Coconut source)
            if _coconut_match_check_5:  #221 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #221 (line in Coconut source)

                return Pending(exc.location, exc.reason)  #221 (line in Coconut source)

        if not _coconut_match_check_5:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
            if TYPE_CHECKING:  #222 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #222 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #222 (line in Coconut source)
                exc = _coconut_sentinel  #222 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #222 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_33, HUnitFailure):  #222 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_33  #222 (line in Coconut source)
                    if not _coconut_match_kwargs:  #222 (line in Coconut source)
                        _coconut_match_check_5 = True  #222 (line in Coconut source)
            if _coconut_match_check_5:  #222 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #222 (line in Coconut source)

                return Failure(exc.location, _hunit_reason(exc.reason))  #222 (line in Coconut source)

        if not _coconut_match_check_5:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #223 (line in Coconut source)
            if TYPE_CHECKING:  #223 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #223 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #223 (line in Coconut source)
                exc = _coconut_sentinel  #223 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #223 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, AssertionError):  #223 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_34  #223 (line in Coconut source)
                    if not _coconut_match_kwargs:  #223 (line in Coconut source)
                        _coconut_match_check_5 = True  #223 (line in Coconut source)
            if _coconut_match_check_5:  #223 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #223 (line in Coconut source)

                return Failure(_raised_at(exc), Reason(str(exc) or "assertion failed"))  #223 (line in Coconut source)

        if not _coconut_match_check_5:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #224 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #224 (line in Coconut source)
                exc = _coconut_sentinel  #224 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #224 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_35  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_5 = True  #224 (line in Coconut source)
            if _coconut_match_check_5:  #224 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #224 (line in Coconut source)

                return Failure(nothing, Error(nothing, exc))  #224 (line in Coconut source)



        if _coconut_match_check_5 is False:  #218 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exception_status:', _coconut_match_args, _coconut_match_kwargs)  #218 (line in Coconut source)




if TYPE_CHECKING:  #227 (line in Coconut source)
    def _hunit_reason(reason: _HUnit.FailureReason) -> FailureReason:  #227 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #227 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(reason: _HUnit.FailureReason) -> None:  #227 (line in Coconut source)
        if _coconut.isinstance(reason, _coconut.unhandled_data_type(_HUnit.Reason, 1)[0] or _HUnit.Reason) or _coconut.isinstance(reason, _coconut.unhandled_data_type(_HUnit.ExpectedButGot, 3)[0] or _HUnit.ExpectedButGot):  #227 (line in Coconut source)
            pass  #227 (line in Coconut source)
        else:  #227 (line in Coconut source)
            _coconut.match_must_be_total(reason)  #227 (line in Coconut source)

else:  #227 (line in Coconut source)
    @_coconut_match_params('1 reason', {"reason": '_HUnit.FailureReason', "return": 'FailureReason'})  #227 (line in Coconut source)
    def _hunit_reason(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #227 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)

        if TYPE_CHECKING:  #227 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #227 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
        if not _coconut_match_check_6:  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #229 (line in Coconut source)
                msg = _coconut_sentinel  #229 (line in Coconut source)
            if _coconut_match_args_len == 1:  #229 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, _HUnit.Reason):  #229 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, _HUnit.Reason, '_HUnit.Reason', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #229 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_37[0]  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_6 = True  #229 (line in Coconut source)
            if _coconut_match_check_6:  #229 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #229 (line in Coconut source)

                return Reason(msg)  #229 (line in Coconut source)

        if not _coconut_match_check_6:  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #230 (line in Coconut source)
                _coconut_match_set_name_preface = _coconut_sentinel  #230 (line in Coconut source)
                _coconut_match_set_name_expected = _coconut_sentinel  #230 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_sentinel  #230 (line in Coconut source)
                preface = _coconut_sentinel  #230 (line in Coconut source)
                expected = _coconut_sentinel  #230 (line in Coconut source)
                actual = _coconut_sentinel  #230 (line in Coconut source)
            if _coconut_match_args_len == 1:  #230 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #230 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, _HUnit.ExpectedButGot):  #230 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, _HUnit.ExpectedButGot, '_HUnit.ExpectedButGot', 3)  # type: _coconut_matched_fields  #230 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #230 (line in Coconut source)
                        _coconut_match_set_name_preface = _coconut_match_temp_39[0]  #230 (line in Coconut source)
                        _coconut_match_set_name_expected = _coconut_match_temp_39[1]  #230 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_39[2]  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_6 = True  #230 (line in Coconut source)
            if _coconut_match_check_6:  #230 (line in Coconut source)
                preface = _coconut_match_set_name_preface  #230 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #230 (line in Coconut source)
                actual = _coconut_match_set_name_actual  #230 (line in Coconut source)

                return ExpectedButGot(preface, expected, actual)  #230 (line in Coconut source)



        if _coconut_match_check_6 is False:  #227 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hunit_reason:', _coconut_match_args, _coconut_match_kwargs)  #227 (line in Coconut source)




@_coconut_tco  #233 (line in Coconut source)
def _raised_at(exc: BaseException) -> Maybe[SrcLoc]:  #233 (line in Coconut source)
    """Where exc was raised."""  #234 (line in Coconut source)
    tracebacks = unfold(lambda tb: (tb, tb.tb_next) if tb is not None else None, exc.__traceback__)  #235 (line in Coconut source)
    frames = [(tb.tb_frame, tb.tb_lineno) for tb in tracebacks if not _is_runtime(tb.tb_frame)]  #236 (line in Coconut source)
    if frames:  #237 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_location(*frames[-1]))  #237 (line in Coconut source)
    return nothing  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raised_at)  #233 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def safeEvaluate(action: IO[Result]) -> IO[Result]:  #240 (line in Coconut source)
    """
    safeEvaluate :: IO Result -> IO Result
    -- turns exceptions into failures, or into pending examples
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda result: (  #245 (line in Coconut source)
        Result("", _exception_status(result.x)) if (isinstance)(result, Left) else result.x),  #246 (line in Coconut source)
        try_(action, Exception))  #245 (line in Coconut source)


# Trees of items:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeEvaluate)  #240 (line in Coconut source)


class Item(_coconut.typing.NamedTuple("Item", [("itemRequirement", 'str'), ("itemLocation", 'Maybe[SrcLoc]'), ("itemIsParallelizable", 'Maybe[bool]'), ("itemIsFocused", 'bool'), ("itemExample", '_coconut.typing.Callable[[Params, Hook], IO[Result]]')])):  #253 (line in Coconut source)
    """
    data Item a = Item {itemRequirement :: String, itemLocation :: Maybe Location, itemIsParallelizable :: Maybe Bool, itemIsFocused :: Bool, itemExample :: ...}
    """  #262 (line in Coconut source)


    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('itemRequirement', 'itemLocation', 'itemIsParallelizable', 'itemIsFocused', 'itemExample')  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        itemRequirement: str  #253 (line in Coconut source)
        itemLocation: Maybe[SrcLoc]  #253 (line in Coconut source)
        itemIsParallelizable: Maybe[bool]  #253 (line in Coconut source)
        itemIsFocused: bool  #253 (line in Coconut source)
        itemExample: _coconut.typing.Callable[[Params, Hook], IO[Result]]  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (itemRequirement, itemLocation, itemIsParallelizable, itemIsFocused, itemExample,) = _coconut.data_field_getters(5)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('itemRequirement', 'itemLocation', 'itemIsParallelizable', 'itemIsFocused', 'itemExample'))  #253 (line in Coconut source)

class _coconut_union_Tree(_coconut.union_base):  #265 (line in Coconut source)
    """
    data Tree c a = Node String [Tree c a] | NodeWithCleanup (Maybe (String, Location)) c [Tree c a] | Leaf a
    """  #268 (line in Coconut source)
    __slots__ = ()  #265 (line in Coconut source)
    if TYPE_CHECKING:  #265 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Node], _coconut.typing.Type[NodeWithCleanup], _coconut.typing.Type[Leaf]], ...]]'  #265 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tree]]'  #265 (line in Coconut source)
    else:  #265 (line in Coconut source)
        _coconut_union_variants = ('Node', 'NodeWithCleanup', 'Leaf')  #265 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Tree'))(_coconut_union_Tree)  #265 (line in Coconut source)
class Node(_coconut_union_Tree, _coconut.typing.NamedTuple("Node", [("label", 'str'), ("children", 'T.Tuple[Tree, ...]')]), _coconut.union_variant):  #269 (line in Coconut source)
    __slots__ = ()  #269 (line in Coconut source)
    _coconut_is_data = True  #269 (line in Coconut source)
    __match_args__ = ('label', 'children')  #269 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #269 (line in Coconut source)
    def __eq__(self, other):  #269 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #269 (line in Coconut source)
    def __hash__(self):  #269 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #269 (line in Coconut source)
    if not TYPE_CHECKING:  #269 (line in Coconut source)
        label: str  #269 (line in Coconut source)
        children: T.Tuple[Tree, ...]  #269 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #269 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #269 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #269 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #269 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #269 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, children,) = _coconut.data_field_getters(2)  #269 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #269 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'children'))  #269 (line in Coconut source)
class NodeWithCleanup(_coconut_union_Tree, _coconut.typing.NamedTuple("NodeWithCleanup", [("cleanup", 'IO[T.Any]'), ("children", 'T.Tuple[Tree, ...]')]), _coconut.union_variant):  #270 (line in Coconut source)
    __slots__ = ()  #270 (line in Coconut source)
    _coconut_is_data = True  #270 (line in Coconut source)
    __match_args__ = ('cleanup', 'children')  #270 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #270 (line in Coconut source)
    def __eq__(self, other):  #270 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #270 (line in Coconut source)
    def __hash__(self):  #270 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #270 (line in Coconut source)
    if not TYPE_CHECKING:  #270 (line in Coconut source)
        cleanup: IO[T.Any]  #270 (line in Coconut source)
        children: T.Tuple[Tree, ...]  #270 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #270 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #270 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #270 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #270 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #270 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cleanup, children,) = _coconut.data_field_getters(2)  #270 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #270 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cleanup', 'children'))  #270 (line in Coconut source)
class Leaf(_coconut_union_Tree, _coconut.typing.NamedTuple("Leaf", [("item", 'Item')]), _coconut.union_variant):  #271 (line in Coconut source)
    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ('item',)  #271 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        item: Item  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #271 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #271 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (item,) = _coconut.data_field_getters(1)  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('item',))  #271 (line in Coconut source)


if TYPE_CHECKING:  #265 (line in Coconut source)
    Tree = Node | NodeWithCleanup | Leaf  #265 (line in Coconut source)
else:  #265 (line in Coconut source)
    _coconut_union_Tree.__union_variants__ = (Node, NodeWithCleanup, Leaf)  #265 (line in Coconut source)
    _coconut_union_Tree.__union__ = _coconut_union_Tree  #265 (line in Coconut source)
    Tree = _coconut_union_Tree  #265 (line in Coconut source)

if TYPE_CHECKING:  #274 (line in Coconut source)
    SpecTree = _coconut.TypeAliasType("SpecTree", 'Tree')  # type: _coconut.typing.TypeAlias  #274 (line in Coconut source)
else:  #274 (line in Coconut source)
    SpecTree = _coconut_type_alias('SpecTree', 'Tree', _coconut.globals())  #274 (line in Coconut source)

if TYPE_CHECKING:  #275 (line in Coconut source)
    Forest = _coconut.TypeAliasType("Forest", 'T.Tuple[Tree, ...]')  # type: _coconut.typing.TypeAlias  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    Forest = _coconut_type_alias('Forest', 'T.Tuple[Tree, ...]', _coconut.globals())  #275 (line in Coconut source)



if TYPE_CHECKING:  #278 (line in Coconut source)
    def _map_items(func: _coconut.typing.Callable[[Item], Item], tree: Tree) -> Tree:  #278 (line in Coconut source)
        """Changes every item of a tree."""  #278 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #278 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(func: _coconut.typing.Callable[[Item], Item], tree: Tree) -> None:  #278 (line in Coconut source)
        if _coconut.isinstance(tree, Node) or _coconut.isinstance(tree, NodeWithCleanup) or _coconut.isinstance(tree, Leaf):  #278 (line in Coconut source)
            pass  #278 (line in Coconut source)
        else:  #278 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #278 (line in Coconut source)

else:  #278 (line in Coconut source)
    @_coconut_match_params('2 func, tree', {"func": '_coconut.typing.Callable[[Item], Item]', "tree": 'Tree', "return": 'Tree'})  #278 (line in Coconut source)
    def _map_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #278 (line in Coconut source)
        """Changes every item of a tree."""  #278 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #278 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #278 (line in Coconut source)

        if TYPE_CHECKING:  #278 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #278 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #278 (line in Coconut source)
        if not _coconut_match_check_7:  #281 (line in Coconut source)
            if TYPE_CHECKING:  #281 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #281 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #281 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #281 (line in Coconut source)
                func = _coconut_sentinel  #281 (line in Coconut source)
                name = _coconut_sentinel  #281 (line in Coconut source)
                children = _coconut_sentinel  #281 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #281 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #281 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #281 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Node):  #281 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Node and _coconut.len(_coconut_match_temp_40) == 2 else _coconut_match_data_fields(_coconut_match_temp_40, Node, 'Node', 2)  #281 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #281 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_41[0]  #281 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_41[1]  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_7 = True  #281 (line in Coconut source)
            if _coconut_match_check_7:  #281 (line in Coconut source)
                func = _coconut_match_set_name_func  #281 (line in Coconut source)
                name = _coconut_match_set_name_name  #281 (line in Coconut source)
                children = _coconut_match_set_name_children  #281 (line in Coconut source)

                return Node(name, tuple(map(_coconut_partial(_map_items, func), children)))  #281 (line in Coconut source)

        if not _coconut_match_check_7:  #282 (line in Coconut source)
            if TYPE_CHECKING:  #282 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #282 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #282 (line in Coconut source)
                _coconut_match_set_name_cleanup = _coconut_sentinel  #282 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #282 (line in Coconut source)
                func = _coconut_sentinel  #282 (line in Coconut source)
                cleanup = _coconut_sentinel  #282 (line in Coconut source)
                children = _coconut_sentinel  #282 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #282 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #282 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #282 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, NodeWithCleanup):  #282 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is NodeWithCleanup and _coconut.len(_coconut_match_temp_42) == 2 else _coconut_match_data_fields(_coconut_match_temp_42, NodeWithCleanup, 'NodeWithCleanup', 2)  #282 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #282 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_43[0]  #282 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_43[1]  #282 (line in Coconut source)
                        if not _coconut_match_kwargs:  #282 (line in Coconut source)
                            _coconut_match_check_7 = True  #282 (line in Coconut source)
            if _coconut_match_check_7:  #282 (line in Coconut source)
                func = _coconut_match_set_name_func  #282 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #282 (line in Coconut source)
                children = _coconut_match_set_name_children  #282 (line in Coconut source)

                return NodeWithCleanup(cleanup, tuple(map(_coconut_partial(_map_items, func), children)))  #282 (line in Coconut source)

        if not _coconut_match_check_7:  #283 (line in Coconut source)
            if TYPE_CHECKING:  #283 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #283 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #283 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_sentinel  #283 (line in Coconut source)
                func = _coconut_sentinel  #283 (line in Coconut source)
                item = _coconut_sentinel  #283 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #283 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #283 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #283 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Leaf):  #283 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is Leaf and _coconut.len(_coconut_match_temp_44) == 1 else _coconut_match_data_fields(_coconut_match_temp_44, Leaf, 'Leaf', 1)  #283 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #283 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_45[0]  #283 (line in Coconut source)
                        if not _coconut_match_kwargs:  #283 (line in Coconut source)
                            _coconut_match_check_7 = True  #283 (line in Coconut source)
            if _coconut_match_check_7:  #283 (line in Coconut source)
                func = _coconut_match_set_name_func  #283 (line in Coconut source)
                item = _coconut_match_set_name_item  #283 (line in Coconut source)

                return Leaf(func(item))  #283 (line in Coconut source)



        if _coconut_match_check_7 is False:  #278 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_items:', _coconut_match_args, _coconut_match_kwargs)  #278 (line in Coconut source)




if TYPE_CHECKING:  #286 (line in Coconut source)
    def _filter_tree(pred: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Tuple[str, ...], str]), Item], bool], groups: T.Tuple[str, ...], tree: Tree) -> Forest:  #286 (line in Coconut source)
        """
    The items that pred holds for (given their path), without the groups that
    are left empty.
    """  #286 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #286 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(pred: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Tuple[str, ...], str]), Item], bool], groups: T.Tuple[str, ...], tree: Tree) -> None:  #286 (line in Coconut source)
        if _coconut.isinstance(tree, Node) or _coconut.isinstance(tree, NodeWithCleanup) or _coconut.isinstance(tree, Leaf):  #286 (line in Coconut source)
            pass  #286 (line in Coconut source)
        else:  #286 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #286 (line in Coconut source)

else:  #286 (line in Coconut source)
    @_coconut_match_params('0 pred, groups, tree', {"pred": '_coconut.typing.Callable[[(_coconut.typing.Tuple[T.Tuple[str, ...], str]), Item], bool]', "groups": 'T.Tuple[str, ...]', "tree": 'Tree', "return": 'Forest'})  #286 (line in Coconut source)
    def _filter_tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #286 (line in Coconut source)
        """
    The items that pred holds for (given their path), without the groups that
    are left empty.
    """  #286 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #286 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #286 (line in Coconut source)

        if TYPE_CHECKING:  #286 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #286 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #286 (line in Coconut source)
        if not _coconut_match_check_8:  #292 (line in Coconut source)
            if TYPE_CHECKING:  #292 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_sentinel  #292 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_sentinel  #292 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #292 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #292 (line in Coconut source)
                pred = _coconut_sentinel  #292 (line in Coconut source)
                groups = _coconut_sentinel  #292 (line in Coconut source)
                name = _coconut_sentinel  #292 (line in Coconut source)
                children = _coconut_sentinel  #292 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pred" not in _coconut_match_kwargs) and ("groups" not in _coconut_match_kwargs):  #292 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #292 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[1]  #292 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2]  #292 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Node):  #292 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is Node and _coconut.len(_coconut_match_temp_46) == 2 else _coconut_match_data_fields(_coconut_match_temp_46, Node, 'Node', 2)  #292 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #292 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_47[0]  #292 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_47[1]  #292 (line in Coconut source)
                        if not _coconut_match_kwargs:  #292 (line in Coconut source)
                            _coconut_match_check_8 = True  #292 (line in Coconut source)
            if _coconut_match_check_8:  #292 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #292 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #292 (line in Coconut source)
                name = _coconut_match_set_name_name  #292 (line in Coconut source)
                children = _coconut_match_set_name_children  #292 (line in Coconut source)

                _coconut_where_kept_0 = _filter_forest(pred, groups + (name,), children)  #293 (line in Coconut source)
                return (Node(name, _coconut_where_kept_0),) if _coconut_where_kept_0 else ()  #292 (line in Coconut source)


        if not _coconut_match_check_8:  #294 (line in Coconut source)
            if TYPE_CHECKING:  #294 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #294 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_sentinel  #294 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_sentinel  #294 (line in Coconut source)
                _coconut_match_set_name_cleanup = _coconut_sentinel  #294 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #294 (line in Coconut source)
                pred = _coconut_sentinel  #294 (line in Coconut source)
                groups = _coconut_sentinel  #294 (line in Coconut source)
                cleanup = _coconut_sentinel  #294 (line in Coconut source)
                children = _coconut_sentinel  #294 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pred" not in _coconut_match_kwargs) and ("groups" not in _coconut_match_kwargs):  #294 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #294 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[1]  #294 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2]  #294 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, NodeWithCleanup):  #294 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is NodeWithCleanup and _coconut.len(_coconut_match_temp_48) == 2 else _coconut_match_data_fields(_coconut_match_temp_48, NodeWithCleanup, 'NodeWithCleanup', 2)  #294 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #294 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_49[0]  #294 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_49[1]  #294 (line in Coconut source)
                        if not _coconut_match_kwargs:  #294 (line in Coconut source)
                            _coconut_match_check_8 = True  #294 (line in Coconut source)
            if _coconut_match_check_8:  #294 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #294 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #294 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #294 (line in Coconut source)
                children = _coconut_match_set_name_children  #294 (line in Coconut source)

                _coconut_where_kept_1 = _filter_forest(pred, groups, children)  #295 (line in Coconut source)
                return (NodeWithCleanup(cleanup, _coconut_where_kept_1),) if _coconut_where_kept_1 else ()  #294 (line in Coconut source)


        if not _coconut_match_check_8:  #296 (line in Coconut source)
            if TYPE_CHECKING:  #296 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #296 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_sentinel  #296 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_sentinel  #296 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #296 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_sentinel  #296 (line in Coconut source)
                pred = _coconut_sentinel  #296 (line in Coconut source)
                groups = _coconut_sentinel  #296 (line in Coconut source)
                tree = _coconut_sentinel  #296 (line in Coconut source)
                item = _coconut_sentinel  #296 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("groups" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tree" in _coconut_match_kwargs)):  #296 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #296 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("groups")  #296 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tree")  #296 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Leaf):  #296 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_50  #296 (line in Coconut source)
                    _coconut_match_set_name_groups = _coconut_match_temp_51  #296 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_temp_52  #296 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is Leaf and _coconut.len(_coconut_match_temp_52) == 1 else _coconut_match_data_fields(_coconut_match_temp_52, Leaf, 'Leaf', 1)  #296 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #296 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_53[0]  #296 (line in Coconut source)
                        if not _coconut_match_kwargs:  #296 (line in Coconut source)
                            _coconut_match_check_8 = True  #296 (line in Coconut source)
            if _coconut_match_check_8:  #296 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #296 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #296 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #296 (line in Coconut source)
                item = _coconut_match_set_name_item  #296 (line in Coconut source)

                return (tree,) if pred((groups, item.itemRequirement), item) else ()  #296 (line in Coconut source)



        if _coconut_match_check_8 is False:  #286 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _filter_tree:', _coconut_match_args, _coconut_match_kwargs)  #286 (line in Coconut source)




def _filter_forest(  #299 (line in Coconut source)
    pred: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Tuple[str, ...], str]), Item], bool], groups: T.Tuple[str, ...], forest: Forest  #300 (line in Coconut source)
    ) -> Forest:  #301 (line in Coconut source)
    return tuple((kept for tree in forest for kept in _filter_tree(pred, groups, tree)))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filter_forest)  #299 (line in Coconut source)


def _items(forest: Forest) -> T.List[Item]:  #305 (line in Coconut source)
    return [item for tree in forest for item in _tree_items(tree)]  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #305 (line in Coconut source)


if TYPE_CHECKING:  #308 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    def _tree_items(tree: Tree) -> T.List[Item]:  #308 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #308 (line in Coconut source)
else:  #308 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    @_coconut_match_params('0 tree', {"tree": 'Tree', "return": 'T.List[Item]'})  #309 (line in Coconut source)
    def _tree_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #308 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #308 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #308 (line in Coconut source)

        if TYPE_CHECKING:  #308 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #308 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #308 (line in Coconut source)
        if not _coconut_match_check_9:  #310 (line in Coconut source)
            if TYPE_CHECKING:  #310 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_sentinel  #310 (line in Coconut source)
                item = _coconut_sentinel  #310 (line in Coconut source)
            if _coconut_match_args_len == 1:  #310 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Leaf):  #310 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is Leaf and _coconut.len(_coconut_match_temp_54) == 1 else _coconut_match_data_fields(_coconut_match_temp_54, Leaf, 'Leaf', 1)  #310 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #310 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_55[0]  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_9 = True  #310 (line in Coconut source)
            if _coconut_match_check_9:  #310 (line in Coconut source)
                item = _coconut_match_set_name_item  #310 (line in Coconut source)

                return [item,]  #310 (line in Coconut source)

        if not _coconut_match_check_9:  # type: ignore  #311 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #311 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #311 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  # type: ignore  #311 (line in Coconut source)
                tree = _coconut_sentinel  # type: ignore  #311 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tree" in _coconut_match_kwargs)):  # type: ignore  #311 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tree")  # type: ignore  #311 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_56  # type: ignore  #311 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #311 (line in Coconut source)
                    _coconut_match_check_9 = True  # type: ignore  #311 (line in Coconut source)
            if _coconut_match_check_9:  # type: ignore  #311 (line in Coconut source)
                tree = _coconut_match_set_name_tree  # type: ignore  #311 (line in Coconut source)

                return _coconut_tail_call_of(_items)(tree.children)  # type: ignore  #311 (line in Coconut source)


# Specs:



        if _coconut_match_check_9 is False:  #308 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tree_items:', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #317 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #329 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #331 (line in Coconut source)
if TYPE_CHECKING:  #317 (line in Coconut source)
    class _coconut_data_fields_SpecM(_coconut.typing.Tuple['IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #317 (line in Coconut source)
        __match_args__ = ('runSpecM',)  #317 (line in Coconut source)
        def __new__(cls, runSpecM: 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]'):  #317 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #317 (line in Coconut source)
        @_coconut.property  #317 (line in Coconut source)
        def runSpecM(self) -> 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]':  #317 (line in Coconut source)
            raise _coconut.NotImplementedError()  #317 (line in Coconut source)
else:  #317 (line in Coconut source)
    class _coconut_data_fields_SpecM(_coconut.typing.NamedTuple("SpecM", [("runSpecM", 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #317 (line in Coconut source)
        __slots__ = ()  #317 (line in Coconut source)
class SpecM(_coconut_data_fields_SpecM[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #317 (line in Coconut source)
    """
    newtype SpecM b a
    -- a monad that collects spec items, over IO (see runIO); a Spec is a
    --  SpecM () (). It's also a Monoid
    """  #322 (line in Coconut source)
# (so that pytest doesn't try to collect it)
    __slots__ = ()  #317 (line in Coconut source)
    _coconut_is_data = True  #317 (line in Coconut source)
    __match_args__ = ('runSpecM',)  #317 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #317 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #317 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #317 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #317 (line in Coconut source)
    def __eq__(self, other):  #317 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #317 (line in Coconut source)
    def __hash__(self):  #317 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #317 (line in Coconut source)
    if not TYPE_CHECKING:  #317 (line in Coconut source)
        runSpecM: IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]  #317 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #317 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #317 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #317 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #317 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runSpecM,) = _coconut.data_field_getters(1)  #317 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #317 (line in Coconut source)
    __test__ = False  #324 (line in Coconut source)

    @staticmethod  #326 (line in Coconut source)
    def __pure__(x: T.Any) -> SpecM[T.Any]:  #327 (line in Coconut source)
        return SpecM(IO.__pure__((x, ())))  #327 (line in Coconut source)


    @_coconut_tco  #329 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> SpecM[_coconut_typevar_B_0]:  #329 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda x: SpecM.__pure__(func(x)))  #329 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], SpecM[_coconut_typevar_B_1]]) -> SpecM[_coconut_typevar_B_1]:  #331 (line in Coconut source)
        @_coconut_tco  #332 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #332 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
            _coconut_match_check_10 = False  #332 (line in Coconut source)
            if TYPE_CHECKING:  #332 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #332 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #332 (line in Coconut source)
                x = _coconut_sentinel  #332 (line in Coconut source)
                before = _coconut_sentinel  #332 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #332 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #332 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #332 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
            if _coconut_match_args_len == 1:  #332 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #332 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_57) == 2):  #332 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_57[0]  #332 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_57[1]  #332 (line in Coconut source)
                    if not _coconut_match_kwargs:  #332 (line in Coconut source)
                        _coconut_match_check_10 = True  #332 (line in Coconut source)
            if _coconut_match_check_10:  #332 (line in Coconut source)
                x = _coconut_match_set_name_x  #332 (line in Coconut source)
                before = _coconut_match_set_name_before  #332 (line in Coconut source)
            if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #332 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, before)) => (func(x) `asTypeOf` _none).runSpecM |> fmap$(def ((y, after)) => (y, before + after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #332 (line in Coconut source)
            if _coconut_match_check_10 is False:  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, before)) => (func(x) `asTypeOf` _none).runSpecM |> fmap$(def ((y, after)) => (y, before + after))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
            if TYPE_CHECKING:  #332 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((y, before + after)) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #333 (line in Coconut source)
            else:  #332 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #332 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
                    _coconut_match_check_11 = False  #332 (line in Coconut source)
                    if TYPE_CHECKING:  #332 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #332 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_sentinel  #332 (line in Coconut source)
                        y = _coconut_sentinel  #332 (line in Coconut source)
                        after = _coconut_sentinel  #332 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #332 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #332 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #332 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #332 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_args[0]  #332 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_58) == 2):  #332 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_58[0]  #332 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut_match_temp_58[1]  #332 (line in Coconut source)
                            if not _coconut_match_kwargs:  #332 (line in Coconut source)
                                _coconut_match_check_11 = True  #332 (line in Coconut source)
                    if _coconut_match_check_11:  #332 (line in Coconut source)
                        y = _coconut_match_set_name_y  #332 (line in Coconut source)
                        after = _coconut_match_set_name_after  #332 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #332 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, before)) => (func(x) `asTypeOf` _none).runSpecM |> fmap$(def ((y, after)) => (y, before + after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #332 (line in Coconut source)
                    if _coconut_match_check_11 is False:  #332 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, before)) => (func(x) `asTypeOf` _none).runSpecM |> fmap$(def ((y, after)) => (y, before + after))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
                    return (y, before + after)  #333 (line in Coconut source)

            return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((y, before + after)) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), ((asTypeOf)(func(x), _none)).runSpecM)  #333 (line in Coconut source)

        return SpecM((bind)(self.runSpecM, (_coconut_lambda_0)))  #332 (line in Coconut source)


    @staticmethod  #336 (line in Coconut source)
    @_coconut_tco  #337 (line in Coconut source)
    def __liftIO__(io: IO[T.Any]) -> SpecM[T.Any]:  #337 (line in Coconut source)
        return _coconut_tail_call_of(runIO)(io)  #337 (line in Coconut source)


    @_coconut_tco  #339 (line in Coconut source)
    def __mappend__(self, other: SpecM[_coconut_typevar_A_0]) -> SpecM[_coconut_typevar_A_0]:  #339 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda _: other)  #339 (line in Coconut source)


    @staticmethod  #341 (line in Coconut source)
    def __mempty__() -> SpecM[T.Any]:  #342 (line in Coconut source)
        return _none  #342 (line in Coconut source)


    def __repr__(self) -> str:  #344 (line in Coconut source)
        return "<Spec>"  #344 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runSpecM',))  #344 (line in Coconut source)

if TYPE_CHECKING:  #347 (line in Coconut source)
    Spec = _coconut.TypeAliasType("Spec", 'SpecM[T.Any]')  # type: _coconut.typing.TypeAlias  #347 (line in Coconut source)
else:  #347 (line in Coconut source)
    Spec = _coconut_type_alias('Spec', 'SpecM[T.Any]', _coconut.globals())  #347 (line in Coconut source)



_none: Spec = SpecM.__pure__(())  #350 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #350 (line in Coconut source)


def fromSpecList(forest: _coconut.typing.Iterable[Tree]) -> Spec:  #353 (line in Coconut source)
    """
    fromSpecList :: [SpecTree a] -> SpecWith a
    """  #356 (line in Coconut source)
    return SpecM(IO.__pure__(((), tuple(forest))))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSpecList)  #353 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #360 (line in Coconut source)

def runIO(action: IO[_coconut_typevar_A_1]) -> SpecM[_coconut_typevar_A_1]:  #360 (line in Coconut source)
    """
    runIO :: IO r -> SpecM a r
    -- runs an action while the spec is being built, before any of it runs
    """  #364 (line in Coconut source)
    return SpecM((fmap)(lambda x: (x, ()), action))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIO)  #360 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def _joined(specs: _coconut.typing.Iterable[Spec]) -> Spec:  #368 (line in Coconut source)
    """Several specs, one after another."""  #369 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(mapM_(ident, specs), _none)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #368 (line in Coconut source)


def mapSpecForest(func: _coconut.typing.Callable[[Forest], Forest], *specs: Spec) -> Spec:  #373 (line in Coconut source)
    """
    mapSpecForest :: ([SpecTree a] -> [SpecTree b]) -> SpecM a r -> SpecM b r
    """  #376 (line in Coconut source)
    if TYPE_CHECKING:  #377 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((x, func(forest))) for [x, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #377 (line in Coconut source)
    else:  #377 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #377 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #377 (line in Coconut source)
            _coconut_match_check_12 = False  #377 (line in Coconut source)
            if TYPE_CHECKING:  #377 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #377 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #377 (line in Coconut source)
                x = _coconut_sentinel  #377 (line in Coconut source)
                forest = _coconut_sentinel  #377 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #377 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #377 (line in Coconut source)
            if _coconut_match_args_len == 1:  #377 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #377 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 2):  #377 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_59[0]  #377 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_match_temp_59[1]  #377 (line in Coconut source)
                    if not _coconut_match_kwargs:  #377 (line in Coconut source)
                        _coconut_match_check_12 = True  #377 (line in Coconut source)
            if _coconut_match_check_12:  #377 (line in Coconut source)
                x = _coconut_match_set_name_x  #377 (line in Coconut source)
                forest = _coconut_match_set_name_forest  #377 (line in Coconut source)
            if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #377 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'SpecM(_joined(specs).runSpecM |> fmap$(def ((x, forest)) => (x, func(forest))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #377 (line in Coconut source)
            if _coconut_match_check_12 is False:  #377 (line in Coconut source)
                raise _coconut_FunctionMatchError('SpecM(_joined(specs).runSpecM |> fmap$(def ((x, forest)) => (x, func(forest))))', _coconut_match_args, _coconut_match_kwargs)  #377 (line in Coconut source)
            return (x, func(forest))  #377 (line in Coconut source)

    return SpecM((fmap)(((lambda _coconut_lambda_arg_0: ([((x, func(forest))) for [x, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2), _joined(specs).runSpecM))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSpecForest)  #373 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def mapSpecItem_(func: _coconut.typing.Callable[[Item], Item], *specs: Spec) -> Spec:  #380 (line in Coconut source)
    """
    mapSpecItem_ :: (Item a -> Item b) -> SpecWith a -> SpecWith b
    """  #383 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecForest)(lambda forest: tuple(map(_coconut_partial(_map_items, func), forest)), *specs)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSpecItem_)  #380 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def modifyParams(func: _coconut.typing.Callable[[Params], Params], *specs: Spec) -> Spec:  #387 (line in Coconut source)
    """
    modifyParams :: (Params -> Params) -> SpecWith a -> SpecWith a
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecItem_)(lambda item: item._replace(itemExample=lambda ps, hook: item.itemExample(func(ps), hook)), *specs)  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyParams)  #387 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def describe(name: str, *specs: Spec) -> Spec:  #394 (line in Coconut source)
    """
    describe :: HasCallStack => String -> SpecWith a -> SpecWith a
    -- a group of examples: describe("reverse", it(...), it(...))
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecForest)(lambda forest: (Node(name or "(no description given)", forest),), *specs)  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(describe)  #394 (line in Coconut source)


context = describe  #402 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def it(name: str, example: T.Any) -> Spec:  #405 (line in Coconut source)
    """
    it :: (HasCallStack, Example a) => String -> a -> SpecWith (Arg a)
    -- an example can be an expectation, a bool, a QuickCheck property, a
    --  list of examples, or a function that gives one of those (or just
    --  uses assert), whose argument (if it has one) comes from a hook, such
    --  as before
    """  #412 (line in Coconut source)
    return _coconut_tail_call_of(fromSpecList)([Leaf(Item(name, _call_site(), nothing, False, _coconut_base_compose(_coconut_partial(evaluateExample, example), (safeEvaluate, 0, False)))),])  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(it)  #405 (line in Coconut source)


specify = it  #416 (line in Coconut source)


def example(expectation: Expectation) -> Expectation:  #419 (line in Coconut source)
    """
    example :: Expectation -> Expectation
    -- does nothing (in Haskell, it settles the type of an example)
    """  #423 (line in Coconut source)
    return expectation  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(example)  #419 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def _pending_all(*specs: Spec) -> Spec:  #427 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecItem_)(lambda item: item._replace(itemExample=const(pending)), *specs)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pending_all)  #427 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def xit(name: str, example: T.Any) -> Spec:  #431 (line in Coconut source)
    """
    xit :: (HasCallStack, Example a) => String -> a -> SpecWith (Arg a)
    -- it, but pending
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(_pending_all)(it(name, example))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xit)  #431 (line in Coconut source)


xspecify = xit  #439 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def xdescribe(name: str, *specs: Spec) -> Spec:  #442 (line in Coconut source)
    """
    xdescribe :: HasCallStack => String -> SpecWith a -> SpecWith a
    -- describe, but with everything in it pending
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of(_pending_all)(describe(name, *specs))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xdescribe)  #442 (line in Coconut source)


xcontext = xdescribe  #450 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def focus(*specs: Spec) -> Spec:  #453 (line in Coconut source)
    """
    focus :: SpecWith a -> SpecWith a
    -- if anything is focused, then only what's focused runs
    """  #457 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecForest)(_focus_forest, *specs)  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(focus)  #453 (line in Coconut source)


def _focus_forest(forest: Forest) -> Forest:  #461 (line in Coconut source)
    return forest if any((item.itemIsFocused for item in _items(forest))) else tuple(  #462 (line in Coconut source)
        (_map_items(lambda item: item._replace(itemIsFocused=True), tree) for tree in forest))  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_focus_forest)  #461 (line in Coconut source)


fit = _coconut_base_compose(it, (focus, 0, False))  #467 (line in Coconut source)
fspecify = fit  #468 (line in Coconut source)
fdescribe = _coconut_base_compose(describe, (focus, 0, False))  #469 (line in Coconut source)
fcontext = fdescribe  #470 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def _set_parallel(value: bool, *specs: Spec) -> Spec:  #473 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecItem_)(  #474 (line in Coconut source)
        lambda item: item._replace(itemIsParallelizable=(alt)(item.itemIsParallelizable, Just(value))), *specs)  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_parallel)  #473 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def parallel(*specs: Spec) -> Spec:  #479 (line in Coconut source)
    """
    parallel :: SpecWith a -> SpecWith a
    -- runs examples in threads (still showing them in order)
    """  #483 (line in Coconut source)
    return _coconut_tail_call_of(_set_parallel)(True, *specs)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parallel)  #479 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def sequential(*specs: Spec) -> Spec:  #487 (line in Coconut source)
    """
    sequential :: SpecWith a -> SpecWith a
    -- undoes a parallel around it
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(_set_parallel)(False, *specs)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequential)  #487 (line in Coconut source)


__all__ = [  #495 (line in Coconut source)
    "NoReason",  #496 (line in Coconut source)
    "Reason",  #497 (line in Coconut source)
    "ExpectedButGot",  #498 (line in Coconut source)
    "Error",  #499 (line in Coconut source)
    "Success",  #500 (line in Coconut source)
    "Pending",  #501 (line in Coconut source)
    "Failure",  #502 (line in Coconut source)
    "Hook",  #503 (line in Coconut source)
    "Node",  #504 (line in Coconut source)
    "NodeWithCleanup",  #505 (line in Coconut source)
    "Leaf",  #506 (line in Coconut source)
    "SpecTree",  #507 (line in Coconut source)
    "Forest",  #508 (line in Coconut source)
    "Spec",  #509 (line in Coconut source)
    "evaluateExample",  #510 (line in Coconut source)
    "FailureReason",  #511 (line in Coconut source)
    "ResultStatus",  #512 (line in Coconut source)
    "Result",  #513 (line in Coconut source)
    "PendingException",  #514 (line in Coconut source)
    "pending",  #515 (line in Coconut source)
    "pendingWith",  #516 (line in Coconut source)
    "Params",  #517 (line in Coconut source)
    "safeEvaluate",  #518 (line in Coconut source)
    "formatException",  #519 (line in Coconut source)
    "Item",  #520 (line in Coconut source)
    "Tree",  #521 (line in Coconut source)
    "SpecM",  #522 (line in Coconut source)
    "fromSpecList",  #523 (line in Coconut source)
    "runIO",  #524 (line in Coconut source)
    "mapSpecForest",  #525 (line in Coconut source)
    "mapSpecItem_",  #526 (line in Coconut source)
    "modifyParams",  #527 (line in Coconut source)
    "describe",  #528 (line in Coconut source)
    "context",  #529 (line in Coconut source)
    "it",  #530 (line in Coconut source)
    "specify",  #531 (line in Coconut source)
    "example",  #532 (line in Coconut source)
    "xit",  #533 (line in Coconut source)
    "xspecify",  #534 (line in Coconut source)
    "xdescribe",  #535 (line in Coconut source)
    "xcontext",  #536 (line in Coconut source)
    "focus",  #537 (line in Coconut source)
    "fit",  #538 (line in Coconut source)
    "fspecify",  #539 (line in Coconut source)
    "fdescribe",  #540 (line in Coconut source)
    "fcontext",  #541 (line in Coconut source)
    "parallel",  #542 (line in Coconut source)
    "sequential"]  #543 (line in Coconut source)
