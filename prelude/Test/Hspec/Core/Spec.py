#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x189b5f6b

# Compiled with Coconut version 3.4.0-post_dev38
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA  #64 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA  #64 (line in Coconut source)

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

        _coconut_case_item_0 = arg  #100 (line in Coconut source)
        if _coconut.bool():  #100 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #100 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 0  #100 (line in Coconut source)
            _coconut_case_func_0 = func  #100 (line in Coconut source)
            if _accepts(_coconut_case_func_0):  #100 (line in Coconut source)
                return _coconut_case_func_0()  #100 (line in Coconut source)
        _coconut_case_func_1 = _coconut_sentinel  #101 (line in Coconut source)
        _coconut_case_arg_0 = arg  #101 (line in Coconut source)
        if not _accepts(_coconut_case_func_1, _coconut_case_arg_0) and _accepts(_coconut_case_func_1):  #101 (line in Coconut source)
            return _coconut_case_func_1()  #101 (line in Coconut source)
        _coconut_case_func_2 = _coconut_sentinel  #102 (line in Coconut source)
        return _coconut_case_func_2(arg)  #102 (line in Coconut source)


else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('0 func, arg', {"func": 'T.Any', "arg": 'T.Any', "return": 'T.Any'})  #98 (line in Coconut source)
    def _apply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
        """Calls a function with an example's argument, unless it doesn't take one."""  #97 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #97 (line in Coconut source)
        if not _coconut_match_check_0:  #100 (line in Coconut source)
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

        _coconut_case_instance_0 = _coconut.instance_of(_QC.Success, _coconut.typing.cast(_QC.Success, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #108 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_0):  #108 (line in Coconut source)
            _coconut_case_result_0 = result  #108 (line in Coconut source)
            return Result(_coconut_case_result_0.output, Success())  #108 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_QC.Failure, _coconut.typing.cast(_QC.Failure, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #109 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_1):  #109 (line in Coconut source)
            _coconut_case_result_1 = result  #109 (line in Coconut source)
            return Result(  #109 (line in Coconut source)
                "", _property_failure(_coconut_case_result_1.theException, _coconut_case_result_1))  #110 (line in Coconut source)
        return Result(  #112 (line in Coconut source)
            "", Failure(nothing, Reason(result.output.removeprefix("*** ").strip())))  #113 (line in Coconut source)


else:  #105 (line in Coconut source)
    @_coconut_match_params('0 result', {"result": '_QC.Result', "return": 'Result'})  #105 (line in Coconut source)
    def _quickcheck_status(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """The Result of a property."""  #105 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #105 (line in Coconut source)
        if not _coconut_match_check_1:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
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
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #109 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, _QC.Failure):  #109 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_6  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                result = _coconut_match_set_name_result  #109 (line in Coconut source)

                return Result(  #109 (line in Coconut source)
                    "", _property_failure(result.theException, result))  #110 (line in Coconut source)

        if not _coconut_match_check_1:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #112 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_7  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)
                result = _coconut_match_set_name_result  #112 (line in Coconut source)

                return Result(  #112 (line in Coconut source)
                    "", Failure(nothing, Reason(result.output.removeprefix("*** ").strip())))  #113 (line in Coconut source)



        if _coconut_match_check_1 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _quickcheck_status:', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




if TYPE_CHECKING:  #117 (line in Coconut source)
    def _property_failure(exc: _coconut.typing.Optional[BaseException], result: T.Any) -> ResultStatus:  #117 (line in Coconut source)
        """Why a property failed, given what it raised."""  #117 (line in Coconut source)

        if exc is None:  #120 (line in Coconut source)
            return Failure(  #120 (line in Coconut source)
                nothing,  #121 (line in Coconut source)
                Reason("\n".join([f"{result.reason} {_numbers(result)}:",] + _arguments(result))))  #122 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(HUnitFailure, _coconut.typing.cast(HUnitFailure, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #124 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_2):  #124 (line in Coconut source)
            _coconut_case_exc_0 = exc  #124 (line in Coconut source)
            return Failure(_coconut_case_exc_0.location, _with_preface(  #124 (line in Coconut source)
                "\n".join([f"Falsifiable {_numbers(result)}:",] + _arguments(result)), _coconut_case_exc_0.reason))  #125 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(PendingException, _coconut.typing.cast(PendingException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #127 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_3):  #127 (line in Coconut source)
            _coconut_case_exc_1 = exc  #127 (line in Coconut source)
            return Pending(_coconut_case_exc_1.location, _coconut_case_exc_1.reason)  #127 (line in Coconut source)
        return Failure(nothing, Reason(  #128 (line in Coconut source)
            "\n".join(  #129 (line in Coconut source)
                ["uncaught exception: " + formatException(exc), _numbers(result)]  #130 (line in Coconut source)
                + _arguments(result))))  #131 (line in Coconut source)


else:  #117 (line in Coconut source)
    @_coconut_match_params('0 exc, result', {"exc": '_coconut.typing.Optional[BaseException]', "result": 'T.Any', "return": 'ResultStatus'})  #117 (line in Coconut source)
    def _property_failure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """Why a property failed, given what it raised."""  #117 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #117 (line in Coconut source)
        if not _coconut_match_check_2:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                if _coconut_match_args[0] is None:  #120 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #120 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_8  #120 (line in Coconut source)
                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                        _coconut_match_check_2 = True  #120 (line in Coconut source)
            if _coconut_match_check_2:  #120 (line in Coconut source)
                result = _coconut_match_set_name_result  #120 (line in Coconut source)

                return Failure(  #120 (line in Coconut source)
                    nothing,  #121 (line in Coconut source)
                    Reason("\n".join([f"{result.reason} {_numbers(result)}:",] + _arguments(result))))  #122 (line in Coconut source)

        if not _coconut_match_check_2:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #124 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #124 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, HUnitFailure):  #124 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_9  #124 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_10  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_2 = True  #124 (line in Coconut source)
            if _coconut_match_check_2:  #124 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #124 (line in Coconut source)
                result = _coconut_match_set_name_result  #124 (line in Coconut source)

                return Failure(exc.location, _with_preface(  #124 (line in Coconut source)
                    "\n".join([f"Falsifiable {_numbers(result)}:",] + _arguments(result)), exc.reason))  #125 (line in Coconut source)

        if not _coconut_match_check_2:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("exc" not in _coconut_match_kwargs):  #127 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], PendingException):  #127 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_args[0]  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  #127 (line in Coconut source)
                        _coconut_match_check_2 = True  #127 (line in Coconut source)
            if _coconut_match_check_2:  #127 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #127 (line in Coconut source)

                return Pending(exc.location, exc.reason)  #127 (line in Coconut source)

        if not _coconut_match_check_2:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #128 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #128 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_11  #128 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_12  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_2 = True  #128 (line in Coconut source)
            if _coconut_match_check_2:  #128 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #128 (line in Coconut source)
                result = _coconut_match_set_name_result  #128 (line in Coconut source)

                return Failure(nothing, Reason(  #128 (line in Coconut source)
                    "\n".join(  #129 (line in Coconut source)
                        ["uncaught exception: " + formatException(exc), _numbers(result)]  #130 (line in Coconut source)
                        + _arguments(result))))  #131 (line in Coconut source)



        if _coconut_match_check_2 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _property_failure:', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)




if TYPE_CHECKING:  #136 (line in Coconut source)
    def _with_preface(preface: str, reason: _HUnit.FailureReason) -> FailureReason:  #136 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #136 (line in Coconut source)
            if _coconut.isinstance(reason, _coconut.unhandled_data_type(_HUnit.Reason, 1)[0] or _HUnit.Reason) or _coconut.isinstance(reason, _coconut.unhandled_data_type(_HUnit.ExpectedButGot, 3)[0] or _HUnit.ExpectedButGot):  #136 (line in Coconut source)
                pass  #136 (line in Coconut source)
            else:  #136 (line in Coconut source)
                _coconut.match_must_be_total(reason)  #136 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, _HUnit.Reason, '_HUnit.Reason', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _HUnit.ExpectedButGot, '_HUnit.ExpectedButGot', 3)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        if _coconut.isinstance(reason, _HUnit.Reason):  #138 (line in Coconut source)
            msg = _coconut.fields_of(_HUnit.Reason)(reason)[0]  #138 (line in Coconut source)
            return Reason(preface + "\n" + msg)  #138 (line in Coconut source)
        if _coconut.isinstance(reason, _HUnit.ExpectedButGot):  #139 (line in Coconut source)
            more = _coconut.fields_of(_HUnit.ExpectedButGot)(reason)[0]  #139 (line in Coconut source)
            expected = _coconut.fields_of(_HUnit.ExpectedButGot)(reason)[1]  #139 (line in Coconut source)
            actual = _coconut.fields_of(_HUnit.ExpectedButGot)(reason)[2]  #139 (line in Coconut source)
            return ExpectedButGot(Just("\n".join([preface,] + list(more))), expected, actual)  #140 (line in Coconut source)


        raise _coconut.NotImplementedError  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    @_coconut_match_params('2 preface, reason', {"preface": 'str', "reason": '_HUnit.FailureReason', "return": 'FailureReason'})  #136 (line in Coconut source)
    def _with_preface(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
        if not _coconut_match_check_3:  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("preface" not in _coconut_match_kwargs):  #138 (line in Coconut source)
                _coconut_match_set_name_preface = _coconut_match_args[0]  #138 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, _HUnit.Reason):  #138 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, _HUnit.Reason, '_HUnit.Reason', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #138 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_14[0]  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_3 = True  #138 (line in Coconut source)
            if _coconut_match_check_3:  #138 (line in Coconut source)
                preface = _coconut_match_set_name_preface  #138 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #138 (line in Coconut source)

                return Reason(preface + "\n" + msg)  #138 (line in Coconut source)

        if not _coconut_match_check_3:  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("preface" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                _coconut_match_set_name_preface = _coconut_match_args[0]  #139 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _HUnit.ExpectedButGot):  #139 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, _HUnit.ExpectedButGot, '_HUnit.ExpectedButGot', 3)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_match_temp_16[0]  #139 (line in Coconut source)
                        _coconut_match_set_name_expected = _coconut_match_temp_16[1]  #139 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_16[2]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_3 = True  #139 (line in Coconut source)
            if _coconut_match_check_3:  #139 (line in Coconut source)
                preface = _coconut_match_set_name_preface  #139 (line in Coconut source)
                more = _coconut_match_set_name_more  #139 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #139 (line in Coconut source)
                actual = _coconut_match_set_name_actual  #139 (line in Coconut source)

                return ExpectedButGot(Just("\n".join([preface,] + list(more))), expected, actual)  #140 (line in Coconut source)



        if _coconut_match_check_3 is False:  #136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_preface:', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)




def _numbers(result: T.Any) -> str:  #143 (line in Coconut source)
    _coconut_where_shrinks_0 = (  #145 (line in Coconut source)
        f" and {_plural(result.numShrinks, 'shrink')}" if result.numShrinks else "")  #146 (line in Coconut source)


    return f"(after {_plural(result.numTests, 'test')}{_coconut_where_shrinks_0})"  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers)  #143 (line in Coconut source)


def _arguments(result: T.Any) -> T.List[str]:  #150 (line in Coconut source)
    return ["  " + arg for arg in result.failingTestCase]  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arguments)  #150 (line in Coconut source)


def formatException(exc: BaseException) -> str:  #155 (line in Coconut source)
    """
    formatException :: SomeException -> String
    """  #158 (line in Coconut source)
    return f"{type(exc).__name__}\n{exc}".rstrip("\n")  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatException)  #155 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #162 (line in Coconut source)
    return f"{n} {word}" + ("" if n == 1 else "s")  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #162 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def _outcome(params: Params, arg: T.Any, example: T.Any) -> IO[Result]:  #165 (line in Coconut source)
        """
    The result of an example, given its argument: a Result, a bool, an
    action, a QuickCheck Property, a function from the argument (or from
    nothing) to any of those, or a list of them that all have to succeed. An
    action or function that gives anything else (such as None) succeeds.
    """  #165 (line in Coconut source)

        if _coconut.isinstance(example, Result):  #173 (line in Coconut source)
            _coconut_case_x_0 = example  #173 (line in Coconut source)
            return IO.__pure__(_coconut_case_x_0)  #173 (line in Coconut source)
        if _coconut.isinstance(example, bool):  #174 (line in Coconut source)
            _coconut_case_x_1 = example  #174 (line in Coconut source)
            return IO.__pure__(  #174 (line in Coconut source)
                _success if _coconut_case_x_1 else Result("", Failure(nothing, NoReason())))  #175 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_QC.Property, _coconut.typing.cast(_QC.Property, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #177 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_4):  #177 (line in Coconut source)
            prop = example  #177 (line in Coconut source)
            return (  #178 (line in Coconut source)
                (fmap)(_quickcheck_status,  #182 (line in Coconut source)
                _QC.quickCheckWithResult(  #179 (line in Coconut source)
                    params.paramsQuickCheckArgs._replace(chatty=False), prop)))  #180 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #184 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_5):  #184 (line in Coconut source)
            io = example  #184 (line in Coconut source)
            return (bind)(io, _coconut_partial(_outcome, params, arg))  #184 (line in Coconut source)
# (another monad says how to run its actions)
        _coconut_case_item_1 = example  #186 (line in Coconut source)
        if _coconut.bool():  #186 (line in Coconut source)
            m = _coconut_sentinel  #186 (line in Coconut source)
            return (bind)(method(m, "__evaluateExample__")(arg), _coconut_partial(_outcome, params, arg))  #186 (line in Coconut source)
        if _coconut.isinstance(example, list):  #189 (line in Coconut source)
            xs = _coconut_sentinel  #189 (line in Coconut source)
            return _all_of(params, arg, xs)  #189 (line in Coconut source)
        func = _coconut_sentinel  #190 (line in Coconut source)
        _coconut_case_arg_1 = arg  #190 (line in Coconut source)
        if callable(func):  #190 (line in Coconut source)
            return ((bind)(IO(lambda: _apply(func, _coconut_case_arg_1)), _coconut_partial(_outcome, params, _coconut_case_arg_1)))  #191 (line in Coconut source)
        return IO.__pure__(_success)  #193 (line in Coconut source)


else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('3 params, arg, example', {"params": 'Params', "arg": 'T.Any', "example": 'T.Any', "return": 'IO[Result]'})  #171 (line in Coconut source)
    def _outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """
    The result of an example, given its argument: a Result, a bool, an
    action, a QuickCheck Property, a function from the argument (or from
    nothing) to any of those, or a list of them that all have to succeed. An
    action or function that gives anything else (such as None) succeeds.
    """  #165 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #165 (line in Coconut source)
        if not _coconut_match_check_4:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #173 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, Result):  #173 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #173 (line in Coconut source)
                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                        _coconut_match_check_4 = True  #173 (line in Coconut source)
            if _coconut_match_check_4:  #173 (line in Coconut source)
                x = _coconut_match_set_name_x  #173 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(x)  #173 (line in Coconut source)

        if not _coconut_match_check_4:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #174 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, bool):  #174 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #174 (line in Coconut source)
                    if not _coconut_match_kwargs:  #174 (line in Coconut source)
                        _coconut_match_check_4 = True  #174 (line in Coconut source)
            if _coconut_match_check_4:  #174 (line in Coconut source)
                x = _coconut_match_set_name_x  #174 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(  #174 (line in Coconut source)
                    _success if x else Result("", Failure(nothing, NoReason())))  #175 (line in Coconut source)

        if not _coconut_match_check_4:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("params" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("prop" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_args[0]  #177 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("prop")  #177 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_19, _QC.Property):  #177 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_19  #177 (line in Coconut source)
                    if not _coconut_match_kwargs:  #177 (line in Coconut source)
                        _coconut_match_check_4 = True  #177 (line in Coconut source)
            if _coconut_match_check_4:  #177 (line in Coconut source)
                params = _coconut_match_set_name_params  #177 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #177 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_quickcheck_status,  #182 (line in Coconut source)
                    _QC.quickCheckWithResult(  #179 (line in Coconut source)
                        params.paramsQuickCheckArgs._replace(chatty=False), prop))  #180 (line in Coconut source)

        if not _coconut_match_check_4:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("io" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("params")  #184 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #184 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("io")  #184 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_20  #184 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_21  #184 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, IO):  #184 (line in Coconut source)
                    _coconut_match_set_name_io = _coconut_match_temp_22  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_4 = True  #184 (line in Coconut source)
            if _coconut_match_check_4:  #184 (line in Coconut source)
                params = _coconut_match_set_name_params  #184 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #184 (line in Coconut source)
                io = _coconut_match_set_name_io  #184 (line in Coconut source)

                return _coconut_tail_call_of((bind))(io, _coconut_partial(_outcome, params, arg))  #184 (line in Coconut source)


        if not _coconut_match_check_4:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("params")  #186 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #186 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #186 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_23  #186 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_24  #186 (line in Coconut source)
                if (defines)(_coconut_match_temp_25, "__evaluateExample__"):  #186 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_25  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_4 = True  #186 (line in Coconut source)
            if _coconut_match_check_4:  #186 (line in Coconut source)
                params = _coconut_match_set_name_params  #186 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #186 (line in Coconut source)
                m = _coconut_match_set_name_m  #186 (line in Coconut source)

                return _coconut_tail_call_of((bind))(method(m, "__evaluateExample__")(arg), _coconut_partial(_outcome, params, arg))  #186 (line in Coconut source)

        if not _coconut_match_check_4:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("params")  #189 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #189 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #189 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_26  #189 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_27  #189 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, list):  #189 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_28  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_4 = True  #189 (line in Coconut source)
            if _coconut_match_check_4:  #189 (line in Coconut source)
                params = _coconut_match_set_name_params  #189 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #189 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #189 (line in Coconut source)

                return _coconut_tail_call_of(_all_of)(params, arg, xs)  #189 (line in Coconut source)

        if not _coconut_match_check_4:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("params")  #190 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #190 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #190 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_29  #190 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_30  #190 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_31  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_4 = True  #190 (line in Coconut source)
            if _coconut_match_check_4:  #190 (line in Coconut source)
                params = _coconut_match_set_name_params  #190 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #190 (line in Coconut source)
                func = _coconut_match_set_name_func  #190 (line in Coconut source)
                if callable(func):  #190 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(IO(lambda: _apply(func, arg)), _coconut_partial(_outcome, params, arg))  #191 (line in Coconut source)
                else:  #190 (line in Coconut source)
                    _coconut_match_check_4 = False  #190 (line in Coconut source)

        if not _coconut_match_check_4:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 3:  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_4 = True  #193 (line in Coconut source)
            if _coconut_match_check_4:  #193 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(_success)  #193 (line in Coconut source)



        if _coconut_match_check_4 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outcome:', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




@_coconut_tco  #196 (line in Coconut source)
def _all_of(params: Params, arg: T.Any, examples: T.List[T.Any]) -> IO[Result]:  #196 (line in Coconut source)
    if not examples:  #197 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(_success)  #197 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_outcome(params, arg, examples[0]),  #197 (line in Coconut source)
        (lambda result: _all_of(  #198 (line in Coconut source)
            params, arg, examples[1:]  #199 (line in Coconut source)
        ) if (isinstance)(result.resultStatus, Success) else pure(result)))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #196 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def _hooked_property(hook: Hook, prop: _QC.Property) -> _QC.Property:  #204 (line in Coconut source)
    return _coconut_tail_call_of(_QC.Property)(lambda n, r: _hooked_rose(hook, lambda: prop.rose(n, r)))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hooked_property)  #204 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _hooked_rose(hook: Hook, test: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #208 (line in Coconut source)
    """The outcome of a test that runs inside of a hook, as do those that it shrinks to."""  #209 (line in Coconut source)
    done: IORef[T.Any] = unIO(newIORef(None))  #210 (line in Coconut source)
# (a hook that fails makes the test fail)
    ran = safe_call(lambda: unIO(hook(lambda _: (bind)(IO(test), _coconut_partial(writeIORef, done)))))  #212 (line in Coconut source)
    rose = unIO(readIORef(done))  #213 (line in Coconut source)
    if ran.error is not None:  #215 (line in Coconut source)
        return _coconut_tail_call_of(_QC._Rose)(_QC._Outcome(False, error=ran.error))  #215 (line in Coconut source)
    if rose is None:  #216 (line in Coconut source)
        return rose  #216 (line in Coconut source)
    return _coconut_tail_call_of(rose._replace)(  #217 (line in Coconut source)
            children=lambda: unfold(_coconut_partial(_next_rose, hook), iter(rose.children())))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hooked_rose)  #208 (line in Coconut source)


def _next_rose(hook: Hook, roses: T.Iterator[T.Any]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Iterator[T.Any]])]:  #223 (line in Coconut source)
    _coconut_where_rose_0 = _hooked_rose(hook, lambda: next(roses, None))  #225 (line in Coconut source)


    return (_coconut_where_rose_0, roses) if _coconut_where_rose_0 is not None else None  #224 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_rose)  #223 (line in Coconut source)


@do  #228 (line in Coconut source)
async def evaluateExample(example: T.Any, params: Params, hook: Hook) -> IO[Result]:  #229 (line in Coconut source)
    """
    evaluateExample :: Example e => e -> Params -> (ActionWith (Arg e) -> IO ()) -> ProgressCallback -> IO Result
    -- runs an example inside of its hooks
    -- if example is a QuickCheck property, the hooks run around each test of
    --  it; if it's a function that gives one, they run once around them all
    """  #235 (line in Coconut source)
    if (isinstance)(example, _QC.Property):  #236 (line in Coconut source)
        return _outcome(params, (), _hooked_property(hook, example))  #237 (line in Coconut source)
    ref = await newIORef(_success)  #238 (line in Coconut source)
    await hook(lambda arg: (bind)(_outcome(params, arg, example), _coconut_partial(writeIORef, ref)))  #239 (line in Coconut source)
    return readIORef(ref)  #240 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluateExample)  #228 (line in Coconut source)


if TYPE_CHECKING:  #243 (line in Coconut source)
    def _exception_status(exc: BaseException) -> ResultStatus:  #243 (line in Coconut source)
        """What an exception from an example says about it."""  #243 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(PendingException, _coconut.typing.cast(PendingException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #246 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_6):  #246 (line in Coconut source)
            _coconut_case_exc_2 = exc  #246 (line in Coconut source)
            return Pending(_coconut_case_exc_2.location, _coconut_case_exc_2.reason)  #246 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(HUnitFailure, _coconut.typing.cast(HUnitFailure, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #247 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_7):  #247 (line in Coconut source)
            _coconut_case_exc_3 = exc  #247 (line in Coconut source)
            return Failure(  #247 (line in Coconut source)
                _coconut_case_exc_3.location, _hunit_reason(_coconut_case_exc_3.reason))  #248 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(AssertionError, _coconut.typing.cast(AssertionError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #250 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_8):  #250 (line in Coconut source)
            _coconut_case_exc_4 = exc  #250 (line in Coconut source)
            return Failure(  #250 (line in Coconut source)
                _raised_at(_coconut_case_exc_4), Reason(str(_coconut_case_exc_4) or "assertion failed"))  #251 (line in Coconut source)
        return Failure(nothing, Error(nothing, exc))  #253 (line in Coconut source)


else:  #243 (line in Coconut source)
    @_coconut_match_params('0 exc', {"exc": 'BaseException', "return": 'ResultStatus'})  #243 (line in Coconut source)
    def _exception_status(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #243 (line in Coconut source)
        """What an exception from an example says about it."""  #243 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #243 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #243 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #243 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #243 (line in Coconut source)
        if not _coconut_match_check_5:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #246 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, PendingException):  #246 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_32  #246 (line in Coconut source)
                    if not _coconut_match_kwargs:  #246 (line in Coconut source)
                        _coconut_match_check_5 = True  #246 (line in Coconut source)
            if _coconut_match_check_5:  #246 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #246 (line in Coconut source)

                return Pending(exc.location, exc.reason)  #246 (line in Coconut source)

        if not _coconut_match_check_5:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #247 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_33, HUnitFailure):  #247 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_33  #247 (line in Coconut source)
                    if not _coconut_match_kwargs:  #247 (line in Coconut source)
                        _coconut_match_check_5 = True  #247 (line in Coconut source)
            if _coconut_match_check_5:  #247 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #247 (line in Coconut source)

                return Failure(  #247 (line in Coconut source)
                    exc.location, _hunit_reason(exc.reason))  #248 (line in Coconut source)

        if not _coconut_match_check_5:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #250 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, AssertionError):  #250 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_34  #250 (line in Coconut source)
                    if not _coconut_match_kwargs:  #250 (line in Coconut source)
                        _coconut_match_check_5 = True  #250 (line in Coconut source)
            if _coconut_match_check_5:  #250 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #250 (line in Coconut source)

                return Failure(  #250 (line in Coconut source)
                    _raised_at(exc), Reason(str(exc) or "assertion failed"))  #251 (line in Coconut source)

        if not _coconut_match_check_5:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #253 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #253 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_35  #253 (line in Coconut source)
                if not _coconut_match_kwargs:  #253 (line in Coconut source)
                    _coconut_match_check_5 = True  #253 (line in Coconut source)
            if _coconut_match_check_5:  #253 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #253 (line in Coconut source)

                return Failure(nothing, Error(nothing, exc))  #253 (line in Coconut source)



        if _coconut_match_check_5 is False:  #243 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exception_status:', _coconut_match_args, _coconut_match_kwargs)  #243 (line in Coconut source)




if TYPE_CHECKING:  #256 (line in Coconut source)
    def _hunit_reason(reason: _HUnit.FailureReason) -> FailureReason:  #256 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #256 (line in Coconut source)
            if _coconut.isinstance(reason, _coconut.unhandled_data_type(_HUnit.Reason, 1)[0] or _HUnit.Reason) or _coconut.isinstance(reason, _coconut.unhandled_data_type(_HUnit.ExpectedButGot, 3)[0] or _HUnit.ExpectedButGot):  #256 (line in Coconut source)
                pass  #256 (line in Coconut source)
            else:  #256 (line in Coconut source)
                _coconut.match_must_be_total(reason)  #256 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _HUnit.Reason, '_HUnit.Reason', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _HUnit.ExpectedButGot, '_HUnit.ExpectedButGot', 3)  # type: _coconut_matched_fields  #259 (line in Coconut source)
        if _coconut.isinstance(reason, _HUnit.Reason):  #258 (line in Coconut source)
            msg = _coconut.fields_of(_HUnit.Reason)(reason)[0]  #258 (line in Coconut source)
            return Reason(msg)  #258 (line in Coconut source)
        if _coconut.isinstance(reason, _HUnit.ExpectedButGot):  #260 (line in Coconut source)
            preface = _coconut.fields_of(_HUnit.ExpectedButGot)(reason)[0]  #260 (line in Coconut source)
            expected = _coconut.fields_of(_HUnit.ExpectedButGot)(reason)[1]  #260 (line in Coconut source)
            actual = _coconut.fields_of(_HUnit.ExpectedButGot)(reason)[2]  #260 (line in Coconut source)
            return ExpectedButGot(preface, expected, actual)  #260 (line in Coconut source)


        raise _coconut.NotImplementedError  #256 (line in Coconut source)
else:  #256 (line in Coconut source)
    @_coconut_match_params('1 reason', {"reason": '_HUnit.FailureReason', "return": 'FailureReason'})  #256 (line in Coconut source)
    def _hunit_reason(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #256 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #256 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #256 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #256 (line in Coconut source)
        if not _coconut_match_check_6:  #258 (line in Coconut source)
            if _coconut_match_args_len == 1:  #258 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, _HUnit.Reason):  #258 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, _HUnit.Reason, '_HUnit.Reason', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #258 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_37[0]  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_6 = True  #258 (line in Coconut source)
            if _coconut_match_check_6:  #258 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #258 (line in Coconut source)

                return Reason(msg)  #258 (line in Coconut source)

        if not _coconut_match_check_6:  #259 (line in Coconut source)
            if _coconut_match_args_len == 1:  #259 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #259 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, _HUnit.ExpectedButGot):  #259 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, _HUnit.ExpectedButGot, '_HUnit.ExpectedButGot', 3)  # type: _coconut_matched_fields  #259 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #259 (line in Coconut source)
                        _coconut_match_set_name_preface = _coconut_match_temp_39[0]  #259 (line in Coconut source)
                        _coconut_match_set_name_expected = _coconut_match_temp_39[1]  #259 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_39[2]  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_6 = True  #259 (line in Coconut source)
            if _coconut_match_check_6:  #259 (line in Coconut source)
                preface = _coconut_match_set_name_preface  #259 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #259 (line in Coconut source)
                actual = _coconut_match_set_name_actual  #259 (line in Coconut source)

                return ExpectedButGot(preface, expected, actual)  #261 (line in Coconut source)



        if _coconut_match_check_6 is False:  #256 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hunit_reason:', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)




@_coconut_tco  #264 (line in Coconut source)
def _raised_at(exc: BaseException) -> Maybe[SrcLoc]:  #264 (line in Coconut source)
    """Where exc was raised."""  #265 (line in Coconut source)
    tracebacks = unfold(  #266 (line in Coconut source)
        lambda tb: (tb, tb.tb_next) if tb is not None else None, exc.__traceback__)  #267 (line in Coconut source)
    frames = [  #269 (line in Coconut source)
        (tb.tb_frame, tb.tb_lineno) for tb in tracebacks if not _is_runtime(tb.tb_frame)]  #270 (line in Coconut source)
    if frames:  #272 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_location(*frames[-1]))  #272 (line in Coconut source)
    return nothing  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raised_at)  #264 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def safeEvaluate(action: IO[Result]) -> IO[Result]:  #275 (line in Coconut source)
    """
    safeEvaluate :: IO Result -> IO Result
    -- turns exceptions into failures, or into pending examples
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda result: (  #280 (line in Coconut source)
        Result("", _exception_status(result.x)) if (isinstance)(result, Left) else result.x),  #281 (line in Coconut source)
        try_(action, Exception))  #280 (line in Coconut source)


# Trees of items:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeEvaluate)  #275 (line in Coconut source)


class Item(_coconut.typing.NamedTuple("Item", [("itemRequirement", 'str'), ("itemLocation", 'Maybe[SrcLoc]'), ("itemIsParallelizable", 'Maybe[bool]'), ("itemIsFocused", 'bool'), ("itemExample", '_coconut.typing.Callable[[Params, Hook], IO[Result]]')])):  #288 (line in Coconut source)
    """
    data Item a = Item {itemRequirement :: String, itemLocation :: Maybe Location, itemIsParallelizable :: Maybe Bool, itemIsFocused :: Bool, itemExample :: ...}
    """  #297 (line in Coconut source)


    __slots__ = ()  #288 (line in Coconut source)
    _coconut_is_data = True  #288 (line in Coconut source)
    __match_args__ = ('itemRequirement', 'itemLocation', 'itemIsParallelizable', 'itemIsFocused', 'itemExample')  #288 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #288 (line in Coconut source)
    def __eq__(self, other):  #288 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #288 (line in Coconut source)
    def __hash__(self):  #288 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #288 (line in Coconut source)
    if not TYPE_CHECKING:  #288 (line in Coconut source)
        itemRequirement: str  #288 (line in Coconut source)
        itemLocation: Maybe[SrcLoc]  #288 (line in Coconut source)
        itemIsParallelizable: Maybe[bool]  #288 (line in Coconut source)
        itemIsFocused: bool  #288 (line in Coconut source)
        itemExample: _coconut.typing.Callable[[Params, Hook], IO[Result]]  #288 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #288 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #288 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #288 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #288 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #288 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (itemRequirement, itemLocation, itemIsParallelizable, itemIsFocused, itemExample,) = _coconut.data_field_getters(5)  #288 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #288 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('itemRequirement', 'itemLocation', 'itemIsParallelizable', 'itemIsFocused', 'itemExample'))  #288 (line in Coconut source)

class _coconut_union_Tree(_coconut.union_base):  #300 (line in Coconut source)
    """
    data Tree c a = Node String [Tree c a] | NodeWithCleanup (Maybe (String, Location)) c [Tree c a] | Leaf a
    """  #303 (line in Coconut source)
    __slots__ = ()  #300 (line in Coconut source)
    if TYPE_CHECKING:  #300 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Node], _coconut.typing.Type[NodeWithCleanup], _coconut.typing.Type[Leaf]], ...]]'  #300 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tree]]'  #300 (line in Coconut source)
    else:  #300 (line in Coconut source)
        _coconut_union_variants = ('Node', 'NodeWithCleanup', 'Leaf')  #300 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Tree'))(_coconut_union_Tree)  #300 (line in Coconut source)
class Node(_coconut_union_Tree, _coconut.typing.NamedTuple("Node", [("label", 'str'), ("children", 'T.Tuple[Tree, ...]')]), _coconut.union_variant):  #304 (line in Coconut source)
    __slots__ = ()  #304 (line in Coconut source)
    _coconut_is_data = True  #304 (line in Coconut source)
    __match_args__ = ('label', 'children')  #304 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #304 (line in Coconut source)
    def __eq__(self, other):  #304 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #304 (line in Coconut source)
    def __hash__(self):  #304 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #304 (line in Coconut source)
    if not TYPE_CHECKING:  #304 (line in Coconut source)
        label: str  #304 (line in Coconut source)
        children: T.Tuple[Tree, ...]  #304 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #304 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #304 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #304 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #304 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #304 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, children,) = _coconut.data_field_getters(2)  #304 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #304 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'children'))  #304 (line in Coconut source)
class NodeWithCleanup(_coconut_union_Tree, _coconut.typing.NamedTuple("NodeWithCleanup", [("cleanup", 'IO[T.Any]'), ("children", 'T.Tuple[Tree, ...]')]), _coconut.union_variant):  #305 (line in Coconut source)
    __slots__ = ()  #305 (line in Coconut source)
    _coconut_is_data = True  #305 (line in Coconut source)
    __match_args__ = ('cleanup', 'children')  #305 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #305 (line in Coconut source)
    def __eq__(self, other):  #305 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #305 (line in Coconut source)
    def __hash__(self):  #305 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #305 (line in Coconut source)
    if not TYPE_CHECKING:  #305 (line in Coconut source)
        cleanup: IO[T.Any]  #305 (line in Coconut source)
        children: T.Tuple[Tree, ...]  #305 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #305 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #305 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #305 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #305 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #305 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cleanup, children,) = _coconut.data_field_getters(2)  #305 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #305 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cleanup', 'children'))  #305 (line in Coconut source)
class Leaf(_coconut_union_Tree, _coconut.typing.NamedTuple("Leaf", [("item", 'Item')]), _coconut.union_variant):  #306 (line in Coconut source)
    __slots__ = ()  #306 (line in Coconut source)
    _coconut_is_data = True  #306 (line in Coconut source)
    __match_args__ = ('item',)  #306 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #306 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #306 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #306 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #306 (line in Coconut source)
    def __eq__(self, other):  #306 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #306 (line in Coconut source)
    def __hash__(self):  #306 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #306 (line in Coconut source)
    if not TYPE_CHECKING:  #306 (line in Coconut source)
        item: Item  #306 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #306 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #306 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #306 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #306 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #306 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (item,) = _coconut.data_field_getters(1)  #306 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #306 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('item',))  #306 (line in Coconut source)


if TYPE_CHECKING:  #300 (line in Coconut source)
    Tree = Node | NodeWithCleanup | Leaf  #300 (line in Coconut source)
else:  #300 (line in Coconut source)
    _coconut_union_Tree.__union_variants__ = (Node, NodeWithCleanup, Leaf)  #300 (line in Coconut source)
    _coconut_union_Tree.__union__ = _coconut_union_Tree  #300 (line in Coconut source)
    Tree = _coconut_union_Tree  #300 (line in Coconut source)

if TYPE_CHECKING:  #309 (line in Coconut source)
    SpecTree = _coconut.TypeAliasType("SpecTree", 'Tree')  # type: _coconut.typing.TypeAlias  #309 (line in Coconut source)
else:  #309 (line in Coconut source)
    SpecTree = _coconut_type_alias('SpecTree', 'Tree', _coconut.globals())  #309 (line in Coconut source)

if TYPE_CHECKING:  #310 (line in Coconut source)
    Forest = _coconut.TypeAliasType("Forest", 'T.Tuple[Tree, ...]')  # type: _coconut.typing.TypeAlias  #310 (line in Coconut source)
else:  #310 (line in Coconut source)
    Forest = _coconut_type_alias('Forest', 'T.Tuple[Tree, ...]', _coconut.globals())  #310 (line in Coconut source)



if TYPE_CHECKING:  #313 (line in Coconut source)
    def _map_items(func: _coconut.typing.Callable[[Item], Item], tree: Tree) -> Tree:  #313 (line in Coconut source)
        """Changes every item of a tree."""  #313 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #313 (line in Coconut source)
            if _coconut.isinstance(tree, Node) or _coconut.isinstance(tree, NodeWithCleanup) or _coconut.isinstance(tree, Leaf):  #313 (line in Coconut source)
                pass  #313 (line in Coconut source)
            else:  #313 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #313 (line in Coconut source)
        if _coconut.isinstance(tree, Node):  #316 (line in Coconut source)
            name = tree.label  #316 (line in Coconut source)
            _coconut_case_children_0 = tree.children  #316 (line in Coconut source)
            return Node(  #316 (line in Coconut source)
                name, tuple(map(_coconut_partial(_map_items, func), _coconut_case_children_0)))  #317 (line in Coconut source)
        if _coconut.isinstance(tree, NodeWithCleanup):  #319 (line in Coconut source)
            cleanup = tree.cleanup  #319 (line in Coconut source)
            _coconut_case_children_1 = tree.children  #319 (line in Coconut source)
            return NodeWithCleanup(  #319 (line in Coconut source)
                cleanup, tuple(map(_coconut_partial(_map_items, func), _coconut_case_children_1)))  #320 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #322 (line in Coconut source)
            item = tree.item  #322 (line in Coconut source)
            return Leaf(func(item))  #322 (line in Coconut source)


        raise _coconut.NotImplementedError  #313 (line in Coconut source)
else:  #313 (line in Coconut source)
    @_coconut_match_params('2 func, tree', {"func": '_coconut.typing.Callable[[Item], Item]', "tree": 'Tree', "return": 'Tree'})  #313 (line in Coconut source)
    def _map_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)
        """Changes every item of a tree."""  #313 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #313 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #313 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
        if not _coconut_match_check_7:  #316 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #316 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #316 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #316 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Node):  #316 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Node and _coconut.len(_coconut_match_temp_40) == 2 else _coconut_match_data_fields(_coconut_match_temp_40, Node, 'Node', 2)  #316 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #316 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_41[0]  #316 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_41[1]  #316 (line in Coconut source)
                        if not _coconut_match_kwargs:  #316 (line in Coconut source)
                            _coconut_match_check_7 = True  #316 (line in Coconut source)
            if _coconut_match_check_7:  #316 (line in Coconut source)
                func = _coconut_match_set_name_func  #316 (line in Coconut source)
                name = _coconut_match_set_name_name  #316 (line in Coconut source)
                children = _coconut_match_set_name_children  #316 (line in Coconut source)

                return Node(  #316 (line in Coconut source)
                    name, tuple(map(_coconut_partial(_map_items, func), children)))  #317 (line in Coconut source)

        if not _coconut_match_check_7:  #319 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #319 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #319 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #319 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, NodeWithCleanup):  #319 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is NodeWithCleanup and _coconut.len(_coconut_match_temp_42) == 2 else _coconut_match_data_fields(_coconut_match_temp_42, NodeWithCleanup, 'NodeWithCleanup', 2)  #319 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #319 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_43[0]  #319 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_43[1]  #319 (line in Coconut source)
                        if not _coconut_match_kwargs:  #319 (line in Coconut source)
                            _coconut_match_check_7 = True  #319 (line in Coconut source)
            if _coconut_match_check_7:  #319 (line in Coconut source)
                func = _coconut_match_set_name_func  #319 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #319 (line in Coconut source)
                children = _coconut_match_set_name_children  #319 (line in Coconut source)

                return NodeWithCleanup(  #319 (line in Coconut source)
                    cleanup, tuple(map(_coconut_partial(_map_items, func), children)))  #320 (line in Coconut source)

        if not _coconut_match_check_7:  #322 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #322 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #322 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #322 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Leaf):  #322 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is Leaf and _coconut.len(_coconut_match_temp_44) == 1 else _coconut_match_data_fields(_coconut_match_temp_44, Leaf, 'Leaf', 1)  #322 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #322 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_45[0]  #322 (line in Coconut source)
                        if not _coconut_match_kwargs:  #322 (line in Coconut source)
                            _coconut_match_check_7 = True  #322 (line in Coconut source)
            if _coconut_match_check_7:  #322 (line in Coconut source)
                func = _coconut_match_set_name_func  #322 (line in Coconut source)
                item = _coconut_match_set_name_item  #322 (line in Coconut source)

                return Leaf(func(item))  #322 (line in Coconut source)



        if _coconut_match_check_7 is False:  #313 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_items:', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)




if TYPE_CHECKING:  #325 (line in Coconut source)
    def _filter_tree(pred: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Tuple[str, ...], str]), Item], bool], groups: T.Tuple[str, ...], tree: Tree) -> Forest:  #325 (line in Coconut source)
        """
    The items that pred holds for (given their path), without the groups that
    are left empty.
    """  #325 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #325 (line in Coconut source)
            if _coconut.isinstance(tree, Node) or _coconut.isinstance(tree, NodeWithCleanup) or _coconut.isinstance(tree, Leaf):  #325 (line in Coconut source)
                pass  #325 (line in Coconut source)
            else:  #325 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #325 (line in Coconut source)
        if _coconut.isinstance(tree, Node):  #331 (line in Coconut source)
            name = tree.label  #331 (line in Coconut source)
            _coconut_case_children_2 = tree.children  #331 (line in Coconut source)
            _coconut_where_kept_0 = _filter_forest(pred, groups + (name,), _coconut_case_children_2)  #332 (line in Coconut source)
            return (Node(name, _coconut_where_kept_0),) if _coconut_where_kept_0 else ()  #331 (line in Coconut source)

        if _coconut.isinstance(tree, NodeWithCleanup):  #333 (line in Coconut source)
            cleanup = tree.cleanup  #333 (line in Coconut source)
            _coconut_case_children_3 = tree.children  #333 (line in Coconut source)
            _coconut_where_kept_1 = _filter_forest(pred, groups, _coconut_case_children_3)  #334 (line in Coconut source)
            return (NodeWithCleanup(cleanup, _coconut_where_kept_1),) if _coconut_where_kept_1 else ()  #333 (line in Coconut source)

        if _coconut.isinstance(tree, Leaf):  #335 (line in Coconut source)
            _coconut_case_tree_0 = tree  #336 (line in Coconut source)
            item = tree.item  #336 (line in Coconut source)
            return ((_coconut_case_tree_0,) if pred((groups, item.itemRequirement), item) else ())  #336 (line in Coconut source)


        raise _coconut.NotImplementedError  #325 (line in Coconut source)
else:  #325 (line in Coconut source)
    @_coconut_match_params('0 pred, groups, tree', {"pred": '_coconut.typing.Callable[[(_coconut.typing.Tuple[T.Tuple[str, ...], str]), Item], bool]', "groups": 'T.Tuple[str, ...]', "tree": 'Tree', "return": 'Forest'})  #325 (line in Coconut source)
    def _filter_tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #325 (line in Coconut source)
        """
    The items that pred holds for (given their path), without the groups that
    are left empty.
    """  #325 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #325 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #325 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #325 (line in Coconut source)
        if not _coconut_match_check_8:  #331 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pred" not in _coconut_match_kwargs) and ("groups" not in _coconut_match_kwargs):  #331 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #331 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[1]  #331 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2]  #331 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Node):  #331 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is Node and _coconut.len(_coconut_match_temp_46) == 2 else _coconut_match_data_fields(_coconut_match_temp_46, Node, 'Node', 2)  #331 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #331 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_47[0]  #331 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_47[1]  #331 (line in Coconut source)
                        if not _coconut_match_kwargs:  #331 (line in Coconut source)
                            _coconut_match_check_8 = True  #331 (line in Coconut source)
            if _coconut_match_check_8:  #331 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #331 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #331 (line in Coconut source)
                name = _coconut_match_set_name_name  #331 (line in Coconut source)
                children = _coconut_match_set_name_children  #331 (line in Coconut source)

                _coconut_where_kept_0 = _filter_forest(pred, groups + (name,), children)  #332 (line in Coconut source)
                return (Node(name, _coconut_where_kept_0),) if _coconut_where_kept_0 else ()  #331 (line in Coconut source)


        if not _coconut_match_check_8:  #333 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pred" not in _coconut_match_kwargs) and ("groups" not in _coconut_match_kwargs):  #333 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #333 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[1]  #333 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2]  #333 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, NodeWithCleanup):  #333 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is NodeWithCleanup and _coconut.len(_coconut_match_temp_48) == 2 else _coconut_match_data_fields(_coconut_match_temp_48, NodeWithCleanup, 'NodeWithCleanup', 2)  #333 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #333 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_49[0]  #333 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_49[1]  #333 (line in Coconut source)
                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                            _coconut_match_check_8 = True  #333 (line in Coconut source)
            if _coconut_match_check_8:  #333 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #333 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #333 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #333 (line in Coconut source)
                children = _coconut_match_set_name_children  #333 (line in Coconut source)

                _coconut_where_kept_1 = _filter_forest(pred, groups, children)  #334 (line in Coconut source)
                return (NodeWithCleanup(cleanup, _coconut_where_kept_1),) if _coconut_where_kept_1 else ()  #333 (line in Coconut source)


        if not _coconut_match_check_8:  #335 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("groups" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tree" in _coconut_match_kwargs)):  #335 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #335 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("groups")  #335 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tree")  #335 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Leaf):  #335 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_50  #335 (line in Coconut source)
                    _coconut_match_set_name_groups = _coconut_match_temp_51  #335 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_temp_52  #335 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is Leaf and _coconut.len(_coconut_match_temp_52) == 1 else _coconut_match_data_fields(_coconut_match_temp_52, Leaf, 'Leaf', 1)  #335 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #335 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_53[0]  #335 (line in Coconut source)
                        if not _coconut_match_kwargs:  #335 (line in Coconut source)
                            _coconut_match_check_8 = True  #335 (line in Coconut source)
            if _coconut_match_check_8:  #335 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #335 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #335 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #335 (line in Coconut source)
                item = _coconut_match_set_name_item  #335 (line in Coconut source)

                return ((tree,) if pred((groups, item.itemRequirement), item) else ())  #336 (line in Coconut source)



        if _coconut_match_check_8 is False:  #325 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _filter_tree:', _coconut_match_args, _coconut_match_kwargs)  #325 (line in Coconut source)




def _filter_forest(  #340 (line in Coconut source)
    pred: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Tuple[str, ...], str]), Item], bool], groups: T.Tuple[str, ...], forest: Forest  #341 (line in Coconut source)
    ) -> Forest:  #342 (line in Coconut source)
    return tuple((kept for tree in forest for kept in _filter_tree(pred, groups, tree)))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filter_forest)  #340 (line in Coconut source)


def _items(forest: Forest) -> T.List[Item]:  #346 (line in Coconut source)
    return [item for tree in forest for item in _tree_items(tree)]  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #346 (line in Coconut source)


if TYPE_CHECKING:  #351 (line in Coconut source)
    @_coconut_tco  #351 (line in Coconut source)
    def _tree_items(tree: Tree) -> T.List[Item]:  #351 (line in Coconut source)

        if _coconut.isinstance(tree, Leaf):  #353 (line in Coconut source)
            item = tree.item  #353 (line in Coconut source)
            return [item,]  #353 (line in Coconut source)
        return _items(tree.children)  # type: ignore  #354 (line in Coconut source)


# Specs:


else:  #351 (line in Coconut source)
    @_coconut_tco  #351 (line in Coconut source)
    @_coconut_match_params('0 tree', {"tree": 'Tree', "return": 'T.List[Item]'})  #352 (line in Coconut source)
    def _tree_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #351 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #351 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #351 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #351 (line in Coconut source)
        if not _coconut_match_check_9:  #353 (line in Coconut source)
            if _coconut_match_args_len == 1:  #353 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #353 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Leaf):  #353 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is Leaf and _coconut.len(_coconut_match_temp_54) == 1 else _coconut_match_data_fields(_coconut_match_temp_54, Leaf, 'Leaf', 1)  #353 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #353 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_55[0]  #353 (line in Coconut source)
                        if not _coconut_match_kwargs:  #353 (line in Coconut source)
                            _coconut_match_check_9 = True  #353 (line in Coconut source)
            if _coconut_match_check_9:  #353 (line in Coconut source)
                item = _coconut_match_set_name_item  #353 (line in Coconut source)

                return [item,]  #353 (line in Coconut source)

        if not _coconut_match_check_9:  # type: ignore  #354 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tree" in _coconut_match_kwargs)):  # type: ignore  #354 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tree")  # type: ignore  #354 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_56  # type: ignore  #354 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #354 (line in Coconut source)
                    _coconut_match_check_9 = True  # type: ignore  #354 (line in Coconut source)
            if _coconut_match_check_9:  # type: ignore  #354 (line in Coconut source)
                tree = _coconut_match_set_name_tree  # type: ignore  #354 (line in Coconut source)

                return _coconut_tail_call_of(_items)(tree.children)  # type: ignore  #354 (line in Coconut source)






        if _coconut_match_check_9 is False:  #351 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tree_items:', _coconut_match_args, _coconut_match_kwargs)  #351 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #372 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #376 (line in Coconut source)
if TYPE_CHECKING:  #360 (line in Coconut source)
    class _coconut_data_fields_SpecM(_coconut.typing.Tuple['IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #360 (line in Coconut source)
        __match_args__ = ('runSpecM',)  #360 (line in Coconut source)
        def __new__(cls, runSpecM: 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]'):  #360 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #360 (line in Coconut source)
        @_coconut.property  #360 (line in Coconut source)
        def runSpecM(self) -> 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]':  #360 (line in Coconut source)
            raise _coconut.NotImplementedError()  #360 (line in Coconut source)
else:  #360 (line in Coconut source)
    class _coconut_data_fields_SpecM(_coconut.typing.NamedTuple("SpecM", [("runSpecM", 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #360 (line in Coconut source)
        __slots__ = ()  #360 (line in Coconut source)
class SpecM(_coconut_data_fields_SpecM[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #360 (line in Coconut source)
    """
    newtype SpecM b a
    -- a monad that collects spec items, over IO (see runIO); a Spec is a
    --  SpecM () (). It's also a Monoid
    """  #365 (line in Coconut source)
# (so that pytest doesn't try to collect it)
    __slots__ = ()  #360 (line in Coconut source)
    _coconut_is_data = True  #360 (line in Coconut source)
    __match_args__ = ('runSpecM',)  #360 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #360 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #360 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #360 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #360 (line in Coconut source)
    def __eq__(self, other):  #360 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #360 (line in Coconut source)
    def __hash__(self):  #360 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #360 (line in Coconut source)
    if not TYPE_CHECKING:  #360 (line in Coconut source)
        runSpecM: IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]  #360 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #360 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #360 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #360 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #360 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runSpecM,) = _coconut.data_field_getters(1)  #360 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #360 (line in Coconut source)
    __test__ = False  #367 (line in Coconut source)

    @staticmethod  #369 (line in Coconut source)
    def __pure__(x: T.Any) -> SpecM[T.Any]:  #370 (line in Coconut source)
        return SpecM(IO.__pure__((x, ())))  #370 (line in Coconut source)


    @_coconut_tco  #372 (line in Coconut source)
    def __fmap__(self,  #372 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> SpecM[_coconut_typevar_B_0]:  #373 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #372 (line in Coconut source)
            lambda x: SpecM.__pure__(func(x)))  #373 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], SpecM[_coconut_typevar_B_1]]) -> SpecM[_coconut_typevar_B_1]:  #376 (line in Coconut source)
        @_coconut_tco  #377 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #377 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #377 (line in Coconut source)
            _coconut_match_check_10 = False  #377 (line in Coconut source)
            if TYPE_CHECKING:  #377 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #377 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #377 (line in Coconut source)
                x = _coconut_sentinel  #377 (line in Coconut source)
                before = _coconut_sentinel  #377 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #377 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #377 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #377 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #377 (line in Coconut source)
            if _coconut_match_args_len == 1:  #377 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #377 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_57) == 2):  #377 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_57[0]  #377 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_57[1]  #377 (line in Coconut source)
                    if not _coconut_match_kwargs:  #377 (line in Coconut source)
                        _coconut_match_check_10 = True  #377 (line in Coconut source)
            if _coconut_match_check_10:  #377 (line in Coconut source)
                x = _coconut_match_set_name_x  #377 (line in Coconut source)
                before = _coconut_match_set_name_before  #377 (line in Coconut source)
            if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #377 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, before)) => (func(x) `asTypeOf` _none).runSpecM |> fmap$(def ((y, after)) => (y, before + after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #377 (line in Coconut source)
            if _coconut_match_check_10 is False:  #377 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, before)) => (func(x) `asTypeOf` _none).runSpecM |> fmap$(def ((y, after)) => (y, before + after))', _coconut_match_args, _coconut_match_kwargs)  #377 (line in Coconut source)
            if TYPE_CHECKING:  #377 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((y, before + after)) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #378 (line in Coconut source)
            else:  #377 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #377 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #377 (line in Coconut source)
                    _coconut_match_check_11 = False  #377 (line in Coconut source)
                    if TYPE_CHECKING:  #377 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #377 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_sentinel  #377 (line in Coconut source)
                        y = _coconut_sentinel  #377 (line in Coconut source)
                        after = _coconut_sentinel  #377 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #377 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #377 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #377 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #377 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #377 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_args[0]  #377 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_58) == 2):  #377 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_58[0]  #377 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut_match_temp_58[1]  #377 (line in Coconut source)
                            if not _coconut_match_kwargs:  #377 (line in Coconut source)
                                _coconut_match_check_11 = True  #377 (line in Coconut source)
                    if _coconut_match_check_11:  #377 (line in Coconut source)
                        y = _coconut_match_set_name_y  #377 (line in Coconut source)
                        after = _coconut_match_set_name_after  #377 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #377 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, before)) => (func(x) `asTypeOf` _none).runSpecM |> fmap$(def ((y, after)) => (y, before + after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #377 (line in Coconut source)
                    if _coconut_match_check_11 is False:  #377 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, before)) => (func(x) `asTypeOf` _none).runSpecM |> fmap$(def ((y, after)) => (y, before + after))', _coconut_match_args, _coconut_match_kwargs)  #377 (line in Coconut source)
                    return (y, before + after)  #378 (line in Coconut source)

            return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((y, before + after)) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), ((asTypeOf)(func(x), _none)).runSpecM)  #378 (line in Coconut source)

        return SpecM((bind)(self.runSpecM, (_coconut_lambda_0)))  #377 (line in Coconut source)


    @staticmethod  #381 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def __liftIO__(io: IO[T.Any]) -> SpecM[T.Any]:  #382 (line in Coconut source)
        return _coconut_tail_call_of(runIO)(io)  #382 (line in Coconut source)


    @_coconut_tco  #384 (line in Coconut source)
    def __mappend__(self, other: SpecM[_coconut_typevar_A_0]) -> SpecM[_coconut_typevar_A_0]:  #384 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda _: other)  #384 (line in Coconut source)


    @staticmethod  #386 (line in Coconut source)
    def __mempty__() -> SpecM[T.Any]:  #387 (line in Coconut source)
        return _none  #387 (line in Coconut source)


    def __repr__(self) -> str:  #389 (line in Coconut source)
        return "<Spec>"  #389 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runSpecM',))  #389 (line in Coconut source)

if TYPE_CHECKING:  #392 (line in Coconut source)
    Spec = _coconut.TypeAliasType("Spec", 'SpecM[T.Any]')  # type: _coconut.typing.TypeAlias  #392 (line in Coconut source)
else:  #392 (line in Coconut source)
    Spec = _coconut_type_alias('Spec', 'SpecM[T.Any]', _coconut.globals())  #392 (line in Coconut source)



_none: Spec = SpecM.__pure__(())  #395 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #395 (line in Coconut source)


def fromSpecList(forest: _coconut.typing.Iterable[Tree]) -> Spec:  #398 (line in Coconut source)
    """
    fromSpecList :: [SpecTree a] -> SpecWith a
    """  #401 (line in Coconut source)
    return SpecM(IO.__pure__(((), tuple(forest))))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSpecList)  #398 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #405 (line in Coconut source)

def runIO(action: IO[_coconut_typevar_A_1]) -> SpecM[_coconut_typevar_A_1]:  #405 (line in Coconut source)
    """
    runIO :: IO r -> SpecM a r
    -- runs an action while the spec is being built, before any of it runs
    """  #409 (line in Coconut source)
    return SpecM((fmap)(lambda x: (x, ()), action))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIO)  #405 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def _joined(specs: _coconut.typing.Iterable[Spec]) -> Spec:  #413 (line in Coconut source)
    """Several specs, one after another."""  #414 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(mapM_(ident, specs), _none)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #413 (line in Coconut source)


def mapSpecForest(func: _coconut.typing.Callable[[Forest], Forest], *specs: Spec) -> Spec:  #418 (line in Coconut source)
    """
    mapSpecForest :: ([SpecTree a] -> [SpecTree b]) -> SpecM a r -> SpecM b r
    """  #421 (line in Coconut source)
    if TYPE_CHECKING:  #422 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((x, func(forest))) for [x, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #422 (line in Coconut source)
    else:  #422 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #422 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #422 (line in Coconut source)
            _coconut_match_check_12 = False  #422 (line in Coconut source)
            if TYPE_CHECKING:  #422 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #422 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #422 (line in Coconut source)
                x = _coconut_sentinel  #422 (line in Coconut source)
                forest = _coconut_sentinel  #422 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #422 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #422 (line in Coconut source)
            if _coconut_match_args_len == 1:  #422 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #422 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 2):  #422 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_59[0]  #422 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_match_temp_59[1]  #422 (line in Coconut source)
                    if not _coconut_match_kwargs:  #422 (line in Coconut source)
                        _coconut_match_check_12 = True  #422 (line in Coconut source)
            if _coconut_match_check_12:  #422 (line in Coconut source)
                x = _coconut_match_set_name_x  #422 (line in Coconut source)
                forest = _coconut_match_set_name_forest  #422 (line in Coconut source)
            if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #422 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'SpecM(_joined(specs).runSpecM |> fmap$(def ((x, forest)) => (x, func(forest))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #422 (line in Coconut source)
            if _coconut_match_check_12 is False:  #422 (line in Coconut source)
                raise _coconut_FunctionMatchError('SpecM(_joined(specs).runSpecM |> fmap$(def ((x, forest)) => (x, func(forest))))', _coconut_match_args, _coconut_match_kwargs)  #422 (line in Coconut source)
            return (x, func(forest))  #422 (line in Coconut source)

    return SpecM((fmap)(((lambda _coconut_lambda_arg_0: ([((x, func(forest))) for [x, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2), _joined(specs).runSpecM))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSpecForest)  #418 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def mapSpecItem_(func: _coconut.typing.Callable[[Item], Item], *specs: Spec) -> Spec:  #425 (line in Coconut source)
    """
    mapSpecItem_ :: (Item a -> Item b) -> SpecWith a -> SpecWith b
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecForest)(lambda forest: tuple(map(_coconut_partial(_map_items, func), forest)), *specs)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSpecItem_)  #425 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def modifyParams(func: _coconut.typing.Callable[[Params], Params], *specs: Spec) -> Spec:  #432 (line in Coconut source)
    """
    modifyParams :: (Params -> Params) -> SpecWith a -> SpecWith a
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecItem_)(  #436 (line in Coconut source)
        lambda item: item._replace(  #437 (line in Coconut source)
            itemExample=lambda ps, hook: item.itemExample(func(ps), hook)),  #438 (line in Coconut source)
        *specs)  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyParams)  #432 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def describe(name: str, *specs: Spec) -> Spec:  #444 (line in Coconut source)
    """
    describe :: HasCallStack => String -> SpecWith a -> SpecWith a
    -- a group of examples: describe("reverse", it(...), it(...))
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecForest)(lambda forest: (Node(name or "(no description given)", forest),), *specs)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(describe)  #444 (line in Coconut source)


context = describe  #452 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def it(name: str, example: T.Any) -> Spec:  #455 (line in Coconut source)
    """
    it :: (HasCallStack, Example a) => String -> a -> SpecWith (Arg a)
    -- an example can be an expectation, a bool, a QuickCheck property, a
    --  list of examples, or a function that gives one of those (or just
    --  uses assert), whose argument (if it has one) comes from a hook, such
    --  as before
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(fromSpecList)([  #463 (line in Coconut source)
            Leaf(  #465 (line in Coconut source)
                Item(  #466 (line in Coconut source)
                    name,  #467 (line in Coconut source)
                    _call_site(),  #468 (line in Coconut source)
                    nothing,  #469 (line in Coconut source)
                    False,  #470 (line in Coconut source)
                    _coconut_base_compose(_coconut_partial(evaluateExample, example), (safeEvaluate, 0, False)))),])  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(it)  #455 (line in Coconut source)


specify = it  #478 (line in Coconut source)


def example(expectation: Expectation) -> Expectation:  #481 (line in Coconut source)
    """
    example :: Expectation -> Expectation
    -- does nothing (in Haskell, it settles the type of an example)
    """  #485 (line in Coconut source)
    return expectation  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(example)  #481 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def _pending_all(*specs: Spec) -> Spec:  #489 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecItem_)(lambda item: item._replace(itemExample=const(pending)), *specs)  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pending_all)  #489 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def xit(name: str, example: T.Any) -> Spec:  #493 (line in Coconut source)
    """
    xit :: (HasCallStack, Example a) => String -> a -> SpecWith (Arg a)
    -- it, but pending
    """  #497 (line in Coconut source)
    return _coconut_tail_call_of(_pending_all)(it(name, example))  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xit)  #493 (line in Coconut source)


xspecify = xit  #501 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def xdescribe(name: str, *specs: Spec) -> Spec:  #504 (line in Coconut source)
    """
    xdescribe :: HasCallStack => String -> SpecWith a -> SpecWith a
    -- describe, but with everything in it pending
    """  #508 (line in Coconut source)
    return _coconut_tail_call_of(_pending_all)(describe(name, *specs))  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xdescribe)  #504 (line in Coconut source)


xcontext = xdescribe  #512 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def focus(*specs: Spec) -> Spec:  #515 (line in Coconut source)
    """
    focus :: SpecWith a -> SpecWith a
    -- if anything is focused, then only what's focused runs
    """  #519 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecForest)(_focus_forest, *specs)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(focus)  #515 (line in Coconut source)


def _focus_forest(forest: Forest) -> Forest:  #523 (line in Coconut source)
    return forest if any((item.itemIsFocused for item in _items(forest))) else tuple(  #524 (line in Coconut source)
        (_map_items(lambda item: item._replace(itemIsFocused=True), tree) for tree in forest))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_focus_forest)  #523 (line in Coconut source)


fit = _coconut_base_compose(it, (focus, 0, False))  #529 (line in Coconut source)
fspecify = fit  #530 (line in Coconut source)
fdescribe = _coconut_base_compose(describe, (focus, 0, False))  #531 (line in Coconut source)
fcontext = fdescribe  #532 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def _set_parallel(value: bool, *specs: Spec) -> Spec:  #535 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecItem_)(  #536 (line in Coconut source)
        lambda item: item._replace(  #537 (line in Coconut source)
            itemIsParallelizable=(alt)(item.itemIsParallelizable, Just(value))),  #538 (line in Coconut source)
        *specs)  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_parallel)  #535 (line in Coconut source)


@_coconut_tco  #544 (line in Coconut source)
def parallel(*specs: Spec) -> Spec:  #544 (line in Coconut source)
    """
    parallel :: SpecWith a -> SpecWith a
    -- runs examples in threads (still showing them in order)
    """  #548 (line in Coconut source)
    return _coconut_tail_call_of(_set_parallel)(True, *specs)  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parallel)  #544 (line in Coconut source)


@_coconut_tco  #552 (line in Coconut source)
def sequential(*specs: Spec) -> Spec:  #552 (line in Coconut source)
    """
    sequential :: SpecWith a -> SpecWith a
    -- undoes a parallel around it
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(_set_parallel)(False, *specs)  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequential)  #552 (line in Coconut source)


__all__ = [  #560 (line in Coconut source)
    "NoReason",  #561 (line in Coconut source)
    "Reason",  #562 (line in Coconut source)
    "ExpectedButGot",  #563 (line in Coconut source)
    "Error",  #564 (line in Coconut source)
    "Success",  #565 (line in Coconut source)
    "Pending",  #566 (line in Coconut source)
    "Failure",  #567 (line in Coconut source)
    "Hook",  #568 (line in Coconut source)
    "Node",  #569 (line in Coconut source)
    "NodeWithCleanup",  #570 (line in Coconut source)
    "Leaf",  #571 (line in Coconut source)
    "SpecTree",  #572 (line in Coconut source)
    "Forest",  #573 (line in Coconut source)
    "Spec",  #574 (line in Coconut source)
    "evaluateExample",  #575 (line in Coconut source)
    "FailureReason",  #576 (line in Coconut source)
    "ResultStatus",  #577 (line in Coconut source)
    "Result",  #578 (line in Coconut source)
    "PendingException",  #579 (line in Coconut source)
    "pending",  #580 (line in Coconut source)
    "pendingWith",  #581 (line in Coconut source)
    "Params",  #582 (line in Coconut source)
    "safeEvaluate",  #583 (line in Coconut source)
    "formatException",  #584 (line in Coconut source)
    "Item",  #585 (line in Coconut source)
    "Tree",  #586 (line in Coconut source)
    "SpecM",  #587 (line in Coconut source)
    "fromSpecList",  #588 (line in Coconut source)
    "runIO",  #589 (line in Coconut source)
    "mapSpecForest",  #590 (line in Coconut source)
    "mapSpecItem_",  #591 (line in Coconut source)
    "modifyParams",  #592 (line in Coconut source)
    "describe",  #593 (line in Coconut source)
    "context",  #594 (line in Coconut source)
    "it",  #595 (line in Coconut source)
    "specify",  #596 (line in Coconut source)
    "example",  #597 (line in Coconut source)
    "xit",  #598 (line in Coconut source)
    "xspecify",  #599 (line in Coconut source)
    "xdescribe",  #600 (line in Coconut source)
    "xcontext",  #601 (line in Coconut source)
    "focus",  #602 (line in Coconut source)
    "fit",  #603 (line in Coconut source)
    "fspecify",  #604 (line in Coconut source)
    "fdescribe",  #605 (line in Coconut source)
    "fcontext",  #606 (line in Coconut source)
    "parallel",  #607 (line in Coconut source)
    "sequential"]  #608 (line in Coconut source)
