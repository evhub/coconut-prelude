#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcab7c6c2

# Compiled with Coconut version 3.4.0-post_dev17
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
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.base.classes import Monadic  #12 (line in Coconut source)
from prelude.base.classes import alt  #12 (line in Coconut source)
from prelude.base.classes import asTypeOf  #12 (line in Coconut source)
from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.foldable import mapM_  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.do_notation import do  #16 (line in Coconut source)
from prelude.Control.Exception import try_  #17 (line in Coconut source)
from prelude.Data.IORef import IORef  #18 (line in Coconut source)
from prelude.Data.IORef import newIORef  #18 (line in Coconut source)
from prelude.Data.IORef import readIORef  #18 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #18 (line in Coconut source)
from prelude.GHC.Stack import SrcLoc  #19 (line in Coconut source)
from prelude.GHC.Stack import _is_runtime  #19 (line in Coconut source)
from prelude.GHC.Stack import _location  #19 (line in Coconut source)
from prelude.Test.HUnit import HUnitFailure  #20 (line in Coconut source)
from prelude.Test.HUnit import _raise  #20 (line in Coconut source)
import prelude.Test.HUnit as _HUnit  #21 (line in Coconut source)
from prelude.Test.Hspec.Expectations import Expectation  #22 (line in Coconut source)
from prelude.Test.Hspec.Expectations import _call_site  #22 (line in Coconut source)
import prelude.Test.QuickCheck as _QC  #23 (line in Coconut source)


# Results:


class _coconut_union_FailureReason(_coconut.union_base):  #29 (line in Coconut source)
    """
    data FailureReason = NoReason | Reason String | ExpectedButGot (Maybe String) String String | Error (Maybe String) SomeException
    """  #32 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoReason], _coconut.typing.Type[Reason], _coconut.typing.Type[ExpectedButGot], _coconut.typing.Type[Error]], ...]]'  #29 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FailureReason]]'  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        _coconut_union_variants = ('NoReason', 'Reason', 'ExpectedButGot', 'Error')  #29 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FailureReason'))(_coconut_union_FailureReason)  #29 (line in Coconut source)
class NoReason(_coconut_union_FailureReason, _coconut.collections.namedtuple("NoReason", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class Reason(_coconut_union_FailureReason, _coconut.typing.NamedTuple("Reason", [("message", 'str')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('message',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        message: str  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #34 (line in Coconut source)
class ExpectedButGot(_coconut_union_FailureReason, _coconut.typing.NamedTuple("ExpectedButGot", [("preface", 'Maybe[str]'), ("expected", 'str'), ("actual", 'str')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('preface', 'expected', 'actual')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        preface: Maybe[str]  #35 (line in Coconut source)
        expected: str  #35 (line in Coconut source)
        actual: str  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (preface, expected, actual,) = _coconut.data_field_getters(3)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('preface', 'expected', 'actual'))  #35 (line in Coconut source)
class Error(_coconut_union_FailureReason, _coconut.typing.NamedTuple("Error", [("info", 'Maybe[str]'), ("exception", 'BaseException')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('info', 'exception')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        info: Maybe[str]  #36 (line in Coconut source)
        exception: BaseException  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (info, exception,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('info', 'exception'))  #36 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    FailureReason = NoReason | Reason | ExpectedButGot | Error  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_FailureReason.__union_variants__ = (NoReason, Reason, ExpectedButGot, Error)  #29 (line in Coconut source)
    _coconut_union_FailureReason.__union__ = _coconut_union_FailureReason  #29 (line in Coconut source)
    FailureReason = _coconut_union_FailureReason  #29 (line in Coconut source)

class _coconut_union_ResultStatus(_coconut.union_base):  #39 (line in Coconut source)
    """
    data ResultStatus = Success | Pending (Maybe Location) (Maybe String) | Failure (Maybe Location) FailureReason
    """  #42 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[Pending], _coconut.typing.Type[Failure]], ...]]'  #39 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ResultStatus]]'  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        _coconut_union_variants = ('Success', 'Pending', 'Failure')  #39 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ResultStatus'))(_coconut_union_ResultStatus)  #39 (line in Coconut source)
class Success(_coconut_union_ResultStatus, _coconut.collections.namedtuple("Success", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

class Pending(_coconut_union_ResultStatus, _coconut.typing.NamedTuple("Pending", [("location", 'Maybe[SrcLoc]'), ("reason", 'Maybe[str]')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('location', 'reason')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        location: Maybe[SrcLoc]  #44 (line in Coconut source)
        reason: Maybe[str]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (location, reason,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('location', 'reason'))  #44 (line in Coconut source)
class Failure(_coconut_union_ResultStatus, _coconut.typing.NamedTuple("Failure", [("location", 'Maybe[SrcLoc]'), ("reason", 'FailureReason')]), _coconut.union_variant):  #45 (line in Coconut source)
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
        reason: FailureReason  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (location, reason,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('location', 'reason'))  #45 (line in Coconut source)


if TYPE_CHECKING:  #39 (line in Coconut source)
    ResultStatus = Success | Pending | Failure  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _coconut_union_ResultStatus.__union_variants__ = (Success, Pending, Failure)  #39 (line in Coconut source)
    _coconut_union_ResultStatus.__union__ = _coconut_union_ResultStatus  #39 (line in Coconut source)
    ResultStatus = _coconut_union_ResultStatus  #39 (line in Coconut source)

class Result(_coconut.typing.NamedTuple("Result", [("resultInfo", 'str'), ("resultStatus", 'ResultStatus')])):  #48 (line in Coconut source)
    """
    data Result = Result {resultInfo :: String, resultStatus :: ResultStatus}
    """  #51 (line in Coconut source)


    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('resultInfo', 'resultStatus')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        resultInfo: str  #48 (line in Coconut source)
        resultStatus: ResultStatus  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resultInfo, resultStatus,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resultInfo', 'resultStatus'))  #48 (line in Coconut source)

_success = Result("", Success())  #54 (line in Coconut source)


class PendingException(Exception):  #57 (line in Coconut source)
    """What pending raises: it has the location and the reason of a Pending."""  #58 (line in Coconut source)

    def __init__(self, location: Maybe[SrcLoc], reason: Maybe[str]) -> None:  #60 (line in Coconut source)
        super().__init__("pending")  #61 (line in Coconut source)
        self.location = location  # NOQA (setting an attribute of a new exception)  #62 (line in Coconut source)
        self.reason = reason  # NOQA  #63 (line in Coconut source)


#: pending :: Expectation
#: -- an example that hasn't been written yet

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA  #63 (line in Coconut source)

pending: Expectation = IO(lambda: _raise(PendingException(nothing, nothing)))  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def pendingWith(reason: str) -> Expectation:  #71 (line in Coconut source)
    """
    pendingWith :: HasCallStack => String -> Expectation
    """  #74 (line in Coconut source)
    _coconut_where_location_0 = _call_site()  #76 (line in Coconut source)


# Examples:


    return _coconut_tail_call_of(IO)(lambda: _raise(PendingException(_coconut_where_location_0, Just(reason))))  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pendingWith)  #71 (line in Coconut source)


class Params(_coconut.typing.NamedTuple("Params", [("paramsQuickCheckArgs", '_QC.Args')])):  #82 (line in Coconut source)
    """
    data Params = Params {paramsQuickCheckArgs :: Args}
    """  #85 (line in Coconut source)


#: how an example gets its argument: Haskell's (a -> IO ()) -> IO ()
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('paramsQuickCheckArgs',)  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        paramsQuickCheckArgs: _QC.Args  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramsQuickCheckArgs,) = _coconut.data_field_getters(1)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    def __new__(cls, paramsQuickCheckArgs: _QC.Args=_QC.stdArgs):  #82 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (paramsQuickCheckArgs,))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #82 (line in Coconut source)
        _field_defaults = {"paramsQuickCheckArgs": __new__.__defaults__[0]}  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramsQuickCheckArgs',))  #82 (line in Coconut source)

if TYPE_CHECKING:  #89 (line in Coconut source)
    Hook: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[T.Any]]], IO[T.Any]]'  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    Hook = _coconut_type_alias('Hook', '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[T.Any]]], IO[T.Any]]', _coconut.globals())  #89 (line in Coconut source)



def _accepts(func: T.Any, *args: T.Tuple[T.Any, ...]) -> bool:  #92 (line in Coconut source)
    return safe_call(lambda: _inspect.signature(func).bind(*args)).error is None  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accepts)  #92 (line in Coconut source)


if TYPE_CHECKING:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def _apply(func: T.Any, arg: T.Any) -> T.Any:  #96 (line in Coconut source)
        """Calls a function with an example's argument, unless it doesn't take one."""  #96 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    @_coconut_match_params('0 func, arg', {"func": 'T.Any', "arg": 'T.Any', "return": 'T.Any'})  #97 (line in Coconut source)
    def _apply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)
        """Calls a function with an example's argument, unless it doesn't take one."""  #96 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        if TYPE_CHECKING:  #96 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #96 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #96 (line in Coconut source)
        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #99 (line in Coconut source)
                func = _coconut_sentinel  #99 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #99 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #99 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #99 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 0):  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                func = _coconut_match_set_name_func  #99 (line in Coconut source)
                if _accepts(func):  #99 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #99 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _apply:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)

                    return _coconut_tail_call_of(func)()  #99 (line in Coconut source)
                else:  #99 (line in Coconut source)
                    _coconut_match_check_0 = False  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #100 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #100 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #100 (line in Coconut source)
                func = _coconut_sentinel  #100 (line in Coconut source)
                arg = _coconut_sentinel  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #100 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #100 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_1  #100 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_2  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                func = _coconut_match_set_name_func  #100 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #100 (line in Coconut source)
                if not _accepts(func, arg) and _accepts(func):  #100 (line in Coconut source)

                    return _coconut_tail_call_of(func)()  #100 (line in Coconut source)
                else:  #100 (line in Coconut source)
                    _coconut_match_check_0 = False  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #101 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #101 (line in Coconut source)
                func = _coconut_sentinel  #101 (line in Coconut source)
                arg = _coconut_sentinel  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #101 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #101 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #101 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_4  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                func = _coconut_match_set_name_func  #101 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #101 (line in Coconut source)

                return _coconut_tail_call_of(func)(arg)  #101 (line in Coconut source)



        if _coconut_match_check_0 is False:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _apply:', _coconut_match_args)  #96 (line in Coconut source)




if TYPE_CHECKING:  #104 (line in Coconut source)
    def _quickcheck_status(result: _QC.Result) -> Result:  #104 (line in Coconut source)
        """The Result of a property."""  #104 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    @_coconut_match_params('0 result', {"result": '_QC.Result', "return": 'Result'})  #104 (line in Coconut source)
    def _quickcheck_status(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """The Result of a property."""  #104 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        if TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #104 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not _coconut_match_check_1:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #107 (line in Coconut source)
                result = _coconut_sentinel  #107 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #107 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, _QC.Success):  #107 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_5  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_match_check_1:  #107 (line in Coconut source)
                result = _coconut_match_set_name_result  #107 (line in Coconut source)

                return Result(result.output, Success())  #107 (line in Coconut source)

        if not _coconut_match_check_1:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #108 (line in Coconut source)
                result = _coconut_sentinel  #108 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #108 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, _QC.Failure):  #108 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_6  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_1 = True  #108 (line in Coconut source)
            if _coconut_match_check_1:  #108 (line in Coconut source)
                result = _coconut_match_set_name_result  #108 (line in Coconut source)

                return Result("", _property_failure(result.theException, result))  #108 (line in Coconut source)

        if not _coconut_match_check_1:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #109 (line in Coconut source)
                result = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #109 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_7  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                result = _coconut_match_set_name_result  #109 (line in Coconut source)

                return Result("", Failure(nothing, Reason(result.output.removeprefix("*** ").strip())))  #109 (line in Coconut source)



        if _coconut_match_check_1 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _quickcheck_status:', _coconut_match_args)  #104 (line in Coconut source)




if TYPE_CHECKING:  #112 (line in Coconut source)
    def _property_failure(exc: _coconut.typing.Optional[BaseException], result: T.Any) -> ResultStatus:  #112 (line in Coconut source)
        """Why a property failed, given what it raised."""  #112 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    @_coconut_match_params('0 exc, result', {"exc": '_coconut.typing.Optional[BaseException]', "result": 'T.Any', "return": 'ResultStatus'})  #112 (line in Coconut source)
    def _property_failure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
        """Why a property failed, given what it raised."""  #112 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #112 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #112 (line in Coconut source)
        if not _coconut_match_check_2:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #115 (line in Coconut source)
                result = _coconut_sentinel  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                if _coconut_match_args[0] is None:  #115 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #115 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_8  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_2 = True  #115 (line in Coconut source)
            if _coconut_match_check_2:  #115 (line in Coconut source)
                result = _coconut_match_set_name_result  #115 (line in Coconut source)

                return Failure(  #115 (line in Coconut source)
                    nothing, Reason("\n".join(["{_coconut_format_0} {_coconut_format_1}:".format(_coconut_format_0=(result.reason), _coconut_format_1=(_numbers(result))),] + _arguments(result))))  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #118 (line in Coconut source)
                exc = _coconut_sentinel  #118 (line in Coconut source)
                result = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #118 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #118 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, HUnitFailure):  #118 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_9  #118 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_10  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_2 = True  #118 (line in Coconut source)
            if _coconut_match_check_2:  #118 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #118 (line in Coconut source)
                result = _coconut_match_set_name_result  #118 (line in Coconut source)

                return Failure(exc.location, _with_preface(  #118 (line in Coconut source)
                    "\n".join(["Falsifiable {_coconut_format_0}:".format(_coconut_format_0=(_numbers(result))),] + _arguments(result)), exc.reason))  #119 (line in Coconut source)

        if not _coconut_match_check_2:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #121 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #121 (line in Coconut source)
                exc = _coconut_sentinel  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("exc" not in _coconut_match_kwargs):  #121 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], PendingException):  #121 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_args[0]  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_2 = True  #121 (line in Coconut source)
            if _coconut_match_check_2:  #121 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #121 (line in Coconut source)

                return Pending(exc.location, exc.reason)  #121 (line in Coconut source)

        if not _coconut_match_check_2:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #122 (line in Coconut source)
                exc = _coconut_sentinel  #122 (line in Coconut source)
                result = _coconut_sentinel  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #122 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #122 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_11  #122 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_12  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_2 = True  #122 (line in Coconut source)
            if _coconut_match_check_2:  #122 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #122 (line in Coconut source)
                result = _coconut_match_set_name_result  #122 (line in Coconut source)

                return Failure(nothing, Reason(  #122 (line in Coconut source)
                    "\n".join(["uncaught exception: " + formatException(exc), _numbers(result)] + _arguments(result))))  #123 (line in Coconut source)



        if _coconut_match_check_2 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _property_failure:', _coconut_match_args)  #112 (line in Coconut source)




if TYPE_CHECKING:  #127 (line in Coconut source)
    def _with_preface(preface: str, reason: _HUnit.FailureReason) -> FailureReason:  #127 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #127 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(preface: str, reason: _HUnit.FailureReason) -> None:  #127 (line in Coconut source)
        if _coconut.isinstance(reason, _HUnit.Reason) or _coconut.isinstance(reason, _HUnit.ExpectedButGot):  #127 (line in Coconut source)
            pass  #127 (line in Coconut source)
        else:  #127 (line in Coconut source)
            _coconut.match_must_be_total(reason)  #127 (line in Coconut source)

else:  #127 (line in Coconut source)
    @_coconut_match_params('2 preface, reason', {"preface": 'str', "reason": '_HUnit.FailureReason', "return": 'FailureReason'})  #127 (line in Coconut source)
    def _with_preface(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        if TYPE_CHECKING:  #127 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #127 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        if not _coconut_match_check_3:  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_set_name_preface = _coconut_sentinel  #129 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #129 (line in Coconut source)
                preface = _coconut_sentinel  #129 (line in Coconut source)
                msg = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("preface" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                _coconut_match_set_name_preface = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, _HUnit.Reason):  #129 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, _HUnit.Reason, '_HUnit.Reason', 1)  #129 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_14[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_3 = True  #129 (line in Coconut source)
            if _coconut_match_check_3:  #129 (line in Coconut source)
                preface = _coconut_match_set_name_preface  #129 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #129 (line in Coconut source)

                return Reason(preface + "\n" + msg)  #129 (line in Coconut source)

        if not _coconut_match_check_3:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                _coconut_match_set_name_preface = _coconut_sentinel  #130 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_sentinel  #130 (line in Coconut source)
                _coconut_match_set_name_expected = _coconut_sentinel  #130 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_sentinel  #130 (line in Coconut source)
                preface = _coconut_sentinel  #130 (line in Coconut source)
                more = _coconut_sentinel  #130 (line in Coconut source)
                expected = _coconut_sentinel  #130 (line in Coconut source)
                actual = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("preface" not in _coconut_match_kwargs):  #130 (line in Coconut source)
                _coconut_match_set_name_preface = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _HUnit.ExpectedButGot):  #130 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, _HUnit.ExpectedButGot, '_HUnit.ExpectedButGot', 3)  #130 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_match_temp_16[0]  #130 (line in Coconut source)
                        _coconut_match_set_name_expected = _coconut_match_temp_16[1]  #130 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_16[2]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_3 = True  #130 (line in Coconut source)
            if _coconut_match_check_3:  #130 (line in Coconut source)
                preface = _coconut_match_set_name_preface  #130 (line in Coconut source)
                more = _coconut_match_set_name_more  #130 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #130 (line in Coconut source)
                actual = _coconut_match_set_name_actual  #130 (line in Coconut source)

                return ExpectedButGot(Just("\n".join([preface,] + list(more))), expected, actual)  #131 (line in Coconut source)



        if _coconut_match_check_3 is False:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_preface:', _coconut_match_args)  #127 (line in Coconut source)




def _numbers(result: T.Any) -> str:  #134 (line in Coconut source)
    _coconut_where_shrinks_0 = " and {_coconut_format_0}".format(_coconut_format_0=(_plural(result.numShrinks, 'shrink'))) if result.numShrinks else ""  #136 (line in Coconut source)


    return "(after {_coconut_format_0}{_coconut_format_1})".format(_coconut_format_0=(_plural(result.numTests, 'test')), _coconut_format_1=(_coconut_where_shrinks_0))  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers)  #134 (line in Coconut source)


def _arguments(result: T.Any) -> T.List[str]:  #139 (line in Coconut source)
    return ["  " + arg for arg in result.failingTestCase]  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arguments)  #139 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def formatException(exc: BaseException) -> str:  #142 (line in Coconut source)
    """
    formatException :: SomeException -> String
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of("{_coconut_format_0}\n{_coconut_format_1}".format(_coconut_format_0=(type(exc).__name__), _coconut_format_1=(exc)).rstrip)("\n")  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatException)  #142 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #149 (line in Coconut source)
    return "{_coconut_format_0} {_coconut_format_1}".format(_coconut_format_0=(n), _coconut_format_1=(word)) + ("" if n == 1 else "s")  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #149 (line in Coconut source)


if TYPE_CHECKING:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def _outcome(params: Params, arg: T.Any, example: T.Any) -> IO[Result]:  #152 (line in Coconut source)
        """
    The result of an example, given its argument: a Result, a bool, an
    action, a QuickCheck Property, a function from the argument (or from
    nothing) to any of those, or a list of them that all have to succeed. An
    action or function that gives anything else (such as None) succeeds.
    """  #152 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_match_params('3 params, arg, example', {"params": 'Params', "arg": 'T.Any', "example": 'T.Any', "return": 'IO[Result]'})  #158 (line in Coconut source)
    def _outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
        """
    The result of an example, given its argument: a Result, a bool, an
    action, a QuickCheck Property, a function from the argument (or from
    nothing) to any of those, or a list of them that all have to succeed. An
    action or function that gives anything else (such as None) succeeds.
    """  #152 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #152 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #152 (line in Coconut source)
        if not _coconut_match_check_4:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #160 (line in Coconut source)
                x = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, Result):  #160 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_4 = True  #160 (line in Coconut source)
            if _coconut_match_check_4:  #160 (line in Coconut source)
                x = _coconut_match_set_name_x  #160 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(x)  #160 (line in Coconut source)

        if not _coconut_match_check_4:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #161 (line in Coconut source)
                x = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, bool):  #161 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_4 = True  #161 (line in Coconut source)
            if _coconut_match_check_4:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(_success if x else Result("", Failure(nothing, NoReason())))  #161 (line in Coconut source)

        if not _coconut_match_check_4:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_sentinel  #162 (line in Coconut source)
                params = _coconut_sentinel  #162 (line in Coconut source)
                prop = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("params" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("prop" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_args[0]  #162 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prop")  #162 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_19, _QC.Property):  #162 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_19  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_4 = True  #162 (line in Coconut source)
            if _coconut_match_check_4:  #162 (line in Coconut source)
                params = _coconut_match_set_name_params  #162 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #162 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_quickcheck_status, _QC.quickCheckWithResult(params.paramsQuickCheckArgs._replace(chatty=False), prop))  #163 (line in Coconut source)

        if not _coconut_match_check_4:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_io = _coconut_sentinel  #164 (line in Coconut source)
                params = _coconut_sentinel  #164 (line in Coconut source)
                arg = _coconut_sentinel  #164 (line in Coconut source)
                io = _coconut_sentinel  #164 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("io" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("params")  #164 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #164 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("io")  #164 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, IO):  #164 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_20  #164 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_21  #164 (line in Coconut source)
                    _coconut_match_set_name_io = _coconut_match_temp_22  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_4 = True  #164 (line in Coconut source)
            if _coconut_match_check_4:  #164 (line in Coconut source)
                params = _coconut_match_set_name_params  #164 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #164 (line in Coconut source)
                io = _coconut_match_set_name_io  #164 (line in Coconut source)

                return _coconut_tail_call_of((bind))(io, _coconut_partial(_outcome, params, arg))  #164 (line in Coconut source)

        if not _coconut_match_check_4:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_sentinel  #165 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #165 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #165 (line in Coconut source)
                params = _coconut_sentinel  #165 (line in Coconut source)
                arg = _coconut_sentinel  #165 (line in Coconut source)
                xs = _coconut_sentinel  #165 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("params")  #165 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #165 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #165 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_25, list):  #165 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_23  #165 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_24  #165 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_25  #165 (line in Coconut source)
                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                        _coconut_match_check_4 = True  #165 (line in Coconut source)
            if _coconut_match_check_4:  #165 (line in Coconut source)
                params = _coconut_match_set_name_params  #165 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #165 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #165 (line in Coconut source)

                return _coconut_tail_call_of(_all_of)(params, arg, xs)  #165 (line in Coconut source)

        if not _coconut_match_check_4:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #166 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #166 (line in Coconut source)
                params = _coconut_sentinel  #166 (line in Coconut source)
                arg = _coconut_sentinel  #166 (line in Coconut source)
                func = _coconut_sentinel  #166 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("params")  #166 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #166 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #166 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_26  #166 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_27  #166 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_28  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_4 = True  #166 (line in Coconut source)
            if _coconut_match_check_4:  #166 (line in Coconut source)
                params = _coconut_match_set_name_params  #166 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #166 (line in Coconut source)
                func = _coconut_match_set_name_func  #166 (line in Coconut source)
                if callable(func):  #166 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(IO(lambda: _apply(func, arg)), _coconut_partial(_outcome, params, arg))  #166 (line in Coconut source)
                else:  #166 (line in Coconut source)
                    _coconut_match_check_4 = False  #166 (line in Coconut source)

        if not _coconut_match_check_4:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
            if _coconut_match_args_len == 3:  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_4 = True  #167 (line in Coconut source)
            if _coconut_match_check_4:  #167 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(_success)  #167 (line in Coconut source)



        if _coconut_match_check_4 is False:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outcome:', _coconut_match_args)  #152 (line in Coconut source)




@_coconut_tco  #170 (line in Coconut source)
def _all_of(params: Params, arg: T.Any, examples: T.List[T.Any]) -> IO[Result]:  #170 (line in Coconut source)
    if not examples:  #171 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(_success)  #171 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_outcome(params, arg, examples[0]),  #171 (line in Coconut source)
        (lambda result: _all_of(params, arg, examples[1:]) if (isinstance)(result.resultStatus, Success) else pure(result)))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #170 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _hooked_property(hook: Hook, prop: _QC.Property) -> _QC.Property:  #176 (line in Coconut source)
    return _coconut_tail_call_of(_QC.Property)(lambda n, r: _hooked_rose(hook, lambda: prop.rose(n, r)))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hooked_property)  #176 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _hooked_rose(hook: Hook, test: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #180 (line in Coconut source)
    """The outcome of a test that runs inside of a hook, as do those that it shrinks to."""  #181 (line in Coconut source)
    done: IORef[T.Any] = unIO(newIORef(None))  #182 (line in Coconut source)
# (a hook that fails makes the test fail)
    ran = safe_call(lambda: unIO(hook(lambda _: (bind)(IO(test), _coconut_partial(writeIORef, done)))))  #184 (line in Coconut source)
    rose = unIO(readIORef(done))  #185 (line in Coconut source)
    if ran.error is not None:  #187 (line in Coconut source)
        return _coconut_tail_call_of(_QC._Rose)(_QC._Outcome(False, error=ran.error))  #187 (line in Coconut source)
    if rose is None:  #188 (line in Coconut source)
        return rose  #188 (line in Coconut source)
    return _coconut_tail_call_of(rose._replace)(children=lambda: unfold(_coconut_partial(_next_rose, hook), iter(rose.children())))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hooked_rose)  #180 (line in Coconut source)


def _next_rose(hook: Hook, roses: T.Iterator[T.Any]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Iterator[T.Any]])]:  #193 (line in Coconut source)
    _coconut_where_rose_0 = _hooked_rose(hook, lambda: next(roses, None))  #195 (line in Coconut source)


    return (_coconut_where_rose_0, roses) if _coconut_where_rose_0 is not None else None  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_rose)  #193 (line in Coconut source)


@do  #198 (line in Coconut source)
async def evaluateExample(example: T.Any, params: Params, hook: Hook) -> IO[Result]:  #199 (line in Coconut source)
    """
    evaluateExample :: Example e => e -> Params -> (ActionWith (Arg e) -> IO ()) -> ProgressCallback -> IO Result
    -- runs an example inside of its hooks
    -- if example is a QuickCheck property, the hooks run around each test of
    --  it; if it's a function that gives one, they run once around them all
    """  #205 (line in Coconut source)
    if (isinstance)(example, _QC.Property):  #206 (line in Coconut source)
        return _outcome(params, (), _hooked_property(hook, example))  #207 (line in Coconut source)
    ref = await newIORef(_success)  #208 (line in Coconut source)
    await hook(lambda arg: (bind)(_outcome(params, arg, example), _coconut_partial(writeIORef, ref)))  #209 (line in Coconut source)
    return readIORef(ref)  #210 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluateExample)  #198 (line in Coconut source)


if TYPE_CHECKING:  #213 (line in Coconut source)
    def _exception_status(exc: BaseException) -> ResultStatus:  #213 (line in Coconut source)
        """What an exception from an example says about it."""  #213 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #213 (line in Coconut source)
else:  #213 (line in Coconut source)
    @_coconut_match_params('0 exc', {"exc": 'BaseException', "return": 'ResultStatus'})  #213 (line in Coconut source)
    def _exception_status(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)
        """What an exception from an example says about it."""  #213 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #213 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #213 (line in Coconut source)

        if TYPE_CHECKING:  #213 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #213 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #213 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #213 (line in Coconut source)
        if not _coconut_match_check_5:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
            if TYPE_CHECKING:  #216 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #216 (line in Coconut source)
                exc = _coconut_sentinel  #216 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #216 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, PendingException):  #216 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_29  #216 (line in Coconut source)
                    if not _coconut_match_kwargs:  #216 (line in Coconut source)
                        _coconut_match_check_5 = True  #216 (line in Coconut source)
            if _coconut_match_check_5:  #216 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #216 (line in Coconut source)

                return Pending(exc.location, exc.reason)  #216 (line in Coconut source)

        if not _coconut_match_check_5:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #217 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #217 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #217 (line in Coconut source)
                exc = _coconut_sentinel  #217 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #217 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, HUnitFailure):  #217 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_30  #217 (line in Coconut source)
                    if not _coconut_match_kwargs:  #217 (line in Coconut source)
                        _coconut_match_check_5 = True  #217 (line in Coconut source)
            if _coconut_match_check_5:  #217 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #217 (line in Coconut source)

                return Failure(exc.location, _hunit_reason(exc.reason))  #217 (line in Coconut source)

        if not _coconut_match_check_5:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #218 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #218 (line in Coconut source)
                exc = _coconut_sentinel  #218 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #218 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_31, AssertionError):  #218 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_31  #218 (line in Coconut source)
                    if not _coconut_match_kwargs:  #218 (line in Coconut source)
                        _coconut_match_check_5 = True  #218 (line in Coconut source)
            if _coconut_match_check_5:  #218 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #218 (line in Coconut source)

                return Failure(_raised_at(exc), Reason(str(exc) or "assertion failed"))  #218 (line in Coconut source)

        if not _coconut_match_check_5:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #219 (line in Coconut source)
            if TYPE_CHECKING:  #219 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #219 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #219 (line in Coconut source)
                exc = _coconut_sentinel  #219 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #219 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_32  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_5 = True  #219 (line in Coconut source)
            if _coconut_match_check_5:  #219 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #219 (line in Coconut source)

                return Failure(nothing, Error(nothing, exc))  #219 (line in Coconut source)



        if _coconut_match_check_5 is False:  #213 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exception_status:', _coconut_match_args)  #213 (line in Coconut source)




if TYPE_CHECKING:  #222 (line in Coconut source)
    def _hunit_reason(reason: _HUnit.FailureReason) -> FailureReason:  #222 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #222 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(reason: _HUnit.FailureReason) -> None:  #222 (line in Coconut source)
        if _coconut.isinstance(reason, _HUnit.Reason) or _coconut.isinstance(reason, _HUnit.ExpectedButGot):  #222 (line in Coconut source)
            pass  #222 (line in Coconut source)
        else:  #222 (line in Coconut source)
            _coconut.match_must_be_total(reason)  #222 (line in Coconut source)

else:  #222 (line in Coconut source)
    @_coconut_match_params('1 reason', {"reason": '_HUnit.FailureReason', "return": 'FailureReason'})  #222 (line in Coconut source)
    def _hunit_reason(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

        if TYPE_CHECKING:  #222 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #222 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
        if not _coconut_match_check_6:  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #224 (line in Coconut source)
                msg = _coconut_sentinel  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, _HUnit.Reason):  #224 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, _HUnit.Reason, '_HUnit.Reason', 1)  #224 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_34[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_6 = True  #224 (line in Coconut source)
            if _coconut_match_check_6:  #224 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #224 (line in Coconut source)

                return Reason(msg)  #224 (line in Coconut source)

        if not _coconut_match_check_6:  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #225 (line in Coconut source)
                _coconut_match_set_name_preface = _coconut_sentinel  #225 (line in Coconut source)
                _coconut_match_set_name_expected = _coconut_sentinel  #225 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_sentinel  #225 (line in Coconut source)
                preface = _coconut_sentinel  #225 (line in Coconut source)
                expected = _coconut_sentinel  #225 (line in Coconut source)
                actual = _coconut_sentinel  #225 (line in Coconut source)
            if _coconut_match_args_len == 1:  #225 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, _HUnit.ExpectedButGot):  #225 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, _HUnit.ExpectedButGot, '_HUnit.ExpectedButGot', 3)  #225 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #225 (line in Coconut source)
                        _coconut_match_set_name_preface = _coconut_match_temp_36[0]  #225 (line in Coconut source)
                        _coconut_match_set_name_expected = _coconut_match_temp_36[1]  #225 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_36[2]  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_6 = True  #225 (line in Coconut source)
            if _coconut_match_check_6:  #225 (line in Coconut source)
                preface = _coconut_match_set_name_preface  #225 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #225 (line in Coconut source)
                actual = _coconut_match_set_name_actual  #225 (line in Coconut source)

                return ExpectedButGot(preface, expected, actual)  #225 (line in Coconut source)



        if _coconut_match_check_6 is False:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hunit_reason:', _coconut_match_args)  #222 (line in Coconut source)




@_coconut_tco  #228 (line in Coconut source)
def _raised_at(exc: BaseException) -> Maybe[SrcLoc]:  #228 (line in Coconut source)
    """Where exc was raised."""  #229 (line in Coconut source)
    tracebacks = unfold(lambda tb: (tb, tb.tb_next) if tb is not None else None, exc.__traceback__)  #230 (line in Coconut source)
    frames = [(tb.tb_frame, tb.tb_lineno) for tb in tracebacks if not _is_runtime(tb.tb_frame)]  #231 (line in Coconut source)
    if frames:  #232 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_location(*frames[-1]))  #232 (line in Coconut source)
    return nothing  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raised_at)  #228 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def safeEvaluate(action: IO[Result]) -> IO[Result]:  #235 (line in Coconut source)
    """
    safeEvaluate :: IO Result -> IO Result
    -- turns exceptions into failures, or into pending examples
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda result: (  #240 (line in Coconut source)
        Result("", _exception_status(result.x)) if (isinstance)(result, Left) else result.x),  #241 (line in Coconut source)
        try_(action, Exception))  #240 (line in Coconut source)


# Trees of items:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeEvaluate)  #235 (line in Coconut source)


class Item(_coconut.typing.NamedTuple("Item", [("itemRequirement", 'str'), ("itemLocation", 'Maybe[SrcLoc]'), ("itemIsParallelizable", 'Maybe[bool]'), ("itemIsFocused", 'bool'), ("itemExample", '_coconut.typing.Callable[[Params, Hook], IO[Result]]')])):  #248 (line in Coconut source)
    """
    data Item a = Item {itemRequirement :: String, itemLocation :: Maybe Location, itemIsParallelizable :: Maybe Bool, itemIsFocused :: Bool, itemExample :: ...}
    """  #257 (line in Coconut source)


    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('itemRequirement', 'itemLocation', 'itemIsParallelizable', 'itemIsFocused', 'itemExample')  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        itemRequirement: str  #248 (line in Coconut source)
        itemLocation: Maybe[SrcLoc]  #248 (line in Coconut source)
        itemIsParallelizable: Maybe[bool]  #248 (line in Coconut source)
        itemIsFocused: bool  #248 (line in Coconut source)
        itemExample: _coconut.typing.Callable[[Params, Hook], IO[Result]]  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (itemRequirement, itemLocation, itemIsParallelizable, itemIsFocused, itemExample,) = _coconut.data_field_getters(5)  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('itemRequirement', 'itemLocation', 'itemIsParallelizable', 'itemIsFocused', 'itemExample'))  #248 (line in Coconut source)

class _coconut_union_Tree(_coconut.union_base):  #260 (line in Coconut source)
    """
    data Tree c a = Node String [Tree c a] | NodeWithCleanup (Maybe (String, Location)) c [Tree c a] | Leaf a
    """  #263 (line in Coconut source)
    __slots__ = ()  #260 (line in Coconut source)
    if TYPE_CHECKING:  #260 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Node], _coconut.typing.Type[NodeWithCleanup], _coconut.typing.Type[Leaf]], ...]]'  #260 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tree]]'  #260 (line in Coconut source)
    else:  #260 (line in Coconut source)
        _coconut_union_variants = ('Node', 'NodeWithCleanup', 'Leaf')  #260 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Tree'))(_coconut_union_Tree)  #260 (line in Coconut source)
class Node(_coconut_union_Tree, _coconut.typing.NamedTuple("Node", [("label", 'str'), ("children", 'T.Tuple[Tree, ...]')]), _coconut.union_variant):  #264 (line in Coconut source)
    __slots__ = ()  #264 (line in Coconut source)
    _coconut_is_data = True  #264 (line in Coconut source)
    __match_args__ = ('label', 'children')  #264 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #264 (line in Coconut source)
    def __eq__(self, other):  #264 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #264 (line in Coconut source)
    def __hash__(self):  #264 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        label: str  #264 (line in Coconut source)
        children: T.Tuple[Tree, ...]  #264 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #264 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #264 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #264 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #264 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #264 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, children,) = _coconut.data_field_getters(2)  #264 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #264 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'children'))  #264 (line in Coconut source)
class NodeWithCleanup(_coconut_union_Tree, _coconut.typing.NamedTuple("NodeWithCleanup", [("cleanup", 'IO[T.Any]'), ("children", 'T.Tuple[Tree, ...]')]), _coconut.union_variant):  #265 (line in Coconut source)
    __slots__ = ()  #265 (line in Coconut source)
    _coconut_is_data = True  #265 (line in Coconut source)
    __match_args__ = ('cleanup', 'children')  #265 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #265 (line in Coconut source)
    def __eq__(self, other):  #265 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #265 (line in Coconut source)
    def __hash__(self):  #265 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #265 (line in Coconut source)
    if not TYPE_CHECKING:  #265 (line in Coconut source)
        cleanup: IO[T.Any]  #265 (line in Coconut source)
        children: T.Tuple[Tree, ...]  #265 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #265 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #265 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #265 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #265 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #265 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cleanup, children,) = _coconut.data_field_getters(2)  #265 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #265 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cleanup', 'children'))  #265 (line in Coconut source)
class Leaf(_coconut_union_Tree, _coconut.typing.NamedTuple("Leaf", [("item", 'Item')]), _coconut.union_variant):  #266 (line in Coconut source)
    __slots__ = ()  #266 (line in Coconut source)
    _coconut_is_data = True  #266 (line in Coconut source)
    __match_args__ = ('item',)  #266 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #266 (line in Coconut source)
    def __eq__(self, other):  #266 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #266 (line in Coconut source)
    def __hash__(self):  #266 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #266 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        item: Item  #266 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #266 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #266 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #266 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #266 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #266 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (item,) = _coconut.data_field_getters(1)  #266 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #266 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('item',))  #266 (line in Coconut source)


if TYPE_CHECKING:  #260 (line in Coconut source)
    Tree = Node | NodeWithCleanup | Leaf  #260 (line in Coconut source)
else:  #260 (line in Coconut source)
    _coconut_union_Tree.__union_variants__ = (Node, NodeWithCleanup, Leaf)  #260 (line in Coconut source)
    _coconut_union_Tree.__union__ = _coconut_union_Tree  #260 (line in Coconut source)
    Tree = _coconut_union_Tree  #260 (line in Coconut source)

if TYPE_CHECKING:  #269 (line in Coconut source)
    SpecTree: _coconut.typing.TypeAlias = 'Tree'  #269 (line in Coconut source)
else:  #269 (line in Coconut source)
    SpecTree = _coconut_type_alias('SpecTree', 'Tree', _coconut.globals())  #269 (line in Coconut source)

if TYPE_CHECKING:  #270 (line in Coconut source)
    Forest: _coconut.typing.TypeAlias = 'T.Tuple[Tree, ...]'  #270 (line in Coconut source)
else:  #270 (line in Coconut source)
    Forest = _coconut_type_alias('Forest', 'T.Tuple[Tree, ...]', _coconut.globals())  #270 (line in Coconut source)



if TYPE_CHECKING:  #273 (line in Coconut source)
    def _map_items(func: _coconut.typing.Callable[[Item], Item], tree: Tree) -> Tree:  #273 (line in Coconut source)
        """Changes every item of a tree."""  #273 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #273 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(func: _coconut.typing.Callable[[Item], Item], tree: Tree) -> None:  #273 (line in Coconut source)
        if _coconut.isinstance(tree, Node) or _coconut.isinstance(tree, NodeWithCleanup) or _coconut.isinstance(tree, Leaf):  #273 (line in Coconut source)
            pass  #273 (line in Coconut source)
        else:  #273 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #273 (line in Coconut source)

else:  #273 (line in Coconut source)
    @_coconut_match_params('2 func, tree', {"func": '_coconut.typing.Callable[[Item], Item]', "tree": 'Tree', "return": 'Tree'})  #273 (line in Coconut source)
    def _map_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)
        """Changes every item of a tree."""  #273 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

        if TYPE_CHECKING:  #273 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #273 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
        if not _coconut_match_check_7:  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #276 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #276 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #276 (line in Coconut source)
                func = _coconut_sentinel  #276 (line in Coconut source)
                name = _coconut_sentinel  #276 (line in Coconut source)
                children = _coconut_sentinel  #276 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #276 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #276 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Node):  #276 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Node and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, Node, 'Node', 2)  #276 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #276 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_38[0]  #276 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_38[1]  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_7 = True  #276 (line in Coconut source)
            if _coconut_match_check_7:  #276 (line in Coconut source)
                func = _coconut_match_set_name_func  #276 (line in Coconut source)
                name = _coconut_match_set_name_name  #276 (line in Coconut source)
                children = _coconut_match_set_name_children  #276 (line in Coconut source)

                return Node(name, tuple(map(_coconut_partial(_map_items, func), children)))  #276 (line in Coconut source)

        if not _coconut_match_check_7:  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #277 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #277 (line in Coconut source)
                _coconut_match_set_name_cleanup = _coconut_sentinel  #277 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #277 (line in Coconut source)
                func = _coconut_sentinel  #277 (line in Coconut source)
                cleanup = _coconut_sentinel  #277 (line in Coconut source)
                children = _coconut_sentinel  #277 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #277 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #277 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #277 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, NodeWithCleanup):  #277 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is NodeWithCleanup and _coconut.len(_coconut_match_temp_39) == 2 else _coconut_match_data_fields(_coconut_match_temp_39, NodeWithCleanup, 'NodeWithCleanup', 2)  #277 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #277 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_40[0]  #277 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_40[1]  #277 (line in Coconut source)
                        if not _coconut_match_kwargs:  #277 (line in Coconut source)
                            _coconut_match_check_7 = True  #277 (line in Coconut source)
            if _coconut_match_check_7:  #277 (line in Coconut source)
                func = _coconut_match_set_name_func  #277 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #277 (line in Coconut source)
                children = _coconut_match_set_name_children  #277 (line in Coconut source)

                return NodeWithCleanup(cleanup, tuple(map(_coconut_partial(_map_items, func), children)))  #277 (line in Coconut source)

        if not _coconut_match_check_7:  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #278 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #278 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_sentinel  #278 (line in Coconut source)
                func = _coconut_sentinel  #278 (line in Coconut source)
                item = _coconut_sentinel  #278 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #278 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #278 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Leaf):  #278 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Leaf and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, Leaf, 'Leaf', 1)  #278 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #278 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_42[0]  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_7 = True  #278 (line in Coconut source)
            if _coconut_match_check_7:  #278 (line in Coconut source)
                func = _coconut_match_set_name_func  #278 (line in Coconut source)
                item = _coconut_match_set_name_item  #278 (line in Coconut source)

                return Leaf(func(item))  #278 (line in Coconut source)



        if _coconut_match_check_7 is False:  #273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_items:', _coconut_match_args)  #273 (line in Coconut source)




if TYPE_CHECKING:  #281 (line in Coconut source)
    def _filter_tree(pred: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Tuple[str, ...], str]), Item], bool], groups: T.Tuple[str, ...], tree: Tree) -> Forest:  #281 (line in Coconut source)
        """
    The items that pred holds for (given their path), without the groups that
    are left empty.
    """  #281 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #281 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(pred: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Tuple[str, ...], str]), Item], bool], groups: T.Tuple[str, ...], tree: Tree) -> None:  #281 (line in Coconut source)
        if _coconut.isinstance(tree, Node) or _coconut.isinstance(tree, NodeWithCleanup) or _coconut.isinstance(tree, Leaf):  #281 (line in Coconut source)
            pass  #281 (line in Coconut source)
        else:  #281 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #281 (line in Coconut source)

else:  #281 (line in Coconut source)
    @_coconut_match_params('0 pred, groups, tree', {"pred": '_coconut.typing.Callable[[(_coconut.typing.Tuple[T.Tuple[str, ...], str]), Item], bool]', "groups": 'T.Tuple[str, ...]', "tree": 'Tree', "return": 'Forest'})  #281 (line in Coconut source)
    def _filter_tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        """
    The items that pred holds for (given their path), without the groups that
    are left empty.
    """  #281 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

        if TYPE_CHECKING:  #281 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #281 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        if not _coconut_match_check_8:  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_sentinel  #287 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_sentinel  #287 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #287 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #287 (line in Coconut source)
                pred = _coconut_sentinel  #287 (line in Coconut source)
                groups = _coconut_sentinel  #287 (line in Coconut source)
                name = _coconut_sentinel  #287 (line in Coconut source)
                children = _coconut_sentinel  #287 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pred" not in _coconut_match_kwargs) and ("groups" not in _coconut_match_kwargs):  #287 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #287 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[1]  #287 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2]  #287 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Node):  #287 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Node and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, Node, 'Node', 2)  #287 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #287 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_44[0]  #287 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_44[1]  #287 (line in Coconut source)
                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                            _coconut_match_check_8 = True  #287 (line in Coconut source)
            if _coconut_match_check_8:  #287 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #287 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #287 (line in Coconut source)
                name = _coconut_match_set_name_name  #287 (line in Coconut source)
                children = _coconut_match_set_name_children  #287 (line in Coconut source)

                _coconut_where_kept_0 = _filter_forest(pred, groups + (name,), children)  #288 (line in Coconut source)
                return (Node(name, _coconut_where_kept_0),) if _coconut_where_kept_0 else ()  #287 (line in Coconut source)


        if not _coconut_match_check_8:  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #289 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_sentinel  #289 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_sentinel  #289 (line in Coconut source)
                _coconut_match_set_name_cleanup = _coconut_sentinel  #289 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #289 (line in Coconut source)
                pred = _coconut_sentinel  #289 (line in Coconut source)
                groups = _coconut_sentinel  #289 (line in Coconut source)
                cleanup = _coconut_sentinel  #289 (line in Coconut source)
                children = _coconut_sentinel  #289 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pred" not in _coconut_match_kwargs) and ("groups" not in _coconut_match_kwargs):  #289 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #289 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[1]  #289 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2]  #289 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, NodeWithCleanup):  #289 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is NodeWithCleanup and _coconut.len(_coconut_match_temp_45) == 2 else _coconut_match_data_fields(_coconut_match_temp_45, NodeWithCleanup, 'NodeWithCleanup', 2)  #289 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #289 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_46[0]  #289 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_46[1]  #289 (line in Coconut source)
                        if not _coconut_match_kwargs:  #289 (line in Coconut source)
                            _coconut_match_check_8 = True  #289 (line in Coconut source)
            if _coconut_match_check_8:  #289 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #289 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #289 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #289 (line in Coconut source)
                children = _coconut_match_set_name_children  #289 (line in Coconut source)

                _coconut_where_kept_1 = _filter_forest(pred, groups, children)  #290 (line in Coconut source)
                return (NodeWithCleanup(cleanup, _coconut_where_kept_1),) if _coconut_where_kept_1 else ()  #289 (line in Coconut source)


        if not _coconut_match_check_8:  #291 (line in Coconut source)
            if TYPE_CHECKING:  #291 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #291 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_sentinel  #291 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_sentinel  #291 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #291 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_sentinel  #291 (line in Coconut source)
                pred = _coconut_sentinel  #291 (line in Coconut source)
                groups = _coconut_sentinel  #291 (line in Coconut source)
                tree = _coconut_sentinel  #291 (line in Coconut source)
                item = _coconut_sentinel  #291 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("groups" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tree" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #291 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("groups")  #291 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tree")  #291 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Leaf):  #291 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_47  #291 (line in Coconut source)
                    _coconut_match_set_name_groups = _coconut_match_temp_48  #291 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_temp_49  #291 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Leaf and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, Leaf, 'Leaf', 1)  #291 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #291 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_50[0]  #291 (line in Coconut source)
                        if not _coconut_match_kwargs:  #291 (line in Coconut source)
                            _coconut_match_check_8 = True  #291 (line in Coconut source)
            if _coconut_match_check_8:  #291 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #291 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #291 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #291 (line in Coconut source)
                item = _coconut_match_set_name_item  #291 (line in Coconut source)

                return (tree,) if pred((groups, item.itemRequirement), item) else ()  #291 (line in Coconut source)



        if _coconut_match_check_8 is False:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _filter_tree:', _coconut_match_args)  #281 (line in Coconut source)




def _filter_forest(  #294 (line in Coconut source)
    pred: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Tuple[str, ...], str]), Item], bool], groups: T.Tuple[str, ...], forest: Forest  #295 (line in Coconut source)
    ) -> Forest:  #296 (line in Coconut source)
    return tuple((kept for tree in forest for kept in _filter_tree(pred, groups, tree)))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filter_forest)  #294 (line in Coconut source)


def _items(forest: Forest) -> T.List[Item]:  #300 (line in Coconut source)
    return [item for tree in forest for item in _tree_items(tree)]  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #300 (line in Coconut source)


if TYPE_CHECKING:  #303 (line in Coconut source)
    @_coconut_tco  #303 (line in Coconut source)
    def _tree_items(tree: Tree) -> T.List[Item]:  #303 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #303 (line in Coconut source)
else:  #303 (line in Coconut source)
    @_coconut_tco  #303 (line in Coconut source)
    @_coconut_match_params('0 tree', {"tree": 'Tree', "return": 'T.List[Item]'})  #304 (line in Coconut source)
    def _tree_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #303 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #303 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #303 (line in Coconut source)

        if TYPE_CHECKING:  #303 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #303 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #303 (line in Coconut source)
        if not _coconut_match_check_9:  #305 (line in Coconut source)
            if TYPE_CHECKING:  #305 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_sentinel  #305 (line in Coconut source)
                item = _coconut_sentinel  #305 (line in Coconut source)
            if _coconut_match_args_len == 1:  #305 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #305 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Leaf):  #305 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is Leaf and _coconut.len(_coconut_match_temp_51) == 1 else _coconut_match_data_fields(_coconut_match_temp_51, Leaf, 'Leaf', 1)  #305 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #305 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_52[0]  #305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #305 (line in Coconut source)
                            _coconut_match_check_9 = True  #305 (line in Coconut source)
            if _coconut_match_check_9:  #305 (line in Coconut source)
                item = _coconut_match_set_name_item  #305 (line in Coconut source)

                return [item,]  #305 (line in Coconut source)

        if not _coconut_match_check_9:  # type: ignore  #306 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #306 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #306 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  # type: ignore  #306 (line in Coconut source)
                tree = _coconut_sentinel  # type: ignore  #306 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tree" in _coconut_match_kwargs)):  # type: ignore  #306 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tree")  # type: ignore  #306 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_53  # type: ignore  #306 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #306 (line in Coconut source)
                    _coconut_match_check_9 = True  # type: ignore  #306 (line in Coconut source)
            if _coconut_match_check_9:  # type: ignore  #306 (line in Coconut source)
                tree = _coconut_match_set_name_tree  # type: ignore  #306 (line in Coconut source)

                return _coconut_tail_call_of(_items)(tree.children)  # type: ignore  #306 (line in Coconut source)


# Specs:



        if _coconut_match_check_9 is False:  #303 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tree_items:', _coconut_match_args)  #303 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #312 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #324 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #326 (line in Coconut source)
if TYPE_CHECKING:  #312 (line in Coconut source)
    class _coconut_data_fields_SpecM(_coconut.typing.Tuple['IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #312 (line in Coconut source)
        __match_args__ = ('runSpecM',)  #312 (line in Coconut source)
        def __new__(cls, runSpecM: 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]'):  #312 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #312 (line in Coconut source)
        @_coconut.property  #312 (line in Coconut source)
        def runSpecM(self) -> 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]':  #312 (line in Coconut source)
            raise _coconut.NotImplementedError()  #312 (line in Coconut source)
else:  #312 (line in Coconut source)
    class _coconut_data_fields_SpecM(_coconut.typing.NamedTuple("SpecM", [("runSpecM", 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #312 (line in Coconut source)
        __slots__ = ()  #312 (line in Coconut source)
class SpecM(_coconut_data_fields_SpecM[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #312 (line in Coconut source)
    """
    newtype SpecM b a
    -- a monad that collects spec items, over IO (see runIO); a Spec is a
    --  SpecM () (). It's also a Monoid
    """  #317 (line in Coconut source)
# (so that pytest doesn't try to collect it)
    __slots__ = ()  #312 (line in Coconut source)
    _coconut_is_data = True  #312 (line in Coconut source)
    __match_args__ = ('runSpecM',)  #312 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #312 (line in Coconut source)
    def __eq__(self, other):  #312 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #312 (line in Coconut source)
    def __hash__(self):  #312 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #312 (line in Coconut source)
    if not TYPE_CHECKING:  #312 (line in Coconut source)
        runSpecM: IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]  #312 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #312 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #312 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #312 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #312 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runSpecM,) = _coconut.data_field_getters(1)  #312 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #312 (line in Coconut source)
    __test__ = False  #319 (line in Coconut source)

    @staticmethod  #321 (line in Coconut source)
    def __pure__(x: T.Any) -> SpecM[T.Any]:  #322 (line in Coconut source)
        return SpecM(IO.__pure__((x, ())))  #322 (line in Coconut source)


    @_coconut_tco  #324 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> SpecM[_coconut_typevar_B_0]:  #324 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda x: SpecM.__pure__(func(x)))  #324 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], SpecM[_coconut_typevar_B_1]]) -> SpecM[_coconut_typevar_B_1]:  #326 (line in Coconut source)
        @_coconut_tco  #327 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #327 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)
            _coconut_match_check_10 = False  #327 (line in Coconut source)
            if TYPE_CHECKING:  #327 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #327 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #327 (line in Coconut source)
                x = _coconut_sentinel  #327 (line in Coconut source)
                before = _coconut_sentinel  #327 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #327 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #327 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
            if _coconut_match_args_len == 1:  #327 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #327 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list) or _coconut.isinstance(_coconut_match_temp_54, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_54) == 2):  #327 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_54[0]  #327 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_54[1]  #327 (line in Coconut source)
                    if not _coconut_match_kwargs:  #327 (line in Coconut source)
                        _coconut_match_check_10 = True  #327 (line in Coconut source)
            if _coconut_match_check_10:  #327 (line in Coconut source)
                x = _coconut_match_set_name_x  #327 (line in Coconut source)
                before = _coconut_match_set_name_before  #327 (line in Coconut source)
            if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_54, _coconut.str_like_types)):  #327 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, before)) => (func(x) `asTypeOf` _none).runSpecM |> fmap$(def ((y, after)) => (y, before + after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #327 (line in Coconut source)
            if _coconut_match_check_10 is False:  #327 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, before)) => (func(x) `asTypeOf` _none).runSpecM |> fmap$(def ((y, after)) => (y, before + after))', _coconut_match_args)  #327 (line in Coconut source)
            if TYPE_CHECKING:  #327 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((y, before + after)) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #328 (line in Coconut source)
            else:  #327 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #327 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)
                    _coconut_match_check_11 = False  #327 (line in Coconut source)
                    if TYPE_CHECKING:  #327 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #327 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_sentinel  #327 (line in Coconut source)
                        y = _coconut_sentinel  #327 (line in Coconut source)
                        after = _coconut_sentinel  #327 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #327 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #327 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #327 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_args[0]  #327 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_55) == 2):  #327 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_55[0]  #327 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut_match_temp_55[1]  #327 (line in Coconut source)
                            if not _coconut_match_kwargs:  #327 (line in Coconut source)
                                _coconut_match_check_11 = True  #327 (line in Coconut source)
                    if _coconut_match_check_11:  #327 (line in Coconut source)
                        y = _coconut_match_set_name_y  #327 (line in Coconut source)
                        after = _coconut_match_set_name_after  #327 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #327 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, before)) => (func(x) `asTypeOf` _none).runSpecM |> fmap$(def ((y, after)) => (y, before + after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #327 (line in Coconut source)
                    if _coconut_match_check_11 is False:  #327 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, before)) => (func(x) `asTypeOf` _none).runSpecM |> fmap$(def ((y, after)) => (y, before + after))', _coconut_match_args)  #327 (line in Coconut source)
                    return (y, before + after)  #328 (line in Coconut source)

            return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((y, before + after)) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), ((asTypeOf)(func(x), _none)).runSpecM)  #328 (line in Coconut source)

        return SpecM((bind)(self.runSpecM, (_coconut_lambda_0)))  #327 (line in Coconut source)


    @staticmethod  #331 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    def __liftIO__(io: IO[T.Any]) -> SpecM[T.Any]:  #332 (line in Coconut source)
        return _coconut_tail_call_of(runIO)(io)  #332 (line in Coconut source)


    @_coconut_tco  #334 (line in Coconut source)
    def __mappend__(self, other: SpecM[_coconut_typevar_A_0]) -> SpecM[_coconut_typevar_A_0]:  #334 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda _: other)  #334 (line in Coconut source)


    @staticmethod  #336 (line in Coconut source)
    def __mempty__() -> SpecM[T.Any]:  #337 (line in Coconut source)
        return _none  #337 (line in Coconut source)


    def __repr__(self) -> str:  #339 (line in Coconut source)
        return "<Spec>"  #339 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runSpecM',))  #339 (line in Coconut source)

if TYPE_CHECKING:  #342 (line in Coconut source)
    Spec: _coconut.typing.TypeAlias = 'SpecM[T.Any]'  #342 (line in Coconut source)
else:  #342 (line in Coconut source)
    Spec = _coconut_type_alias('Spec', 'SpecM[T.Any]', _coconut.globals())  #342 (line in Coconut source)



_none: Spec = SpecM.__pure__(())  #345 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #345 (line in Coconut source)


def fromSpecList(forest: _coconut.typing.Iterable[Tree]) -> Spec:  #348 (line in Coconut source)
    """
    fromSpecList :: [SpecTree a] -> SpecWith a
    """  #351 (line in Coconut source)
    return SpecM(IO.__pure__(((), tuple(forest))))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSpecList)  #348 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #355 (line in Coconut source)

def runIO(action: IO[_coconut_typevar_A_1]) -> SpecM[_coconut_typevar_A_1]:  #355 (line in Coconut source)
    """
    runIO :: IO r -> SpecM a r
    -- runs an action while the spec is being built, before any of it runs
    """  #359 (line in Coconut source)
    return SpecM((fmap)(lambda x: (x, ()), action))  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIO)  #355 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def _joined(specs: _coconut.typing.Iterable[Spec]) -> Spec:  #363 (line in Coconut source)
    """Several specs, one after another."""  #364 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(mapM_(ident, specs), _none)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #363 (line in Coconut source)


def mapSpecForest(func: _coconut.typing.Callable[[Forest], Forest], *specs: Spec) -> Spec:  #368 (line in Coconut source)
    """
    mapSpecForest :: ([SpecTree a] -> [SpecTree b]) -> SpecM a r -> SpecM b r
    """  #371 (line in Coconut source)
    if TYPE_CHECKING:  #372 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((x, func(forest))) for [x, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #372 (line in Coconut source)
    else:  #372 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #372 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #372 (line in Coconut source)
            _coconut_match_check_12 = False  #372 (line in Coconut source)
            if TYPE_CHECKING:  #372 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #372 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #372 (line in Coconut source)
                x = _coconut_sentinel  #372 (line in Coconut source)
                forest = _coconut_sentinel  #372 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #372 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #372 (line in Coconut source)
            if _coconut_match_args_len == 1:  #372 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #372 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list) or _coconut.isinstance(_coconut_match_temp_56, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_56) == 2):  #372 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_56[0]  #372 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_match_temp_56[1]  #372 (line in Coconut source)
                    if not _coconut_match_kwargs:  #372 (line in Coconut source)
                        _coconut_match_check_12 = True  #372 (line in Coconut source)
            if _coconut_match_check_12:  #372 (line in Coconut source)
                x = _coconut_match_set_name_x  #372 (line in Coconut source)
                forest = _coconut_match_set_name_forest  #372 (line in Coconut source)
            if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_56, _coconut.str_like_types)):  #372 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'SpecM(_joined(specs).runSpecM |> fmap$(def ((x, forest)) => (x, func(forest))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #372 (line in Coconut source)
            if _coconut_match_check_12 is False:  #372 (line in Coconut source)
                raise _coconut_FunctionMatchError('SpecM(_joined(specs).runSpecM |> fmap$(def ((x, forest)) => (x, func(forest))))', _coconut_match_args)  #372 (line in Coconut source)
            return (x, func(forest))  #372 (line in Coconut source)

    return SpecM((fmap)(((lambda _coconut_lambda_arg_0: ([((x, func(forest))) for [x, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2), _joined(specs).runSpecM))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSpecForest)  #368 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def mapSpecItem_(func: _coconut.typing.Callable[[Item], Item], *specs: Spec) -> Spec:  #375 (line in Coconut source)
    """
    mapSpecItem_ :: (Item a -> Item b) -> SpecWith a -> SpecWith b
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecForest)(lambda forest: tuple(map(_coconut_partial(_map_items, func), forest)), *specs)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSpecItem_)  #375 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def modifyParams(func: _coconut.typing.Callable[[Params], Params], *specs: Spec) -> Spec:  #382 (line in Coconut source)
    """
    modifyParams :: (Params -> Params) -> SpecWith a -> SpecWith a
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecItem_)(lambda item: item._replace(itemExample=lambda ps, hook: item.itemExample(func(ps), hook)), *specs)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyParams)  #382 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def describe(name: str, *specs: Spec) -> Spec:  #389 (line in Coconut source)
    """
    describe :: HasCallStack => String -> SpecWith a -> SpecWith a
    -- a group of examples: describe("reverse", it(...), it(...))
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecForest)(lambda forest: (Node(name or "(no description given)", forest),), *specs)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(describe)  #389 (line in Coconut source)


context = describe  #397 (line in Coconut source)


@_coconut_tco  #400 (line in Coconut source)
def it(name: str, example: T.Any) -> Spec:  #400 (line in Coconut source)
    """
    it :: (HasCallStack, Example a) => String -> a -> SpecWith (Arg a)
    -- an example can be an expectation, a bool, a QuickCheck property, a
    --  list of examples, or a function that gives one of those (or just
    --  uses assert), whose argument (if it has one) comes from a hook, such
    --  as before
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(fromSpecList)([Leaf(Item(name, _call_site(), nothing, False, _coconut_base_compose(_coconut_partial(evaluateExample, example), (safeEvaluate, 0, False)))),])  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(it)  #400 (line in Coconut source)


specify = it  #411 (line in Coconut source)


def example(expectation: Expectation) -> Expectation:  #414 (line in Coconut source)
    """
    example :: Expectation -> Expectation
    -- does nothing (in Haskell, it settles the type of an example)
    """  #418 (line in Coconut source)
    return expectation  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(example)  #414 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def _pending_all(*specs: Spec) -> Spec:  #422 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecItem_)(lambda item: item._replace(itemExample=const(pending)), *specs)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pending_all)  #422 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def xit(name: str, example: T.Any) -> Spec:  #426 (line in Coconut source)
    """
    xit :: (HasCallStack, Example a) => String -> a -> SpecWith (Arg a)
    -- it, but pending
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(_pending_all)(it(name, example))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xit)  #426 (line in Coconut source)


xspecify = xit  #434 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def xdescribe(name: str, *specs: Spec) -> Spec:  #437 (line in Coconut source)
    """
    xdescribe :: HasCallStack => String -> SpecWith a -> SpecWith a
    -- describe, but with everything in it pending
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of(_pending_all)(describe(name, *specs))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xdescribe)  #437 (line in Coconut source)


xcontext = xdescribe  #445 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def focus(*specs: Spec) -> Spec:  #448 (line in Coconut source)
    """
    focus :: SpecWith a -> SpecWith a
    -- if anything is focused, then only what's focused runs
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecForest)(_focus_forest, *specs)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(focus)  #448 (line in Coconut source)


def _focus_forest(forest: Forest) -> Forest:  #456 (line in Coconut source)
    return forest if any((item.itemIsFocused for item in _items(forest))) else tuple(  #457 (line in Coconut source)
        (_map_items(lambda item: item._replace(itemIsFocused=True), tree) for tree in forest))  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_focus_forest)  #456 (line in Coconut source)


fit = _coconut_base_compose(it, (focus, 0, False))  #462 (line in Coconut source)
fspecify = fit  #463 (line in Coconut source)
fdescribe = _coconut_base_compose(describe, (focus, 0, False))  #464 (line in Coconut source)
fcontext = fdescribe  #465 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def _set_parallel(value: bool, *specs: Spec) -> Spec:  #468 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecItem_)(  #469 (line in Coconut source)
        lambda item: item._replace(itemIsParallelizable=(alt)(item.itemIsParallelizable, Just(value))), *specs)  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_parallel)  #468 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def parallel(*specs: Spec) -> Spec:  #474 (line in Coconut source)
    """
    parallel :: SpecWith a -> SpecWith a
    -- runs examples in threads (still showing them in order)
    """  #478 (line in Coconut source)
    return _coconut_tail_call_of(_set_parallel)(True, *specs)  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parallel)  #474 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def sequential(*specs: Spec) -> Spec:  #482 (line in Coconut source)
    """
    sequential :: SpecWith a -> SpecWith a
    -- undoes a parallel around it
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(_set_parallel)(False, *specs)  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequential)  #482 (line in Coconut source)


__all__ = [  #490 (line in Coconut source)
    "NoReason",  #491 (line in Coconut source)
    "Reason",  #492 (line in Coconut source)
    "ExpectedButGot",  #493 (line in Coconut source)
    "Error",  #494 (line in Coconut source)
    "Success",  #495 (line in Coconut source)
    "Pending",  #496 (line in Coconut source)
    "Failure",  #497 (line in Coconut source)
    "Hook",  #498 (line in Coconut source)
    "Node",  #499 (line in Coconut source)
    "NodeWithCleanup",  #500 (line in Coconut source)
    "Leaf",  #501 (line in Coconut source)
    "SpecTree",  #502 (line in Coconut source)
    "Forest",  #503 (line in Coconut source)
    "Spec",  #504 (line in Coconut source)
    "evaluateExample",  #505 (line in Coconut source)
    "FailureReason",  #506 (line in Coconut source)
    "ResultStatus",  #507 (line in Coconut source)
    "Result",  #508 (line in Coconut source)
    "PendingException",  #509 (line in Coconut source)
    "pending",  #510 (line in Coconut source)
    "pendingWith",  #511 (line in Coconut source)
    "Params",  #512 (line in Coconut source)
    "safeEvaluate",  #513 (line in Coconut source)
    "formatException",  #514 (line in Coconut source)
    "Item",  #515 (line in Coconut source)
    "Tree",  #516 (line in Coconut source)
    "SpecM",  #517 (line in Coconut source)
    "fromSpecList",  #518 (line in Coconut source)
    "runIO",  #519 (line in Coconut source)
    "mapSpecForest",  #520 (line in Coconut source)
    "mapSpecItem_",  #521 (line in Coconut source)
    "modifyParams",  #522 (line in Coconut source)
    "describe",  #523 (line in Coconut source)
    "context",  #524 (line in Coconut source)
    "it",  #525 (line in Coconut source)
    "specify",  #526 (line in Coconut source)
    "example",  #527 (line in Coconut source)
    "xit",  #528 (line in Coconut source)
    "xspecify",  #529 (line in Coconut source)
    "xdescribe",  #530 (line in Coconut source)
    "xcontext",  #531 (line in Coconut source)
    "focus",  #532 (line in Coconut source)
    "fit",  #533 (line in Coconut source)
    "fspecify",  #534 (line in Coconut source)
    "fdescribe",  #535 (line in Coconut source)
    "fcontext",  #536 (line in Coconut source)
    "parallel",  #537 (line in Coconut source)
    "sequential"]  #538 (line in Coconut source)
