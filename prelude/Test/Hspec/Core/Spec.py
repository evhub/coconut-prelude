#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb8013339

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_FailureReason = _coconut.class_named(_coconut_py_str('FailureReason'))(_coconut_union_FailureReason)  #30 (line in Coconut source)
class NoReason(_coconut_union_FailureReason, _coconut.collections.namedtuple("NoReason", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class Reason(_coconut_union_FailureReason, _coconut.NamedTuple("Reason", [("message", 'str')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('message',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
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
class ExpectedButGot(_coconut_union_FailureReason, _coconut.NamedTuple("ExpectedButGot", [("preface", 'Maybe[str]'), ("expected", 'str'), ("actual", 'str')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('preface', 'expected', 'actual')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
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
class Error(_coconut_union_FailureReason, _coconut.NamedTuple("Error", [("info", 'Maybe[str]'), ("exception", 'BaseException')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('info', 'exception')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_ResultStatus = _coconut.class_named(_coconut_py_str('ResultStatus'))(_coconut_union_ResultStatus)  #40 (line in Coconut source)
class Success(_coconut_union_ResultStatus, _coconut.collections.namedtuple("Success", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class Pending(_coconut_union_ResultStatus, _coconut.NamedTuple("Pending", [("location", 'Maybe[SrcLoc]'), ("reason", 'Maybe[str]')]), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('location', 'reason')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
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
class Failure(_coconut_union_ResultStatus, _coconut.NamedTuple("Failure", [("location", 'Maybe[SrcLoc]'), ("reason", 'FailureReason')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('location', 'reason')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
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

class Result(_coconut.NamedTuple("Result", [("resultInfo", 'str'), ("resultStatus", 'ResultStatus')])):  #49 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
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


class Params(_coconut.NamedTuple("Params", [("paramsQuickCheckArgs", '_QC.Args')])):  #83 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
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
        _coconut_case_func_1 = func  #101 (line in Coconut source)
        _coconut_case_arg_0 = arg  #101 (line in Coconut source)
        if not _accepts(_coconut_case_func_1, _coconut_case_arg_0) and _accepts(_coconut_case_func_1):  #101 (line in Coconut source)
            return _coconut_case_func_1()  #101 (line in Coconut source)
        return func(arg)  #102 (line in Coconut source)


else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('0 func, arg', {"func": 'T.Any', "arg": 'T.Any', "return": 'T.Any'})  #97 (line in Coconut source)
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
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, () if _accepts(func))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)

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
            raise _coconut_FunctionMatchError('case def _apply', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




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
            raise _coconut_FunctionMatchError('case def _quickcheck_status', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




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
            raise _coconut_FunctionMatchError('case def _property_failure', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)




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
            msg = _coconut.data_fields_tuple(_coconut.fields_of(_HUnit.Reason)(reason))[0]  #138 (line in Coconut source)
            return Reason(preface + "\n" + msg)  #138 (line in Coconut source)
        if _coconut.isinstance(reason, _HUnit.ExpectedButGot):  #139 (line in Coconut source)
            more = _coconut.data_fields_tuple(_coconut.fields_of(_HUnit.ExpectedButGot)(reason))[0]  #139 (line in Coconut source)
            expected = _coconut.data_fields_tuple(_coconut.fields_of(_HUnit.ExpectedButGot)(reason))[1]  #139 (line in Coconut source)
            actual = _coconut.data_fields_tuple(_coconut.fields_of(_HUnit.ExpectedButGot)(reason))[2]  #139 (line in Coconut source)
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
            raise _coconut_FunctionMatchError('case def _with_preface', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)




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
        if _coconut.bool():  #190 (line in Coconut source)
            m = _coconut_sentinel  #186 (line in Coconut source)
            return (bind)(method(m, "__evaluateExample__")(arg), _coconut_partial(_outcome, params, arg))  #190 (line in Coconut source)
        if _coconut.isinstance(example, list):  #193 (line in Coconut source)
            xs = _coconut_sentinel  #193 (line in Coconut source)
            return _all_of(params, arg, xs)  #193 (line in Coconut source)
        func = _coconut_sentinel  #194 (line in Coconut source)
        _coconut_case_arg_1 = arg  #194 (line in Coconut source)
        if callable(func):  #194 (line in Coconut source)
            return ((bind)(IO(lambda: _apply(func, _coconut_case_arg_1)), _coconut_partial(_outcome, params, _coconut_case_arg_1)))  #195 (line in Coconut source)
        return IO.__pure__(_success)  #197 (line in Coconut source)


else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('3 params, arg, example', {"params": 'Params', "arg": 'T.Any', "example": 'T.Any', "return": 'IO[Result]'})  #165 (line in Coconut source)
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

                return _coconut_tail_call_of((bind))(method(m, "__evaluateExample__")(arg), _coconut_partial(_outcome, params, arg))  #190 (line in Coconut source)

        if not _coconut_match_check_4:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("params")  #193 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #193 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #193 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_26  #193 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_27  #193 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, list):  #193 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_28  #193 (line in Coconut source)
                    if not _coconut_match_kwargs:  #193 (line in Coconut source)
                        _coconut_match_check_4 = True  #193 (line in Coconut source)
            if _coconut_match_check_4:  #193 (line in Coconut source)
                params = _coconut_match_set_name_params  #193 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #193 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #193 (line in Coconut source)

                return _coconut_tail_call_of(_all_of)(params, arg, xs)  #193 (line in Coconut source)

        if not _coconut_match_check_4:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #194 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("params")  #194 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #194 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #194 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_29  #194 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_30  #194 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_31  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_4 = True  #194 (line in Coconut source)
            if _coconut_match_check_4:  #194 (line in Coconut source)
                params = _coconut_match_set_name_params  #194 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #194 (line in Coconut source)
                func = _coconut_match_set_name_func  #194 (line in Coconut source)
                if callable(func):  #194 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(IO(lambda: _apply(func, arg)), _coconut_partial(_outcome, params, arg))  #195 (line in Coconut source)
                else:  #194 (line in Coconut source)
                    _coconut_match_check_4 = False  #194 (line in Coconut source)

        if not _coconut_match_check_4:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 3:  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_4 = True  #197 (line in Coconut source)
            if _coconut_match_check_4:  #197 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(_success)  #197 (line in Coconut source)



        if _coconut_match_check_4 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outcome', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




@_coconut_tco  #200 (line in Coconut source)
def _all_of(params: Params, arg: T.Any, examples: T.List[T.Any]) -> IO[Result]:  #200 (line in Coconut source)
    if not examples:  #201 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(_success)  #201 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_outcome(params, arg, examples[0]),  #201 (line in Coconut source)
        (lambda result: _all_of(  #202 (line in Coconut source)
            params, arg, examples[1:]  #203 (line in Coconut source)
        ) if (isinstance)(result.resultStatus, Success) else pure(result)))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #200 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _hooked_property(hook: Hook, prop: _QC.Property) -> _QC.Property:  #208 (line in Coconut source)
    return _coconut_tail_call_of(_QC.Property)(lambda n, r: _hooked_rose(hook, lambda: prop.rose(n, r)))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hooked_property)  #208 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def _hooked_rose(hook: Hook, test: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #212 (line in Coconut source)
    """The outcome of a test that runs inside of a hook, as do those that it shrinks to."""  #213 (line in Coconut source)
    done: IORef[T.Any] = unIO(newIORef(None))  #214 (line in Coconut source)
    # (a hook that fails makes the test fail)
    ran = safe_call(lambda: unIO(hook(lambda _: (bind)(IO(test), _coconut_partial(writeIORef, done)))))  #216 (line in Coconut source)
    rose = unIO(readIORef(done))  #217 (line in Coconut source)
    if ran.error is not None:  #219 (line in Coconut source)
        return _coconut_tail_call_of(_QC._Rose)(_QC._Outcome(False, error=ran.error))  #219 (line in Coconut source)
    if rose is None:  #220 (line in Coconut source)
        return rose  #220 (line in Coconut source)
    return _coconut_tail_call_of(rose._replace)(  #221 (line in Coconut source)
            children=lambda: unfold(_coconut_partial(_next_rose, hook), iter(rose.children())))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hooked_rose)  #212 (line in Coconut source)


def _next_rose(hook: Hook, roses: T.Iterator[T.Any]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Iterator[T.Any]])]:  #227 (line in Coconut source)
    _coconut_where_rose_0 = _hooked_rose(hook, lambda: next(roses, None))  #229 (line in Coconut source)


    return (_coconut_where_rose_0, roses) if _coconut_where_rose_0 is not None else None  #228 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_rose)  #227 (line in Coconut source)


@do  #232 (line in Coconut source)
async def evaluateExample(example: T.Any, params: Params, hook: Hook) -> IO[Result]:  #233 (line in Coconut source)
    """
    evaluateExample :: Example e => e -> Params -> (ActionWith (Arg e) -> IO ()) -> ProgressCallback -> IO Result
    -- runs an example inside of its hooks
    -- if example is a QuickCheck property, the hooks run around each test of
    --  it; if it's a function that gives one, they run once around them all
    """  #239 (line in Coconut source)
    if (isinstance)(example, _QC.Property):  #240 (line in Coconut source)
        return _outcome(params, (), _hooked_property(hook, example))  #241 (line in Coconut source)
    ref = await newIORef(_success)  #242 (line in Coconut source)
    await hook(lambda arg: (bind)(_outcome(params, arg, example), _coconut_partial(writeIORef, ref)))  #243 (line in Coconut source)
    return readIORef(ref)  #244 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluateExample)  #232 (line in Coconut source)


if TYPE_CHECKING:  #247 (line in Coconut source)
    def _exception_status(exc: BaseException) -> ResultStatus:  #247 (line in Coconut source)
        """What an exception from an example says about it."""  #247 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(PendingException, _coconut.typing.cast(PendingException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #250 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_6):  #250 (line in Coconut source)
            _coconut_case_exc_2 = exc  #250 (line in Coconut source)
            return Pending(_coconut_case_exc_2.location, _coconut_case_exc_2.reason)  #250 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(HUnitFailure, _coconut.typing.cast(HUnitFailure, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #251 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_7):  #251 (line in Coconut source)
            _coconut_case_exc_3 = exc  #251 (line in Coconut source)
            return Failure(  #251 (line in Coconut source)
                _coconut_case_exc_3.location, _hunit_reason(_coconut_case_exc_3.reason))  #252 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(AssertionError, _coconut.typing.cast(AssertionError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #254 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_8):  #254 (line in Coconut source)
            _coconut_case_exc_4 = exc  #254 (line in Coconut source)
            return Failure(  #254 (line in Coconut source)
                _raised_at(_coconut_case_exc_4), Reason(str(_coconut_case_exc_4) or "assertion failed"))  #255 (line in Coconut source)
        return Failure(nothing, Error(nothing, exc))  #257 (line in Coconut source)


else:  #247 (line in Coconut source)
    @_coconut_match_params('0 exc', {"exc": 'BaseException', "return": 'ResultStatus'})  #247 (line in Coconut source)
    def _exception_status(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #247 (line in Coconut source)
        """What an exception from an example says about it."""  #247 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #247 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #247 (line in Coconut source)
        if not _coconut_match_check_5:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #250 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, PendingException):  #250 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_32  #250 (line in Coconut source)
                    if not _coconut_match_kwargs:  #250 (line in Coconut source)
                        _coconut_match_check_5 = True  #250 (line in Coconut source)
            if _coconut_match_check_5:  #250 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #250 (line in Coconut source)

                return Pending(exc.location, exc.reason)  #250 (line in Coconut source)

        if not _coconut_match_check_5:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #251 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_33, HUnitFailure):  #251 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_33  #251 (line in Coconut source)
                    if not _coconut_match_kwargs:  #251 (line in Coconut source)
                        _coconut_match_check_5 = True  #251 (line in Coconut source)
            if _coconut_match_check_5:  #251 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #251 (line in Coconut source)

                return Failure(  #251 (line in Coconut source)
                    exc.location, _hunit_reason(exc.reason))  #252 (line in Coconut source)

        if not _coconut_match_check_5:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #254 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #254 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, AssertionError):  #254 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_34  #254 (line in Coconut source)
                    if not _coconut_match_kwargs:  #254 (line in Coconut source)
                        _coconut_match_check_5 = True  #254 (line in Coconut source)
            if _coconut_match_check_5:  #254 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #254 (line in Coconut source)

                return Failure(  #254 (line in Coconut source)
                    _raised_at(exc), Reason(str(exc) or "assertion failed"))  #255 (line in Coconut source)

        if not _coconut_match_check_5:  #257 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #257 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #257 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #257 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_35  #257 (line in Coconut source)
                if not _coconut_match_kwargs:  #257 (line in Coconut source)
                    _coconut_match_check_5 = True  #257 (line in Coconut source)
            if _coconut_match_check_5:  #257 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #257 (line in Coconut source)

                return Failure(nothing, Error(nothing, exc))  #257 (line in Coconut source)



        if _coconut_match_check_5 is False:  #247 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exception_status', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)




if TYPE_CHECKING:  #260 (line in Coconut source)
    def _hunit_reason(reason: _HUnit.FailureReason) -> FailureReason:  #260 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #260 (line in Coconut source)
            if _coconut.isinstance(reason, _coconut.unhandled_data_type(_HUnit.Reason, 1)[0] or _HUnit.Reason) or _coconut.isinstance(reason, _coconut.unhandled_data_type(_HUnit.ExpectedButGot, 3)[0] or _HUnit.ExpectedButGot):  #260 (line in Coconut source)
                pass  #260 (line in Coconut source)
            else:  #260 (line in Coconut source)
                _coconut.match_must_be_total(reason)  #260 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _HUnit.Reason, '_HUnit.Reason', 1)  # type: _coconut_matched_fields  #262 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _HUnit.ExpectedButGot, '_HUnit.ExpectedButGot', 3)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        if _coconut.isinstance(reason, _HUnit.Reason):  #262 (line in Coconut source)
            msg = _coconut.data_fields_tuple(_coconut.fields_of(_HUnit.Reason)(reason))[0]  #262 (line in Coconut source)
            return Reason(msg)  #262 (line in Coconut source)
        if _coconut.isinstance(reason, _HUnit.ExpectedButGot):  #264 (line in Coconut source)
            preface = _coconut.data_fields_tuple(_coconut.fields_of(_HUnit.ExpectedButGot)(reason))[0]  #264 (line in Coconut source)
            expected = _coconut.data_fields_tuple(_coconut.fields_of(_HUnit.ExpectedButGot)(reason))[1]  #264 (line in Coconut source)
            actual = _coconut.data_fields_tuple(_coconut.fields_of(_HUnit.ExpectedButGot)(reason))[2]  #264 (line in Coconut source)
            return ExpectedButGot(preface, expected, actual)  #264 (line in Coconut source)


        raise _coconut.NotImplementedError  #260 (line in Coconut source)
else:  #260 (line in Coconut source)
    @_coconut_match_params('1 reason', {"reason": '_HUnit.FailureReason', "return": 'FailureReason'})  #260 (line in Coconut source)
    def _hunit_reason(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #260 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #260 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
        if not _coconut_match_check_6:  #262 (line in Coconut source)
            if _coconut_match_args_len == 1:  #262 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #262 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, _HUnit.Reason):  #262 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, _HUnit.Reason, '_HUnit.Reason', 1)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #262 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_37[0]  #262 (line in Coconut source)
                        if not _coconut_match_kwargs:  #262 (line in Coconut source)
                            _coconut_match_check_6 = True  #262 (line in Coconut source)
            if _coconut_match_check_6:  #262 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #262 (line in Coconut source)

                return Reason(msg)  #262 (line in Coconut source)

        if not _coconut_match_check_6:  #263 (line in Coconut source)
            if _coconut_match_args_len == 1:  #263 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #263 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, _HUnit.ExpectedButGot):  #263 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, _HUnit.ExpectedButGot, '_HUnit.ExpectedButGot', 3)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #263 (line in Coconut source)
                        _coconut_match_set_name_preface = _coconut_match_temp_39[0]  #263 (line in Coconut source)
                        _coconut_match_set_name_expected = _coconut_match_temp_39[1]  #263 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_39[2]  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_6 = True  #263 (line in Coconut source)
            if _coconut_match_check_6:  #263 (line in Coconut source)
                preface = _coconut_match_set_name_preface  #263 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #263 (line in Coconut source)
                actual = _coconut_match_set_name_actual  #263 (line in Coconut source)

                return ExpectedButGot(preface, expected, actual)  #265 (line in Coconut source)



        if _coconut_match_check_6 is False:  #260 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hunit_reason', _coconut_match_args, _coconut_match_kwargs)  #260 (line in Coconut source)




@_coconut_tco  #268 (line in Coconut source)
def _raised_at(exc: BaseException) -> Maybe[SrcLoc]:  #268 (line in Coconut source)
    """Where exc was raised."""  #269 (line in Coconut source)
    tracebacks = unfold(  #270 (line in Coconut source)
        lambda tb: (tb, tb.tb_next) if tb is not None else None, exc.__traceback__)  #271 (line in Coconut source)
    frames = [  #273 (line in Coconut source)
        (tb.tb_frame, tb.tb_lineno) for tb in tracebacks if not _is_runtime(tb.tb_frame)]  #274 (line in Coconut source)
    if frames:  #276 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_location(*frames[-1]))  #276 (line in Coconut source)
    return nothing  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raised_at)  #268 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def safeEvaluate(action: IO[Result]) -> IO[Result]:  #279 (line in Coconut source)
    """
    safeEvaluate :: IO Result -> IO Result
    -- turns exceptions into failures, or into pending examples
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda result: (  #284 (line in Coconut source)
        Result("", _exception_status(result.x)) if (isinstance)(result, Left) else result.x),  #285 (line in Coconut source)
        try_(action, Exception))  #284 (line in Coconut source)


# Trees of items:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeEvaluate)  #279 (line in Coconut source)


class Item(_coconut.NamedTuple("Item", [("itemRequirement", 'str'), ("itemLocation", 'Maybe[SrcLoc]'), ("itemIsParallelizable", 'Maybe[bool]'), ("itemIsFocused", 'bool'), ("itemExample", '_coconut.typing.Callable[[Params, Hook], IO[Result]]')])):  #292 (line in Coconut source)
    """
    data Item a = Item {itemRequirement :: String, itemLocation :: Maybe Location, itemIsParallelizable :: Maybe Bool, itemIsFocused :: Bool, itemExample :: ...}
    """  #301 (line in Coconut source)


    __slots__ = ()  #292 (line in Coconut source)
    _coconut_is_data = True  #292 (line in Coconut source)
    __match_args__ = ('itemRequirement', 'itemLocation', 'itemIsParallelizable', 'itemIsFocused', 'itemExample')  #292 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #292 (line in Coconut source)
    def __eq__(self, other):  #292 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #292 (line in Coconut source)
    def __hash__(self):  #292 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #292 (line in Coconut source)
    if not TYPE_CHECKING:  #292 (line in Coconut source)
        itemRequirement: str  #292 (line in Coconut source)
        itemLocation: Maybe[SrcLoc]  #292 (line in Coconut source)
        itemIsParallelizable: Maybe[bool]  #292 (line in Coconut source)
        itemIsFocused: bool  #292 (line in Coconut source)
        itemExample: _coconut.typing.Callable[[Params, Hook], IO[Result]]  #292 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #292 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #292 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #292 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #292 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #292 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (itemRequirement, itemLocation, itemIsParallelizable, itemIsFocused, itemExample,) = _coconut.data_field_getters(5)  #292 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #292 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('itemRequirement', 'itemLocation', 'itemIsParallelizable', 'itemIsFocused', 'itemExample'))  #292 (line in Coconut source)

class _coconut_union_Tree(_coconut.union_base):  #304 (line in Coconut source)
    """
    data Tree c a = Node String [Tree c a] | NodeWithCleanup (Maybe (String, Location)) c [Tree c a] | Leaf a
    """  #307 (line in Coconut source)
    __slots__ = ()  #304 (line in Coconut source)
    if TYPE_CHECKING:  #304 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Node], _coconut.typing.Type[NodeWithCleanup], _coconut.typing.Type[Leaf]], ...]]'  #304 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tree]]'  #304 (line in Coconut source)
    else:  #304 (line in Coconut source)
        _coconut_union_variants = ('Node', 'NodeWithCleanup', 'Leaf')  #304 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Tree = _coconut.class_named(_coconut_py_str('Tree'))(_coconut_union_Tree)  #304 (line in Coconut source)
class Node(_coconut_union_Tree, _coconut.NamedTuple("Node", [("label", 'str'), ("children", 'T.Tuple[Tree, ...]')]), _coconut.union_variant):  #308 (line in Coconut source)
    __slots__ = ()  #308 (line in Coconut source)
    _coconut_is_data = True  #308 (line in Coconut source)
    __match_args__ = ('label', 'children')  #308 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #308 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #308 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #308 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #308 (line in Coconut source)
    def __eq__(self, other):  #308 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #308 (line in Coconut source)
    def __hash__(self):  #308 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #308 (line in Coconut source)
    if not TYPE_CHECKING:  #308 (line in Coconut source)
        label: str  #308 (line in Coconut source)
        children: T.Tuple[Tree, ...]  #308 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #308 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #308 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #308 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #308 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #308 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, children,) = _coconut.data_field_getters(2)  #308 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #308 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'children'))  #308 (line in Coconut source)
class NodeWithCleanup(_coconut_union_Tree, _coconut.NamedTuple("NodeWithCleanup", [("cleanup", 'IO[T.Any]'), ("children", 'T.Tuple[Tree, ...]')]), _coconut.union_variant):  #309 (line in Coconut source)
    __slots__ = ()  #309 (line in Coconut source)
    _coconut_is_data = True  #309 (line in Coconut source)
    __match_args__ = ('cleanup', 'children')  #309 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #309 (line in Coconut source)
    def __eq__(self, other):  #309 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #309 (line in Coconut source)
    def __hash__(self):  #309 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #309 (line in Coconut source)
    if not TYPE_CHECKING:  #309 (line in Coconut source)
        cleanup: IO[T.Any]  #309 (line in Coconut source)
        children: T.Tuple[Tree, ...]  #309 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #309 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #309 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #309 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #309 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #309 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cleanup, children,) = _coconut.data_field_getters(2)  #309 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #309 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cleanup', 'children'))  #309 (line in Coconut source)
class Leaf(_coconut_union_Tree, _coconut.NamedTuple("Leaf", [("item", 'Item')]), _coconut.union_variant):  #310 (line in Coconut source)
    __slots__ = ()  #310 (line in Coconut source)
    _coconut_is_data = True  #310 (line in Coconut source)
    __match_args__ = ('item',)  #310 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #310 (line in Coconut source)
    def __eq__(self, other):  #310 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #310 (line in Coconut source)
    def __hash__(self):  #310 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #310 (line in Coconut source)
    if not TYPE_CHECKING:  #310 (line in Coconut source)
        item: Item  #310 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #310 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #310 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #310 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #310 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #310 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (item,) = _coconut.data_field_getters(1)  #310 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #310 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('item',))  #310 (line in Coconut source)


if TYPE_CHECKING:  #304 (line in Coconut source)
    Tree = Node | NodeWithCleanup | Leaf  #304 (line in Coconut source)
else:  #304 (line in Coconut source)
    _coconut_union_Tree.__union_variants__ = (Node, NodeWithCleanup, Leaf)  #304 (line in Coconut source)
    _coconut_union_Tree.__union__ = _coconut_union_Tree  #304 (line in Coconut source)
    Tree = _coconut_union_Tree  #304 (line in Coconut source)

if TYPE_CHECKING:  #313 (line in Coconut source)
    SpecTree = _coconut.TypeAliasType("SpecTree", 'Tree')  # type: _coconut.typing.TypeAlias  #313 (line in Coconut source)
else:  #313 (line in Coconut source)
    SpecTree = _coconut_type_alias('SpecTree', 'Tree', _coconut.globals())  #313 (line in Coconut source)

if TYPE_CHECKING:  #314 (line in Coconut source)
    Forest = _coconut.TypeAliasType("Forest", 'T.Tuple[Tree, ...]')  # type: _coconut.typing.TypeAlias  #314 (line in Coconut source)
else:  #314 (line in Coconut source)
    Forest = _coconut_type_alias('Forest', 'T.Tuple[Tree, ...]', _coconut.globals())  #314 (line in Coconut source)



if TYPE_CHECKING:  #317 (line in Coconut source)
    def _map_items(func: _coconut.typing.Callable[[Item], Item], tree: Tree) -> Tree:  #317 (line in Coconut source)
        """Changes every item of a tree."""  #317 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #317 (line in Coconut source)
            if _coconut.isinstance(tree, Node) or _coconut.isinstance(tree, NodeWithCleanup) or _coconut.isinstance(tree, Leaf):  #317 (line in Coconut source)
                pass  #317 (line in Coconut source)
            else:  #317 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #317 (line in Coconut source)
        if _coconut.isinstance(tree, Node):  #320 (line in Coconut source)
            name = tree.label  #320 (line in Coconut source)
            _coconut_case_children_0 = tree.children  #320 (line in Coconut source)
            return Node(  #320 (line in Coconut source)
                name, tuple(map(_coconut_partial(_map_items, func), _coconut_case_children_0)))  #321 (line in Coconut source)
        if _coconut.isinstance(tree, NodeWithCleanup):  #323 (line in Coconut source)
            cleanup = tree.cleanup  #323 (line in Coconut source)
            _coconut_case_children_1 = tree.children  #323 (line in Coconut source)
            return NodeWithCleanup(  #323 (line in Coconut source)
                cleanup, tuple(map(_coconut_partial(_map_items, func), _coconut_case_children_1)))  #324 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #326 (line in Coconut source)
            item = tree.item  #326 (line in Coconut source)
            return Leaf(func(item))  #326 (line in Coconut source)


        raise _coconut.NotImplementedError  #317 (line in Coconut source)
else:  #317 (line in Coconut source)
    @_coconut_match_params('2 func, tree', {"func": '_coconut.typing.Callable[[Item], Item]', "tree": 'Tree', "return": 'Tree'})  #317 (line in Coconut source)
    def _map_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #317 (line in Coconut source)
        """Changes every item of a tree."""  #317 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #317 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #317 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #317 (line in Coconut source)
        if not _coconut_match_check_7:  #320 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #320 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #320 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #320 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Node):  #320 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Node and _coconut.len(_coconut_match_temp_40) == 2 else _coconut_match_data_fields(_coconut_match_temp_40, Node, 'Node', 2)  #320 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #320 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_41[0]  #320 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_41[1]  #320 (line in Coconut source)
                        if not _coconut_match_kwargs:  #320 (line in Coconut source)
                            _coconut_match_check_7 = True  #320 (line in Coconut source)
            if _coconut_match_check_7:  #320 (line in Coconut source)
                func = _coconut_match_set_name_func  #320 (line in Coconut source)
                name = _coconut_match_set_name_name  #320 (line in Coconut source)
                children = _coconut_match_set_name_children  #320 (line in Coconut source)

                return Node(  #320 (line in Coconut source)
                    name, tuple(map(_coconut_partial(_map_items, func), children)))  #321 (line in Coconut source)

        if not _coconut_match_check_7:  #323 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #323 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #323 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #323 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, NodeWithCleanup):  #323 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is NodeWithCleanup and _coconut.len(_coconut_match_temp_42) == 2 else _coconut_match_data_fields(_coconut_match_temp_42, NodeWithCleanup, 'NodeWithCleanup', 2)  #323 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #323 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_43[0]  #323 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_43[1]  #323 (line in Coconut source)
                        if not _coconut_match_kwargs:  #323 (line in Coconut source)
                            _coconut_match_check_7 = True  #323 (line in Coconut source)
            if _coconut_match_check_7:  #323 (line in Coconut source)
                func = _coconut_match_set_name_func  #323 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #323 (line in Coconut source)
                children = _coconut_match_set_name_children  #323 (line in Coconut source)

                return NodeWithCleanup(  #323 (line in Coconut source)
                    cleanup, tuple(map(_coconut_partial(_map_items, func), children)))  #324 (line in Coconut source)

        if not _coconut_match_check_7:  #326 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #326 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #326 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #326 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Leaf):  #326 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is Leaf and _coconut.len(_coconut_match_temp_44) == 1 else _coconut_match_data_fields(_coconut_match_temp_44, Leaf, 'Leaf', 1)  #326 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #326 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_45[0]  #326 (line in Coconut source)
                        if not _coconut_match_kwargs:  #326 (line in Coconut source)
                            _coconut_match_check_7 = True  #326 (line in Coconut source)
            if _coconut_match_check_7:  #326 (line in Coconut source)
                func = _coconut_match_set_name_func  #326 (line in Coconut source)
                item = _coconut_match_set_name_item  #326 (line in Coconut source)

                return Leaf(func(item))  #326 (line in Coconut source)



        if _coconut_match_check_7 is False:  #317 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_items', _coconut_match_args, _coconut_match_kwargs)  #317 (line in Coconut source)




if TYPE_CHECKING:  #329 (line in Coconut source)
    def _filter_tree(pred: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Tuple[str, ...], str]), Item], bool], groups: T.Tuple[str, ...], tree: Tree) -> Forest:  #329 (line in Coconut source)
        """
    The items that pred holds for (given their path), without the groups that
    are left empty.
    """  #329 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #329 (line in Coconut source)
            if _coconut.isinstance(tree, Node) or _coconut.isinstance(tree, NodeWithCleanup) or _coconut.isinstance(tree, Leaf):  #329 (line in Coconut source)
                pass  #329 (line in Coconut source)
            else:  #329 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #329 (line in Coconut source)
        if _coconut.isinstance(tree, Node):  #339 (line in Coconut source)
            name = tree.label  #339 (line in Coconut source)
            _coconut_case_children_2 = tree.children  #339 (line in Coconut source)
            _coconut_where_kept_0 = _filter_forest(pred, groups + (name,), _coconut_case_children_2)  #340 (line in Coconut source)
            return (Node(name, _coconut_where_kept_0),) if _coconut_where_kept_0 else ()  #339 (line in Coconut source)

        if _coconut.isinstance(tree, NodeWithCleanup):  #341 (line in Coconut source)
            cleanup = tree.cleanup  #341 (line in Coconut source)
            _coconut_case_children_3 = tree.children  #341 (line in Coconut source)
            _coconut_where_kept_1 = _filter_forest(pred, groups, _coconut_case_children_3)  #344 (line in Coconut source)
            return ((NodeWithCleanup(cleanup, _coconut_where_kept_1),) if _coconut_where_kept_1 else ())  #341 (line in Coconut source)

        if _coconut.isinstance(tree, Leaf):  #345 (line in Coconut source)
            _coconut_case_tree_0 = tree  #346 (line in Coconut source)
            item = tree.item  #346 (line in Coconut source)
            return ((_coconut_case_tree_0,) if pred((groups, item.itemRequirement), item) else ())  #346 (line in Coconut source)


        raise _coconut.NotImplementedError  #329 (line in Coconut source)
else:  #329 (line in Coconut source)
    @_coconut_match_params('0 pred, groups, tree', {"pred": '_coconut.typing.Callable[[(_coconut.typing.Tuple[T.Tuple[str, ...], str]), Item], bool]', "groups": 'T.Tuple[str, ...]', "tree": 'Tree', "return": 'Forest'})  #329 (line in Coconut source)
    def _filter_tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #329 (line in Coconut source)
        """
    The items that pred holds for (given their path), without the groups that
    are left empty.
    """  #329 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #329 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #329 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #329 (line in Coconut source)
        if not _coconut_match_check_8:  #339 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pred" not in _coconut_match_kwargs) and ("groups" not in _coconut_match_kwargs):  #339 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #339 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[1]  #339 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2]  #339 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Node):  #339 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is Node and _coconut.len(_coconut_match_temp_46) == 2 else _coconut_match_data_fields(_coconut_match_temp_46, Node, 'Node', 2)  #339 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #339 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_47[0]  #339 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_47[1]  #339 (line in Coconut source)
                        if not _coconut_match_kwargs:  #339 (line in Coconut source)
                            _coconut_match_check_8 = True  #339 (line in Coconut source)
            if _coconut_match_check_8:  #339 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #339 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #339 (line in Coconut source)
                name = _coconut_match_set_name_name  #339 (line in Coconut source)
                children = _coconut_match_set_name_children  #339 (line in Coconut source)

                _coconut_where_kept_0 = _filter_forest(pred, groups + (name,), children)  #340 (line in Coconut source)
                return (Node(name, _coconut_where_kept_0),) if _coconut_where_kept_0 else ()  #339 (line in Coconut source)


        if not _coconut_match_check_8:  #341 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pred" not in _coconut_match_kwargs) and ("groups" not in _coconut_match_kwargs):  #341 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #341 (line in Coconut source)
                _coconut_match_set_name_groups = _coconut_match_args[1]  #341 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2]  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, NodeWithCleanup):  #341 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is NodeWithCleanup and _coconut.len(_coconut_match_temp_48) == 2 else _coconut_match_data_fields(_coconut_match_temp_48, NodeWithCleanup, 'NodeWithCleanup', 2)  #341 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #341 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_49[0]  #341 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_49[1]  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_8 = True  #341 (line in Coconut source)
            if _coconut_match_check_8:  #341 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #341 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #341 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #341 (line in Coconut source)
                children = _coconut_match_set_name_children  #341 (line in Coconut source)

                _coconut_where_kept_1 = _filter_forest(pred, groups, children)  #344 (line in Coconut source)
                return ((NodeWithCleanup(cleanup, _coconut_where_kept_1),) if _coconut_where_kept_1 else ())  #341 (line in Coconut source)


        if not _coconut_match_check_8:  #345 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("groups" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tree" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #345 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("groups")  #345 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tree")  #345 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Leaf):  #345 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_50  #345 (line in Coconut source)
                    _coconut_match_set_name_groups = _coconut_match_temp_51  #345 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_temp_52  #345 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is Leaf and _coconut.len(_coconut_match_temp_52) == 1 else _coconut_match_data_fields(_coconut_match_temp_52, Leaf, 'Leaf', 1)  #345 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #345 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_53[0]  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_8 = True  #345 (line in Coconut source)
            if _coconut_match_check_8:  #345 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #345 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #345 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #345 (line in Coconut source)
                item = _coconut_match_set_name_item  #345 (line in Coconut source)

                return ((tree,) if pred((groups, item.itemRequirement), item) else ())  #346 (line in Coconut source)



        if _coconut_match_check_8 is False:  #329 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _filter_tree', _coconut_match_args, _coconut_match_kwargs)  #329 (line in Coconut source)




def _filter_forest(  #350 (line in Coconut source)
    pred: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Tuple[str, ...], str]), Item], bool],  #351 (line in Coconut source)
    groups: T.Tuple[str, ...],  #352 (line in Coconut source)
    forest: Forest  #353 (line in Coconut source)
    ) -> Forest:  #354 (line in Coconut source)
    return tuple((kept for tree in forest for kept in _filter_tree(pred, groups, tree)))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filter_forest)  #350 (line in Coconut source)


def _items(forest: Forest) -> T.List[Item]:  #358 (line in Coconut source)
    return [item for tree in forest for item in _tree_items(tree)]  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #358 (line in Coconut source)


if TYPE_CHECKING:  #363 (line in Coconut source)
    @_coconut_tco  #363 (line in Coconut source)
    def _tree_items(tree: Tree) -> T.List[Item]:  #363 (line in Coconut source)

        if _coconut.isinstance(tree, Leaf):  #365 (line in Coconut source)
            item = tree.item  #365 (line in Coconut source)
            return [item,]  #365 (line in Coconut source)
        return _items(tree.children)  # type: ignore  #366 (line in Coconut source)


# Specs:


else:  #363 (line in Coconut source)
    @_coconut_tco  #363 (line in Coconut source)
    @_coconut_match_params('0 tree', {"tree": 'Tree', "return": 'T.List[Item]'})  #363 (line in Coconut source)
    def _tree_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #363 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #363 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #363 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #363 (line in Coconut source)
        if not _coconut_match_check_9:  #365 (line in Coconut source)
            if _coconut_match_args_len == 1:  #365 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #365 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Leaf):  #365 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is Leaf and _coconut.len(_coconut_match_temp_54) == 1 else _coconut_match_data_fields(_coconut_match_temp_54, Leaf, 'Leaf', 1)  #365 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #365 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_55[0]  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_9 = True  #365 (line in Coconut source)
            if _coconut_match_check_9:  #365 (line in Coconut source)
                item = _coconut_match_set_name_item  #365 (line in Coconut source)

                return [item,]  #365 (line in Coconut source)

        if not _coconut_match_check_9:  # type: ignore  #366 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tree" in _coconut_match_kwargs)):  # type: ignore  #366 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tree")  # type: ignore  #366 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_56  # type: ignore  #366 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #366 (line in Coconut source)
                    _coconut_match_check_9 = True  # type: ignore  #366 (line in Coconut source)
            if _coconut_match_check_9:  # type: ignore  #366 (line in Coconut source)
                tree = _coconut_match_set_name_tree  # type: ignore  #366 (line in Coconut source)

                return _coconut_tail_call_of(_items)(tree.children)  # type: ignore  #366 (line in Coconut source)






        if _coconut_match_check_9 is False:  #363 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tree_items', _coconut_match_args, _coconut_match_kwargs)  #363 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #372 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #384 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #388 (line in Coconut source)
if TYPE_CHECKING:  #372 (line in Coconut source)
    class _coconut_data_fields_SpecM(_coconut.typing.Tuple['IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #372 (line in Coconut source)
        __match_args__ = ('runSpecM',)  #372 (line in Coconut source)
        def __new__(cls, runSpecM: 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]'):  #372 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #372 (line in Coconut source)
        @_coconut.property  #372 (line in Coconut source)
        def runSpecM(self) -> 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]':  #372 (line in Coconut source)
            raise _coconut.NotImplementedError()  #372 (line in Coconut source)
else:  #372 (line in Coconut source)
    class _coconut_data_fields_SpecM(_coconut.NamedTuple("SpecM", [("runSpecM", 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #372 (line in Coconut source)
        __slots__ = ()  #372 (line in Coconut source)
class SpecM(_coconut_data_fields_SpecM[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #372 (line in Coconut source)
    """
    newtype SpecM b a
    -- a monad that collects spec items, over IO (see runIO); a Spec is a
    --  SpecM () (). It's also a Monoid
    """  #377 (line in Coconut source)
    # (so that pytest doesn't try to collect it)
    __slots__ = ()  #372 (line in Coconut source)
    _coconut_is_data = True  #372 (line in Coconut source)
    __match_args__ = ('runSpecM',)  #372 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #372 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #372 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #372 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #372 (line in Coconut source)
    def __eq__(self, other):  #372 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #372 (line in Coconut source)
    def __hash__(self):  #372 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #372 (line in Coconut source)
    if not TYPE_CHECKING:  #372 (line in Coconut source)
        runSpecM: IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Forest])]  #372 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #372 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #372 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #372 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #372 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runSpecM,) = _coconut.data_field_getters(1)  #372 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #372 (line in Coconut source)
    __test__ = False  #379 (line in Coconut source)

    @staticmethod  #381 (line in Coconut source)
    def __pure__(x: T.Any) -> SpecM[T.Any]:  #382 (line in Coconut source)
        return SpecM(IO.__pure__((x, ())))  #382 (line in Coconut source)


    @_coconut_tco  #384 (line in Coconut source)
    def __fmap__(self,  #384 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> SpecM[_coconut_typevar_B_0]:  #385 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #384 (line in Coconut source)
            lambda x: SpecM.__pure__(func(x)))  #385 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], SpecM[_coconut_typevar_B_1]]) -> SpecM[_coconut_typevar_B_1]:  #388 (line in Coconut source)
        @_coconut_tco  #389 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #389 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #389 (line in Coconut source)
            if TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #389 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #389 (line in Coconut source)
                x = _coconut_sentinel  #389 (line in Coconut source)
                before = _coconut_sentinel  #389 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #389 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #389 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #389 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #389 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #389 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, before))', _coconut_match_args, _coconut_match_kwargs)  #389 (line in Coconut source)
            _coconut_match_temp_57 = _coconut_match_args[0]  #389 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_57) == 2)):  #389 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, before))', _coconut_match_args, _coconut_match_kwargs)  #389 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_57[0]  #389 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_match_temp_57[1]  #389 (line in Coconut source)
            if _coconut_match_kwargs:  #389 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, before))', _coconut_match_args, _coconut_match_kwargs)  #389 (line in Coconut source)
            x = _coconut_match_set_name_x  #389 (line in Coconut source)
            before = _coconut_match_set_name_before  #389 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #389 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, before))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #389 (line in Coconut source)
            if TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((y, before + after)) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #391 (line in Coconut source)
            else:  #389 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #389 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #389 (line in Coconut source)
                    if TYPE_CHECKING:  #389 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #389 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_sentinel  #389 (line in Coconut source)
                        y = _coconut_sentinel  #389 (line in Coconut source)
                        after = _coconut_sentinel  #389 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #389 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #389 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #389 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #389 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #389 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #389 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0]  #389 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_58) == 2)):  #389 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #389 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_58[0]  #389 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_58[1]  #389 (line in Coconut source)
                    if _coconut_match_kwargs:  #389 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #389 (line in Coconut source)
                    y = _coconut_match_set_name_y  #389 (line in Coconut source)
                    after = _coconut_match_set_name_after  #389 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #389 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #389 (line in Coconut source)
                    return (y, before + after)  #391 (line in Coconut source)

            return _coconut_tail_call_of((fmap))(  #390 (line in Coconut source)
                    ((lambda _coconut_lambda_arg_0: ([((y, before + after)) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1),  #391 (line in Coconut source)
                ((asTypeOf)(func(x), _none)).runSpecM)  #390 (line in Coconut source)

        return SpecM((bind)(self.runSpecM, (_coconut_lambda_0)))  #389 (line in Coconut source)


    @staticmethod  #395 (line in Coconut source)
    @_coconut_tco  #396 (line in Coconut source)
    def __liftIO__(io: IO[T.Any]) -> SpecM[T.Any]:  #396 (line in Coconut source)
        return _coconut_tail_call_of(runIO)(io)  #396 (line in Coconut source)


    @_coconut_tco  #398 (line in Coconut source)
    def __mappend__(self, other: SpecM[_coconut_typevar_A_0]) -> SpecM[_coconut_typevar_A_0]:  #398 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda _: other)  #398 (line in Coconut source)


    @staticmethod  #400 (line in Coconut source)
    def __mempty__() -> SpecM[T.Any]:  #401 (line in Coconut source)
        return _none  #401 (line in Coconut source)


    def __repr__(self) -> str:  #403 (line in Coconut source)
        return "<Spec>"  #403 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runSpecM',))  #403 (line in Coconut source)

if TYPE_CHECKING:  #406 (line in Coconut source)
    Spec = _coconut.TypeAliasType("Spec", 'SpecM[T.Any]')  # type: _coconut.typing.TypeAlias  #406 (line in Coconut source)
else:  #406 (line in Coconut source)
    Spec = _coconut_type_alias('Spec', 'SpecM[T.Any]', _coconut.globals())  #406 (line in Coconut source)



_none: Spec = SpecM.__pure__(())  #409 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #409 (line in Coconut source)


def fromSpecList(forest: _coconut.typing.Iterable[Tree]) -> Spec:  #412 (line in Coconut source)
    """
    fromSpecList :: [SpecTree a] -> SpecWith a
    """  #415 (line in Coconut source)
    return SpecM(IO.__pure__(((), tuple(forest))))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSpecList)  #412 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #419 (line in Coconut source)

def runIO(action: IO[_coconut_typevar_A_1]) -> SpecM[_coconut_typevar_A_1]:  #419 (line in Coconut source)
    """
    runIO :: IO r -> SpecM a r
    -- runs an action while the spec is being built, before any of it runs
    """  #423 (line in Coconut source)
    return SpecM((fmap)(lambda x: (x, ()), action))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIO)  #419 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def _joined(specs: _coconut.typing.Iterable[Spec]) -> Spec:  #427 (line in Coconut source)
    """Several specs, one after another."""  #428 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(mapM_(ident, specs), _none)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #427 (line in Coconut source)


def mapSpecForest(func: _coconut.typing.Callable[[Forest], Forest], *specs: Spec) -> Spec:  #432 (line in Coconut source)
    """
    mapSpecForest :: ([SpecTree a] -> [SpecTree b]) -> SpecM a r -> SpecM b r
    """  #435 (line in Coconut source)
    if TYPE_CHECKING:  #436 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((x, func(forest))) for [x, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #436 (line in Coconut source)
    else:  #436 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #436 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #436 (line in Coconut source)
            if TYPE_CHECKING:  #436 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #436 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #436 (line in Coconut source)
                x = _coconut_sentinel  #436 (line in Coconut source)
                forest = _coconut_sentinel  #436 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #436 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #436 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #436 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, forest))', _coconut_match_args, _coconut_match_kwargs)  #436 (line in Coconut source)
            _coconut_match_temp_59 = _coconut_match_args[0]  #436 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 2)):  #436 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, forest))', _coconut_match_args, _coconut_match_kwargs)  #436 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_59[0]  #436 (line in Coconut source)
            _coconut_match_set_name_forest = _coconut_match_temp_59[1]  #436 (line in Coconut source)
            if _coconut_match_kwargs:  #436 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, forest))', _coconut_match_args, _coconut_match_kwargs)  #436 (line in Coconut source)
            x = _coconut_match_set_name_x  #436 (line in Coconut source)
            forest = _coconut_match_set_name_forest  #436 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #436 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, forest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #436 (line in Coconut source)
            return (x, func(forest))  #436 (line in Coconut source)

    return SpecM((fmap)(((lambda _coconut_lambda_arg_0: ([((x, func(forest))) for [x, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2), _joined(specs).runSpecM))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSpecForest)  #432 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def mapSpecItem_(func: _coconut.typing.Callable[[Item], Item], *specs: Spec) -> Spec:  #439 (line in Coconut source)
    """
    mapSpecItem_ :: (Item a -> Item b) -> SpecWith a -> SpecWith b
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecForest)(lambda forest: tuple(map(_coconut_partial(_map_items, func), forest)), *specs)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSpecItem_)  #439 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def modifyParams(func: _coconut.typing.Callable[[Params], Params], *specs: Spec) -> Spec:  #446 (line in Coconut source)
    """
    modifyParams :: (Params -> Params) -> SpecWith a -> SpecWith a
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecItem_)(  #450 (line in Coconut source)
        lambda item: item._replace(  #451 (line in Coconut source)
            itemExample=lambda ps, hook: item.itemExample(func(ps), hook)),  #452 (line in Coconut source)
        *specs)  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyParams)  #446 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def describe(name: str, *specs: Spec) -> Spec:  #458 (line in Coconut source)
    """
    describe :: HasCallStack => String -> SpecWith a -> SpecWith a
    -- a group of examples: describe("reverse", it(...), it(...))
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecForest)(lambda forest: (Node(name or "(no description given)", forest),), *specs)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(describe)  #458 (line in Coconut source)


context = describe  #466 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def it(name: str, example: T.Any) -> Spec:  #469 (line in Coconut source)
    """
    it :: (HasCallStack, Example a) => String -> a -> SpecWith (Arg a)
    -- an example can be an expectation, a bool, a QuickCheck property, a
    --  list of examples, or a function that gives one of those (or just
    --  uses assert), whose argument (if it has one) comes from a hook, such
    --  as before
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(fromSpecList)([  #477 (line in Coconut source)
            Leaf(  #479 (line in Coconut source)
                Item(  #480 (line in Coconut source)
                    name,  #481 (line in Coconut source)
                    _call_site(),  #482 (line in Coconut source)
                    nothing,  #483 (line in Coconut source)
                    False,  #484 (line in Coconut source)
                    _coconut_base_compose(_coconut_partial(evaluateExample, example), (safeEvaluate, 0, False)))),])  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(it)  #469 (line in Coconut source)


specify = it  #492 (line in Coconut source)


def example(expectation: Expectation) -> Expectation:  #495 (line in Coconut source)
    """
    example :: Expectation -> Expectation
    -- does nothing (in Haskell, it settles the type of an example)
    """  #499 (line in Coconut source)
    return expectation  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(example)  #495 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def _pending_all(*specs: Spec) -> Spec:  #503 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecItem_)(lambda item: item._replace(itemExample=const(pending)), *specs)  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pending_all)  #503 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def xit(name: str, example: T.Any) -> Spec:  #507 (line in Coconut source)
    """
    xit :: (HasCallStack, Example a) => String -> a -> SpecWith (Arg a)
    -- it, but pending
    """  #511 (line in Coconut source)
    return _coconut_tail_call_of(_pending_all)(it(name, example))  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xit)  #507 (line in Coconut source)


xspecify = xit  #515 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def xdescribe(name: str, *specs: Spec) -> Spec:  #518 (line in Coconut source)
    """
    xdescribe :: HasCallStack => String -> SpecWith a -> SpecWith a
    -- describe, but with everything in it pending
    """  #522 (line in Coconut source)
    return _coconut_tail_call_of(_pending_all)(describe(name, *specs))  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xdescribe)  #518 (line in Coconut source)


xcontext = xdescribe  #526 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def focus(*specs: Spec) -> Spec:  #529 (line in Coconut source)
    """
    focus :: SpecWith a -> SpecWith a
    -- if anything is focused, then only what's focused runs
    """  #533 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecForest)(_focus_forest, *specs)  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(focus)  #529 (line in Coconut source)


def _focus_forest(forest: Forest) -> Forest:  #537 (line in Coconut source)
    return forest if any((item.itemIsFocused for item in _items(forest))) else tuple(  #538 (line in Coconut source)
        (_map_items(lambda item: item._replace(itemIsFocused=True), tree) for tree in forest))  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_focus_forest)  #537 (line in Coconut source)


fit = _coconut_base_compose(it, (focus, 0, False))  #543 (line in Coconut source)
fspecify = fit  #544 (line in Coconut source)
fdescribe = _coconut_base_compose(describe, (focus, 0, False))  #545 (line in Coconut source)
fcontext = fdescribe  #546 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def _set_parallel(value: bool, *specs: Spec) -> Spec:  #549 (line in Coconut source)
    return _coconut_tail_call_of(mapSpecItem_)(  #550 (line in Coconut source)
        lambda item: item._replace(  #551 (line in Coconut source)
            itemIsParallelizable=(alt)(item.itemIsParallelizable, Just(value))),  #552 (line in Coconut source)
        *specs)  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_parallel)  #549 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def parallel(*specs: Spec) -> Spec:  #558 (line in Coconut source)
    """
    parallel :: SpecWith a -> SpecWith a
    -- runs examples in threads (still showing them in order)
    """  #562 (line in Coconut source)
    return _coconut_tail_call_of(_set_parallel)(True, *specs)  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parallel)  #558 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def sequential(*specs: Spec) -> Spec:  #566 (line in Coconut source)
    """
    sequential :: SpecWith a -> SpecWith a
    -- undoes a parallel around it
    """  #570 (line in Coconut source)
    return _coconut_tail_call_of(_set_parallel)(False, *specs)  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequential)  #566 (line in Coconut source)


__all__ = [  #574 (line in Coconut source)
    "NoReason",  #575 (line in Coconut source)
    "Reason",  #576 (line in Coconut source)
    "ExpectedButGot",  #577 (line in Coconut source)
    "Error",  #578 (line in Coconut source)
    "Success",  #579 (line in Coconut source)
    "Pending",  #580 (line in Coconut source)
    "Failure",  #581 (line in Coconut source)
    "Hook",  #582 (line in Coconut source)
    "Node",  #583 (line in Coconut source)
    "NodeWithCleanup",  #584 (line in Coconut source)
    "Leaf",  #585 (line in Coconut source)
    "SpecTree",  #586 (line in Coconut source)
    "Forest",  #587 (line in Coconut source)
    "Spec",  #588 (line in Coconut source)
    "evaluateExample",  #589 (line in Coconut source)
    "FailureReason",  #590 (line in Coconut source)
    "ResultStatus",  #591 (line in Coconut source)
    "Result",  #592 (line in Coconut source)
    "PendingException",  #593 (line in Coconut source)
    "pending",  #594 (line in Coconut source)
    "pendingWith",  #595 (line in Coconut source)
    "Params",  #596 (line in Coconut source)
    "safeEvaluate",  #597 (line in Coconut source)
    "formatException",  #598 (line in Coconut source)
    "Item",  #599 (line in Coconut source)
    "Tree",  #600 (line in Coconut source)
    "SpecM",  #601 (line in Coconut source)
    "fromSpecList",  #602 (line in Coconut source)
    "runIO",  #603 (line in Coconut source)
    "mapSpecForest",  #604 (line in Coconut source)
    "mapSpecItem_",  #605 (line in Coconut source)
    "modifyParams",  #606 (line in Coconut source)
    "describe",  #607 (line in Coconut source)
    "context",  #608 (line in Coconut source)
    "it",  #609 (line in Coconut source)
    "specify",  #610 (line in Coconut source)
    "example",  #611 (line in Coconut source)
    "xit",  #612 (line in Coconut source)
    "xspecify",  #613 (line in Coconut source)
    "xdescribe",  #614 (line in Coconut source)
    "xcontext",  #615 (line in Coconut source)
    "focus",  #616 (line in Coconut source)
    "fit",  #617 (line in Coconut source)
    "fspecify",  #618 (line in Coconut source)
    "fdescribe",  #619 (line in Coconut source)
    "fcontext",  #620 (line in Coconut source)
    "parallel",  #621 (line in Coconut source)
    "sequential"]  #622 (line in Coconut source)
