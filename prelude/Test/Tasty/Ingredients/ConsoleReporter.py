#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8f60d0fa

# Compiled with Coconut version 3.4.0-post_dev121
# This file was compiled from ../../../../prelude-source/Test/Tasty/Ingredients/ConsoleReporter.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Ingredients.ConsoleReporter: showing the results of tests in the
terminal, as they come in.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev121', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
import os as _os  #7 (line in Coconut source)
import shutil as _shutil  #8 (line in Coconut source)
import sys as _sys  #9 (line in Coconut source)

from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.classes import mappend  #11 (line in Coconut source)
from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import seqM  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Ord  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import either  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Control.Exception import finally_  #16 (line in Coconut source)
from prelude.Control.Monad import foldM  #17 (line in Coconut source)
from prelude.Control.Monad import when  #17 (line in Coconut source)
from prelude.Control.Monad.Extra import loopM  #18 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #19 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #19 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #19 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #19 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #19 (line in Coconut source)
from prelude.Options.Applicative import Parser  #20 (line in Coconut source)
from prelude.Options.Applicative import metavar  #20 (line in Coconut source)
from prelude.Options.Applicative import short  #20 (line in Coconut source)
from prelude.Test.Tasty.Core import Failure  #21 (line in Coconut source)
from prelude.Test.Tasty.Core import Progress  #21 (line in Coconut source)
from prelude.Test.Tasty.Core import Result  #21 (line in Coconut source)
from prelude.Test.Tasty.Core import Success  #21 (line in Coconut source)
from prelude.Test.Tasty.Core import TestDepFailed  #21 (line in Coconut source)
from prelude.Test.Tasty.Core import TestName  #21 (line in Coconut source)
from prelude.Test.Tasty.Core import TestTree  #21 (line in Coconut source)
from prelude.Test.Tasty.Core import Time  #21 (line in Coconut source)
from prelude.Test.Tasty.Core import emptyProgress  #21 (line in Coconut source)
from prelude.Test.Tasty.Core import foldTestTree0  #21 (line in Coconut source)
from prelude.Test.Tasty.Core import resultSuccessful  #21 (line in Coconut source)
from prelude.Test.Tasty.Core import trivialFold  #21 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import Ingredient  #34 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import TestReporter  #34 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ListTests import testsNames  #35 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #36 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #36 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #36 (line in Coconut source)
from prelude.Test.Tasty.Options import changeOption  #36 (line in Coconut source)
from prelude.Test.Tasty.Options import idm  #36 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #36 (line in Coconut source)
from prelude.Test.Tasty.Options import mkFlagCLParser  #36 (line in Coconut source)
from prelude.Test.Tasty.Options import mkOptionCLParser  #36 (line in Coconut source)
from prelude.Test.Tasty.Options import safeReadBool  #36 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import parseDuration  #47 (line in Coconut source)
from prelude.Test.Tasty.Patterns import TestPattern  #48 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Printer import printAwkExpr  #49 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import And  #50 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import EQ  #50 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import ERE  #50 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Expr  #50 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Field  #50 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import IntLit  #50 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import StringLit  #50 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import ConsoleFormat  #59 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import failFormat  #59 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import infoFailFormat  #59 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import infoOkFormat  #59 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import okFormat  #59 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import skippedFormat  #59 (line in Coconut source)
from prelude.Test.Tasty.Run import Done  #62 (line in Coconut source)
from prelude.Test.Tasty.Run import Executing  #62 (line in Coconut source)
from prelude.Test.Tasty.Run import Status  #62 (line in Coconut source)
from prelude.Test.Tasty.Run import StatusMap  #62 (line in Coconut source)
from prelude.Test.Tasty.Run import patiently  #62 (line in Coconut source)


# Options:


@deriving(Ord)  #68 (line in Coconut source)
class Quiet(_coconut.NamedTuple("Quiet", [("isQuiet", 'bool')]), IsOption):  #69 (line in Coconut source)
    """
    newtype Quiet = Quiet Bool
    """  #72 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('isQuiet',)  #69 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        isQuiet: bool  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isQuiet,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    __optionName__ = "quiet"  #73 (line in Coconut source)
    __optionHelp__ = "Do not produce any output; indicate success only by the exit code"  #74 (line in Coconut source)

    @staticmethod  #76 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def __defaultValue__() -> Quiet:  #77 (line in Coconut source)
        return _coconut_tail_call_of(Quiet)(False)  #77 (line in Coconut source)


    @staticmethod  #79 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[Quiet]:  #80 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Quiet, safeReadBool(text))  #80 (line in Coconut source)


    @classmethod  #82 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #83 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(short("q"), Quiet(True))  #83 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isQuiet',))  #83 (line in Coconut source)

@deriving(Ord)  #86 (line in Coconut source)
class HideSuccesses(_coconut.NamedTuple("HideSuccesses", [("isHiding", 'bool')]), IsOption):  #87 (line in Coconut source)
    """
    newtype HideSuccesses = HideSuccesses Bool
    """  #90 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('isHiding',)  #87 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        isHiding: bool  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isHiding,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    __optionName__ = "hide-successes"  #91 (line in Coconut source)
    __optionHelp__ = "Do not print tests that passed successfully"  #92 (line in Coconut source)

    @staticmethod  #94 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def __defaultValue__() -> HideSuccesses:  #95 (line in Coconut source)
        return _coconut_tail_call_of(HideSuccesses)(False)  #95 (line in Coconut source)


    @staticmethod  #97 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HideSuccesses]:  #98 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #98 (line in Coconut source)
            HideSuccesses,  #99 (line in Coconut source)
            safeReadBool(text))  #98 (line in Coconut source)


    @classmethod  #102 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #103 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(idm, HideSuccesses(True))  #103 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isHiding',))  #103 (line in Coconut source)

@deriving(Ord)  #106 (line in Coconut source)
class MinDurationToReport(_coconut.NamedTuple("MinDurationToReport", [("minDurationMicros", 'int')]), IsOption):  #107 (line in Coconut source)
    """
    newtype MinDurationToReport = MinDurationToReport {minDurationMicros :: Integer}
    """  #110 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('minDurationMicros',)  #107 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #107 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #107 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        minDurationMicros: int  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (minDurationMicros,) = _coconut.data_field_getters(1)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    __optionName__ = "min-duration-to-report"  #111 (line in Coconut source)
    __optionHelp__ = (  #112 (line in Coconut source)
        "The minimum amount of time a test can take before tasty prints timing information"  #113 (line in Coconut source)
        + " (suffixes: ms,s,m,h; default: s)")  #114 (line in Coconut source)

    @staticmethod  #117 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def __defaultValue__() -> MinDurationToReport:  #118 (line in Coconut source)
        return _coconut_tail_call_of(MinDurationToReport)(10000)  #118 (line in Coconut source)


    @staticmethod  #120 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[MinDurationToReport]:  #121 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(MinDurationToReport, parseDuration(text))  #122 (line in Coconut source)


    @classmethod  #125 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #126 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("DURATION"))  #126 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('minDurationMicros',))  #126 (line in Coconut source)

@deriving(Ord)  #129 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('UseColor'))  #130 (line in Coconut source)
class _coconut_union_UseColor(_coconut.union_base, IsOption):  #130 (line in Coconut source)
    """
    data UseColor = Never | Always | Auto
    -- Auto is for only in a terminal
    """  #134 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    if TYPE_CHECKING:  #130 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Never], _coconut.typing.Type[Always], _coconut.typing.Type[Auto]], ...]]'  #130 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UseColor]]'  #130 (line in Coconut source)
    else:  #130 (line in Coconut source)
        _coconut_union_variants = ('Never', 'Always', 'Auto')  #130 (line in Coconut source)
    __optionName__ = "color"  #139 (line in Coconut source)
    __optionHelp__ = "When to use colored output"  #140 (line in Coconut source)

    @staticmethod  #142 (line in Coconut source)
    def __defaultValue__() -> UseColor:  #143 (line in Coconut source)
        return Auto()  #143 (line in Coconut source)


    @staticmethod  #145 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[UseColor]:  #146 (line in Coconut source)
        return next((  #147 (line in Coconut source)
                Just(x)  #149 (line in Coconut source)
                for x in (Never(), Always(), Auto())  #150 (line in Coconut source)
                if _shown(x) == text.lower()),  #151 (line in Coconut source)
            nothing)  #153 (line in Coconut source)


    @staticmethod  #156 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def __showDefaultValue__(x: UseColor) -> Maybe[str]:  #157 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_shown(x))  #157 (line in Coconut source)


    @classmethod  #159 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #160 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(  #160 (line in Coconut source)
            cls, metavar("never|always|auto"))  #161 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #130 (line in Coconut source)
class Never(_coconut_union_UseColor, _coconut.collections.namedtuple("Never", ()), _coconut.union_variant, IsOption):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ()  #135 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #135 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #135 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)

class Always(_coconut_union_UseColor, _coconut.collections.namedtuple("Always", ()), _coconut.union_variant, IsOption):  #136 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ()  #136 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #136 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #136 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)

class Auto(_coconut_union_UseColor, _coconut.collections.namedtuple("Auto", ()), _coconut.union_variant, IsOption):  #137 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ()  #137 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #137 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #137 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)

if TYPE_CHECKING:  #130 (line in Coconut source)
    UseColor: _coconut.typing.TypeAlias = Never | Always | Auto  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    _coconut_union_UseColor.__union_variants__ = (Never, Always, Auto)  #130 (line in Coconut source)
    _coconut_union_UseColor.__union__ = _coconut_union_UseColor  #130 (line in Coconut source)
    UseColor = _coconut_union_UseColor  #130 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def _shown(x: UseColor) -> str:  #165 (line in Coconut source)
    return _coconut_tail_call_of(type(x).__name__.lower)()  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #165 (line in Coconut source)


def useColor(when_: UseColor, isTerm: bool) -> bool:  #168 (line in Coconut source)
    """
    useColor :: UseColor -> Bool -> Bool
    """  #171 (line in Coconut source)
    _coconut_case_match_to_0 = when_  #172 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #173 (line in Coconut source)
    if TYPE_CHECKING:  #173 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #173 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Never):  #173 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, Never, 'Never', 0)  #173 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #173 (line in Coconut source)
            _coconut_case_match_check_0 = True  #173 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #173 (line in Coconut source)
        return False  #173 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #174 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Always):  #174 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, Always, 'Always', 0)  #174 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #174 (line in Coconut source)
                _coconut_case_match_check_0 = True  #174 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #174 (line in Coconut source)
            return True  #174 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #175 (line in Coconut source)
        if TYPE_CHECKING:  #175 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #175 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Auto):  #175 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, Auto, 'Auto', 0)  #175 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #175 (line in Coconut source)
                _coconut_case_match_check_0 = True  #175 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #175 (line in Coconut source)
            return isTerm  #175 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #172 (line in Coconut source)
        if TYPE_CHECKING:  #172 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #172 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Never) or _coconut.isinstance(_coconut_case_match_to_0, Always) or _coconut.isinstance(_coconut_case_match_to_0, Auto):  #172 (line in Coconut source)
                _coconut.match_already_handled()  #172 (line in Coconut source)
            else:  #172 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #172 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #172 (line in Coconut source)

    raise _coconut_MatchError('match when_:', _coconut_case_match_to_0)  #172 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(useColor)  #168 (line in Coconut source)


class AnsiTricks(_coconut.NamedTuple("AnsiTricks", [("getAnsiTricks", 'bool')]), IsOption):  #178 (line in Coconut source)
    """
    newtype AnsiTricks = AnsiTricks {getAnsiTricks :: Bool}
    """  #181 (line in Coconut source)
    __slots__ = ()  #178 (line in Coconut source)
    _coconut_is_data = True  #178 (line in Coconut source)
    __match_args__ = ('getAnsiTricks',)  #178 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #178 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #178 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #178 (line in Coconut source)
    def __eq__(self, other):  #178 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        getAnsiTricks: bool  #178 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #178 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #178 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #178 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #178 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #178 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAnsiTricks,) = _coconut.data_field_getters(1)  #178 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #178 (line in Coconut source)
    __optionName__ = "ansi-tricks"  #182 (line in Coconut source)
    __optionHelp__ = (  #183 (line in Coconut source)
        "Enable various ANSI terminal tricks. Can be set to 'true' or 'false'.")  #184 (line in Coconut source)

    @staticmethod  #187 (line in Coconut source)
    def __defaultValue__() -> AnsiTricks:  #188 (line in Coconut source)
        return AnsiTricks(True)  #188 (line in Coconut source)


    @staticmethod  #190 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[AnsiTricks]:  #191 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #191 (line in Coconut source)
            AnsiTricks,  #192 (line in Coconut source)
            safeReadBool(text))  #191 (line in Coconut source)


    @staticmethod  #195 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def __showDefaultValue__(x: AnsiTricks) -> Maybe[str]:  #196 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #196 (line in Coconut source)
            str(x.getAnsiTricks).lower())  #197 (line in Coconut source)


    # Writing:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAnsiTricks',))  #196 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def _write(text: str) -> IO[Unit]:  #204 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #204 (line in Coconut source)
        lambda: ident((), side_effect=lambda _: _sys.stdout.write(text)))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #204 (line in Coconut source)


_flush: IO[Unit] = IO(lambda: ident((), side_effect=lambda _: _sys.stdout.flush()))  #209 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def withConsoleFormat(  #212 (line in Coconut source)
    colors: bool,  #213 (line in Coconut source)
    style: ConsoleFormat,  #214 (line in Coconut source)
    action: IO[T.Any]  #215 (line in Coconut source)
    ) -> IO[T.Any]:  #216 (line in Coconut source)
    """
    withConsoleFormat :: (?colors :: Bool) => ConsoleFormatPrinter
    -- runs an action whose output has a format, if there are colors
    """  #220 (line in Coconut source)
    if colors:  #223 (line in Coconut source)
        return _coconut_tail_call_of((finally_))(((seqM)(_write(f"\x1b[{style.codes}m"), action)), _write("\x1b[0m"))  #222 (line in Coconut source)
    return action  #223 (line in Coconut source)


#: what goes to the start of the line, and clears it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConsoleFormat)  #212 (line in Coconut source)


_clear_line = "\r\x1b[2K"  #229 (line in Coconut source)


# What there is to print:


class _coconut_union_TestOutput(_coconut.union_base):  #235 (line in Coconut source)
    """
    data TestOutput
      = PrintTest String (IO ()) (Progress -> IO ()) (Result -> IO ())
      | PrintHeading String (IO ()) TestOutput
      | Skip
      | Seq TestOutput TestOutput
    -- a Monoid: how to print a test's name, its progress, and its result, or
    --  the name of a group and what's in it
    """  #244 (line in Coconut source)

    __slots__ = ()  #235 (line in Coconut source)
    if TYPE_CHECKING:  #235 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PrintTest], _coconut.typing.Type[PrintHeading], _coconut.typing.Type[Skip], _coconut.typing.Type[Seq]], ...]]'  #235 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TestOutput]]'  #235 (line in Coconut source)
    else:  #235 (line in Coconut source)
        _coconut_union_variants = ('PrintTest', 'PrintHeading', 'Skip', 'Seq')  #235 (line in Coconut source)

    def __mappend__(self: TestOutput, other: TestOutput) -> TestOutput:  # pyright: ignore[reportGeneralTypeIssues]  #257 (line in Coconut source)
        return Seq(self, other)  #257 (line in Coconut source)


    @staticmethod  #259 (line in Coconut source)
    def __mempty__() -> TestOutput:  #260 (line in Coconut source)
        return Skip()  #260 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #235 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TestOutput = _coconut.class_named(_coconut_py_str('TestOutput'))(_coconut_union_TestOutput)  #235 (line in Coconut source)
class PrintTest(_coconut_union_TestOutput, _coconut.NamedTuple("PrintTest", [("name", 'str'), ("printName", 'IO[T.Any]'), ("printProgress", '_coconut.typing.Callable[[Progress], IO[T.Any]]'), ("printResult", '_coconut.typing.Callable[[Result], IO[T.Any]]')]), _coconut.union_variant):  #246 (line in Coconut source)
    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ('name', 'printName', 'printProgress', 'printResult')  #246 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        name: str  #246 (line in Coconut source)
        printName: IO[T.Any]  #246 (line in Coconut source)
        printProgress: _coconut.typing.Callable[[Progress], IO[T.Any]]  #246 (line in Coconut source)
        printResult: _coconut.typing.Callable[[Result], IO[T.Any]]  #246 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #246 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #246 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #246 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #246 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #246 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, printName, printProgress, printResult,) = _coconut.data_field_getters(4)  #246 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #246 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'printName', 'printProgress', 'printResult'))  #246 (line in Coconut source)

class PrintHeading(_coconut_union_TestOutput, _coconut.NamedTuple("PrintHeading", [("name", 'str'), ("printHeading", 'IO[T.Any]'), ("body", 'TestOutput')]), _coconut.union_variant):  #253 (line in Coconut source)
    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('name', 'printHeading', 'body')  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        name: str  #253 (line in Coconut source)
        printHeading: IO[T.Any]  #253 (line in Coconut source)
        body: TestOutput  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, printHeading, body,) = _coconut.data_field_getters(3)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'printHeading', 'body'))  #253 (line in Coconut source)
class Skip(_coconut_union_TestOutput, _coconut.collections.namedtuple("Skip", ()), _coconut.union_variant):  #254 (line in Coconut source)
    __slots__ = ()  #254 (line in Coconut source)
    _coconut_is_data = True  #254 (line in Coconut source)
    __match_args__ = ()  #254 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #254 (line in Coconut source)
    def __eq__(self, other):  #254 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #254 (line in Coconut source)
    def __hash__(self):  #254 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #254 (line in Coconut source)
    if not TYPE_CHECKING:  #254 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #254 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #254 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #254 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #254 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #254 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #254 (line in Coconut source)

class Seq(_coconut_union_TestOutput, _coconut.NamedTuple("Seq", [("first", 'TestOutput'), ("second", 'TestOutput')]), _coconut.union_variant):  #255 (line in Coconut source)
    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ('first', 'second')  #255 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        first: TestOutput  #255 (line in Coconut source)
        second: TestOutput  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #255 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #255 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #255 (line in Coconut source)
if TYPE_CHECKING:  #235 (line in Coconut source)
    TestOutput: _coconut.typing.TypeAlias = PrintTest | PrintHeading | Skip | Seq  #235 (line in Coconut source)
else:  #235 (line in Coconut source)
    _coconut_union_TestOutput.__union_variants__ = (PrintTest, PrintHeading, Skip, Seq)  #235 (line in Coconut source)
    _coconut_union_TestOutput.__union__ = _coconut_union_TestOutput  #235 (line in Coconut source)
    TestOutput = _coconut_union_TestOutput  #235 (line in Coconut source)

if TYPE_CHECKING:  #263 (line in Coconut source)
    def applyHook(hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]], output: TestOutput, path: _coconut.typing.Sequence[TestName]=_coconut.typing.cast(_coconut.typing.Any, ...)) -> TestOutput:  #263 (line in Coconut source)
        """
    applyHook :: ([TestName] -> Result -> IO Result) -> TestOutput -> TestOutput
    -- changes each result before it's printed; the names are the test's, and
    --  those of the groups it's in, from the inside out
    """  #263 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #263 (line in Coconut source)
            if _coconut.isinstance(output, PrintTest) or _coconut.isinstance(output, PrintHeading) or _coconut.isinstance(output, Seq) or _coconut.isinstance(output, Skip):  #263 (line in Coconut source)
                pass  #263 (line in Coconut source)
            else:  #263 (line in Coconut source)
                _coconut.match_must_be_total(output)  #263 (line in Coconut source)
        if _coconut.isinstance(output, PrintTest):  #274 (line in Coconut source)
            _coconut_case_name_0 = output.name  #274 (line in Coconut source)
            start = output.printName  #274 (line in Coconut source)
            progress = output.printProgress  #274 (line in Coconut source)
            end = output.printResult  #274 (line in Coconut source)
            return PrintTest(  #275 (line in Coconut source)
                _coconut_case_name_0, start, progress, lambda result: (bind)(hook([_coconut_case_name_0, *path], result), end))  #276 (line in Coconut source)
        if _coconut.isinstance(output, PrintHeading):  #278 (line in Coconut source)
            _coconut_case_name_1 = output.name  #278 (line in Coconut source)
            heading = output.printHeading  #278 (line in Coconut source)
            body = output.body  #278 (line in Coconut source)
            return PrintHeading(_coconut_case_name_1, heading, applyHook(hook, body, [_coconut_case_name_1, *path]))  #279 (line in Coconut source)
        if _coconut.isinstance(output, Seq):  #280 (line in Coconut source)
            a = output.first  #280 (line in Coconut source)
            b = output.second  #280 (line in Coconut source)
            return Seq(  #280 (line in Coconut source)
                applyHook(hook, a, path), applyHook(hook, b, path))  #281 (line in Coconut source)
        if _coconut.isinstance(output, Skip):  #283 (line in Coconut source)
            return Skip()  #283 (line in Coconut source)


        raise _coconut.NotImplementedError  #263 (line in Coconut source)
else:  #263 (line in Coconut source)
    @_coconut_match_params('2 hook, output, path=()', {"hook": '_coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]]', "output": 'TestOutput', "path": '_coconut.typing.Sequence[TestName]', "return": 'TestOutput'})  #263 (line in Coconut source)
    def applyHook(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #263 (line in Coconut source)
        """
    applyHook :: ([TestName] -> Result -> IO Result) -> TestOutput -> TestOutput
    -- changes each result before it's printed; the names are the test's, and
    --  those of the groups it's in, from the inside out
    """  #263 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #263 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #263 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #263 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #263 (line in Coconut source)
        if not _coconut_match_check_0:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #274 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("hook" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_match_args[0]  #274 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #274 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, PrintTest):  #274 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is PrintTest and _coconut.len(_coconut_match_temp_3) == 4 else _coconut_match_data_fields(_coconut_match_temp_3, PrintTest, 'PrintTest', 4)  #274 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #274 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #274 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_5[1]  #274 (line in Coconut source)
                        _coconut_match_set_name_progress = _coconut_match_temp_5[2]  #274 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_5[3]  #274 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_sentinel:  #274 (line in Coconut source)
                            _coconut_match_temp_4 = ()  #274 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_4  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_0 = True  #274 (line in Coconut source)
            if _coconut_match_check_0:  #274 (line in Coconut source)
                hook = _coconut_match_set_name_hook  #274 (line in Coconut source)
                name = _coconut_match_set_name_name  #274 (line in Coconut source)
                start = _coconut_match_set_name_start  #274 (line in Coconut source)
                progress = _coconut_match_set_name_progress  #274 (line in Coconut source)
                end = _coconut_match_set_name_end  #274 (line in Coconut source)
                path = _coconut_match_set_name_path  #274 (line in Coconut source)

                return PrintTest(  #275 (line in Coconut source)
                    name, start, progress, lambda result: (bind)(hook([name, *path], result), end))  #276 (line in Coconut source)

        if not _coconut_match_check_0:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("hook" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_match_args[0]  #278 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #278 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PrintHeading):  #278 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PrintHeading and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, PrintHeading, 'PrintHeading', 3)  #278 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #278 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_8[0]  #278 (line in Coconut source)
                        _coconut_match_set_name_heading = _coconut_match_temp_8[1]  #278 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_8[2]  #278 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_7 is _coconut_sentinel:  #278 (line in Coconut source)
                            _coconut_match_temp_7 = ()  #278 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_7  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_0 = True  #278 (line in Coconut source)
            if _coconut_match_check_0:  #278 (line in Coconut source)
                hook = _coconut_match_set_name_hook  #278 (line in Coconut source)
                name = _coconut_match_set_name_name  #278 (line in Coconut source)
                heading = _coconut_match_set_name_heading  #278 (line in Coconut source)
                body = _coconut_match_set_name_body  #278 (line in Coconut source)
                path = _coconut_match_set_name_path  #278 (line in Coconut source)

                return PrintHeading(name, heading, applyHook(hook, body, [name, *path]))  #279 (line in Coconut source)

        if not _coconut_match_check_0:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("hook" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_match_args[0]  #280 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #280 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Seq):  #280 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Seq and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, Seq, 'Seq', 2)  #280 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #280 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_11[0]  #280 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_11[1]  #280 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_10 is _coconut_sentinel:  #280 (line in Coconut source)
                            _coconut_match_temp_10 = ()  #280 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_10  #280 (line in Coconut source)
                        if not _coconut_match_kwargs:  #280 (line in Coconut source)
                            _coconut_match_check_0 = True  #280 (line in Coconut source)
            if _coconut_match_check_0:  #280 (line in Coconut source)
                hook = _coconut_match_set_name_hook  #280 (line in Coconut source)
                a = _coconut_match_set_name_a  #280 (line in Coconut source)
                b = _coconut_match_set_name_b  #280 (line in Coconut source)
                path = _coconut_match_set_name_path  #280 (line in Coconut source)

                return Seq(  #280 (line in Coconut source)
                    applyHook(hook, a, path), applyHook(hook, b, path))  #281 (line in Coconut source)

        if not _coconut_match_check_0:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #283 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #283 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #283 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Skip):  #283 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Skip and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, Skip, 'Skip', 0)  #283 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #283 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_13 is _coconut_sentinel:  #283 (line in Coconut source)
                            _coconut_match_temp_13 = ()  #283 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_13  #283 (line in Coconut source)
                        if not _coconut_match_kwargs:  #283 (line in Coconut source)
                            _coconut_match_check_0 = True  #283 (line in Coconut source)
            if _coconut_match_check_0:  #283 (line in Coconut source)
                path = _coconut_match_set_name_path  #283 (line in Coconut source)

                return Skip()  #283 (line in Coconut source)



        if _coconut_match_check_0 is False:  #263 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyHook', _coconut_match_args, _coconut_match_kwargs)  #263 (line in Coconut source)




def _indent(level: int) -> str:  #286 (line in Coconut source)
    return "  " * level  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indent)  #286 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def _alignment(options: OptionSet, tree: TestTree) -> int:  #289 (line in Coconut source)
    """How far to the right the results go: the width of the longest name, with its indentation."""  #290 (line in Coconut source)
    return _coconut_tail_call_of(foldTestTree0(lambda level: 0, trivialFold._replace(  #291 (line in Coconut source)
        foldSingle=lambda _options, name, _test: lambda level: len(name) + 2 * level,  #292 (line in Coconut source)
        foldGroup=lambda _options, _name, widths: lambda level: max(  #293 (line in Coconut source)
            (width(level + 1) for width in widths), default=0))  #294 (line in Coconut source)
        , options, tree))(0)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alignment)  #289 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def _format_description(level: int, text: str) -> str:  #299 (line in Coconut source)
    """Text at a level of indentation, after its first line."""  #300 (line in Coconut source)
    return _coconut_tail_call_of(text.rstrip("\n").replace)("\n", "\n" + _indent(level))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_description)  #299 (line in Coconut source)


def _progress_text(progress: Progress) -> str:  #304 (line in Coconut source)
    text = progress.progressText.splitlines()[0] if progress.progressText.strip() else ""  #305 (line in Coconut source)
    percent = f"{100 * progress.progressPercent:.0f}% "  #306 (line in Coconut source)
    return (  #307 (line in Coconut source)
        percent  #308 (line in Coconut source)
        if not text  #309 (line in Coconut source)
        else text  #310 (line in Coconut source)
        if progress.progressPercent == 0  #311 (line in Coconut source)
        else f"{text}: {percent}")  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_progress_text)  #304 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def buildTestOutput(colors: bool, options: OptionSet, tree: TestTree) -> TestOutput:  #316 (line in Coconut source)
    """
    buildTestOutput :: (?colors :: Bool) => OptionSet -> TestTree -> TestOutput
    """  #319 (line in Coconut source)
    _coconut_where_tricks_0 = lookupOption(AnsiTricks, options).getAnsiTricks  #334 (line in Coconut source)
    # (leaving some room for the result)
    _coconut_where_room_0 = _shutil.get_terminal_size().columns - 20 if _coconut_where_tricks_0 else _sys.maxsize  #336 (line in Coconut source)
    _coconut_where_width_0 = min(_alignment(options, tree), _coconut_where_room_0)  #337 (line in Coconut source)


    return _coconut_tail_call_of(foldTestTree0(lambda level: Skip(), trivialFold._replace(  #320 (line in Coconut source)
        foldSingle=lambda _options, name, _test: _coconut_partial(_test_output,  #321 (line in Coconut source)
            colors,  #322 (line in Coconut source)
            _coconut_where_tricks_0,  #323 (line in Coconut source)
            lookupOption(MinDurationToReport, options).minDurationMicros,  #324 (line in Coconut source)
            _coconut_where_width_0,  #325 (line in Coconut source)
            name),  #326 (line in Coconut source)
        foldGroup=lambda _options, name, outputs: lambda level: PrintHeading(  #328 (line in Coconut source)
            name,  #329 (line in Coconut source)
            _write(f"{_indent(level)}{name}\n"),  #330 (line in Coconut source)
            reduce(mappend, [f(level + 1) for f in outputs], Skip()))),  #331 (line in Coconut source)
        options, tree))(0)  #333 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildTestOutput)  #316 (line in Coconut source)


def _test_output(  #340 (line in Coconut source)
    colors: bool,  #341 (line in Coconut source)
    tricks: bool,  #342 (line in Coconut source)
    min_micros: int,  #343 (line in Coconut source)
    width: int,  #344 (line in Coconut source)
    name: str,  #345 (line in Coconut source)
    level: int  #346 (line in Coconut source)
    ) -> TestOutput:  #347 (line in Coconut source)
    title = f"{_indent(level)}{name}: ".ljust(width + 2)  #348 (line in Coconut source)
    restart = _clear_line + title if tricks else ""  #349 (line in Coconut source)

    @_coconut_tco  #351 (line in Coconut source)
    def styled(style: ConsoleFormat, text: str) -> IO[Unit]:  #351 (line in Coconut source)
        return _coconut_tail_call_of(withConsoleFormat)(  #351 (line in Coconut source)
            colors, style, _write(text))  #352 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(styled, None, lambda: {"ConsoleFormat": lambda: ConsoleFormat, "str": lambda: str, "IO": lambda: IO, "Unit": lambda: Unit})  #351 (line in Coconut source)


    @_coconut_tco  #355 (line in Coconut source)
    def print_progress(progress: Progress) -> IO[Unit]:  #355 (line in Coconut source)
        if (tricks and progress != emptyProgress):  #357 (line in Coconut source)
            return _coconut_tail_call_of((seqM))((seqM)(_write(restart), styled(infoOkFormat, _progress_text(progress))), _flush)  #356 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #358 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(print_progress, None, lambda: {"Progress": lambda: Progress, "IO": lambda: IO, "Unit": lambda: Unit})  #355 (line in Coconut source)


    @do  #360 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Result": lambda: not TYPE_CHECKING and Result, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #361 (line in Coconut source)
    async def print_result(result: Result) -> IO[Unit]:  #361 (line in Coconut source)
        style, info_style = _styles(result)  #362 (line in Coconut source)
        time = (  #363 (line in Coconut source)
            f" ({result.resultTime:.2f}s)"  #364 (line in Coconut source)
            if result.resultTime * 10**6 >= min_micros  #365 (line in Coconut source)
            else "")  #366 (line in Coconut source)
        await _write(restart)  #368 (line in Coconut source)
        await styled(style, result.resultShortDescription + time + "\n")  #369 (line in Coconut source)
        await when(result.resultDescription != "", styled(  #370 (line in Coconut source)
            info_style,  #371 (line in Coconut source)
            f"{_indent(level + 1)}{_format_description(level + 1, result.resultDescription)}\n"))  #372 (line in Coconut source)
        await result.resultDetailsPrinter.printDetails(level, _coconut_partial(withConsoleFormat, colors))  #374 (line in Coconut source)
        return _flush  #375 (line in Coconut source)


    return PrintTest(name, (seqM)(_write(title), _flush), print_progress, print_result)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_test_output)  #340 (line in Coconut source)


def _styles(result: Result) -> (_coconut.typing.Tuple[ConsoleFormat, ConsoleFormat]):  #380 (line in Coconut source)
    """The formats of a result's short description, and of its description."""  #381 (line in Coconut source)
    _coconut_case_match_to_1 = result.resultOutcome  #382 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #383 (line in Coconut source)
    if TYPE_CHECKING:  #383 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #383 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Success):  #383 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_1, Success, 'Success', 0)  # type: _coconut_matched_fields  #383 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #383 (line in Coconut source)
            _coconut_case_match_check_1 = True  #383 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #383 (line in Coconut source)
        return (okFormat, infoOkFormat)  #383 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #384 (line in Coconut source)
        if TYPE_CHECKING:  #384 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #384 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Failure):  #384 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_1, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #384 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #384 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_temp_16[0]  #384 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, TestDepFailed):  #384 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, TestDepFailed, 'TestDepFailed', 0)  # type: _coconut_matched_fields  #384 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #384 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #384 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #384 (line in Coconut source)
            return (skippedFormat, infoFailFormat)  #384 (line in Coconut source)
    return (failFormat, infoFailFormat)  #385 (line in Coconut source)


# Printing it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_styles)  #380 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def _until_done(  #391 (line in Coconut source)
    status: TVar[T.Any],  #392 (line in Coconut source)
    printProgress: _coconut.typing.Callable[[Progress], IO[T.Any]]  #393 (line in Coconut source)
    ) -> IO[Result]:  #394 (line in Coconut source)
    """Waits for a test's result, printing its progress."""  #395 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda old: (bind)(patiently(atomically((bind)(readTVar(status), _coconut_partial(_news, old)))),  #396 (line in Coconut source)
        (_coconut_lambda_partial(either,  #397 (line in Coconut source)
            lambda progress: (fmap)(const(Left(progress)), printProgress(progress)),  #398 (line in Coconut source)
            _coconut_base_compose(Right, (pure, 0, False)))))  #399 (line in Coconut source)
        , emptyProgress)  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_done)  #391 (line in Coconut source)


if TYPE_CHECKING:  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    def _news(old: Progress, status: Status) -> STM[Either[Progress, Result]]:  #404 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Executing, 'Executing', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Done, 'Done', 1)  # type: _coconut_matched_fields  #407 (line in Coconut source)
        if _coconut.isinstance(status, Executing):  #406 (line in Coconut source)
            progress = _coconut.data_fields_tuple(_coconut.fields_of(Executing)(status))[0]  #406 (line in Coconut source)
            if progress != old:  #406 (line in Coconut source)
                return pure(Left(progress))  #406 (line in Coconut source)
        if _coconut.isinstance(status, Done):  #407 (line in Coconut source)
            result = _coconut.data_fields_tuple(_coconut.fields_of(Done)(status))[0]  #407 (line in Coconut source)
            return pure(Right(result))  #407 (line in Coconut source)
        return retry  #408 (line in Coconut source)


else:  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    @_coconut_match_params('2 old, status', {"old": 'Progress', "status": 'Status', "return": 'STM[Either[Progress, Result]]'})  #404 (line in Coconut source)
    def _news(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #404 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #404 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #404 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #404 (line in Coconut source)
        if not _coconut_match_check_1:  #406 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("old" not in _coconut_match_kwargs):  #406 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[0]  #406 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #406 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Executing):  #406 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Executing, 'Executing', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #406 (line in Coconut source)
                        _coconut_match_set_name_progress = _coconut_match_temp_20[0]  #406 (line in Coconut source)
                        if not _coconut_match_kwargs:  #406 (line in Coconut source)
                            _coconut_match_check_1 = True  #406 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #406 (line in Coconut source)
                        _coconut_match_check_1 = None  #406 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_19, Executing, 'Executing', 1, ())  #406 (line in Coconut source)
            if _coconut_match_check_1:  #406 (line in Coconut source)
                old = _coconut_match_set_name_old  #406 (line in Coconut source)
                progress = _coconut_match_set_name_progress  #406 (line in Coconut source)
                if progress != old:  #406 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(Left(progress))  #406 (line in Coconut source)
                else:  #406 (line in Coconut source)
                    _coconut_match_check_1 = False  #406 (line in Coconut source)

        if not _coconut_match_check_1:  #407 (line in Coconut source)
            if _coconut_match_args_len == 2:  #407 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #407 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Done):  #407 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Done, 'Done', 1)  # type: _coconut_matched_fields  #407 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #407 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_22[0]  #407 (line in Coconut source)
                        if not _coconut_match_kwargs:  #407 (line in Coconut source)
                            _coconut_match_check_1 = True  #407 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #407 (line in Coconut source)
                        _coconut_match_check_1 = None  #407 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_21, Done, 'Done', 1, ())  #407 (line in Coconut source)
            if _coconut_match_check_1:  #407 (line in Coconut source)
                result = _coconut_match_set_name_result  #407 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Right(result))  #407 (line in Coconut source)

        if not _coconut_match_check_1:  #408 (line in Coconut source)
            if _coconut_match_args_len == 2:  #408 (line in Coconut source)
                if not _coconut_match_kwargs:  #408 (line in Coconut source)
                    _coconut_match_check_1 = True  #408 (line in Coconut source)
            if _coconut_match_check_1:  #408 (line in Coconut source)

                return retry  #408 (line in Coconut source)



        if not _coconut_match_check_1:  #404 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _news', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #404 (line in Coconut source)




if TYPE_CHECKING:  #411 (line in Coconut source)
    _FoldTest = _coconut.TypeAliasType("_FoldTest", '_coconut.typing.Callable[[str, IO[T.Any], IO[Result], _coconut.typing.Callable[[Result], IO[T.Any]]], T.Any]')  # type: _coconut.typing.TypeAlias  #411 (line in Coconut source)
else:  #411 (line in Coconut source)
    _FoldTest = _coconut_type_alias('_FoldTest', '_coconut.typing.Callable[[str, IO[T.Any], IO[Result], _coconut.typing.Callable[[Result], IO[T.Any]]], T.Any]', _coconut.globals())  #411 (line in Coconut source)



@_coconut_tco  #414 (line in Coconut source)
def foldTestOutput(  #414 (line in Coconut source)
    foldTest: _FoldTest,  #415 (line in Coconut source)
    foldHeading: _coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any],  #416 (line in Coconut source)
    empty: T.Any,  #417 (line in Coconut source)
    output: TestOutput,  #418 (line in Coconut source)
    statuses: StatusMap  #419 (line in Coconut source)
    ) -> T.Any:  #420 (line in Coconut source)
    """
    foldTestOutput :: Monoid b => (String -> IO () -> IO Result -> (Result -> IO ()) -> b) -> (String -> IO () -> b -> b) -> TestOutput -> StatusMap -> b
    -- what's to be done for each test and heading, given how to print it and
    --  how to wait for the result; empty is the monoid's mempty
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(_fold_output)(foldTest, foldHeading, empty, iter(statuses.values()), output)  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldTestOutput)  #414 (line in Coconut source)


if TYPE_CHECKING:  #429 (line in Coconut source)
    @_coconut_tco  #429 (line in Coconut source)
    def _fold_output(test: _FoldTest, heading: _coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any], empty: T.Any, statuses: T.Iterator[TVar[T.Any]], output: TestOutput) -> T.Any:  #429 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #429 (line in Coconut source)
            if _coconut.isinstance(output, PrintTest) or _coconut.isinstance(output, PrintHeading) or _coconut.isinstance(output, Skip) or _coconut.isinstance(output, Seq):  #429 (line in Coconut source)
                pass  #429 (line in Coconut source)
            else:  #429 (line in Coconut source)
                _coconut.match_must_be_total(output)  #429 (line in Coconut source)
        if _coconut.isinstance(output, PrintTest):  #437 (line in Coconut source)
            _coconut_case_name_2 = output.name  #437 (line in Coconut source)
            _coconut_case_start_0 = output.printName  #437 (line in Coconut source)
            progress = output.printProgress  #437 (line in Coconut source)
            end = output.printResult  #437 (line in Coconut source)
            return test(_coconut_case_name_2, _coconut_case_start_0, _until_done(next(statuses), progress), end)  #438 (line in Coconut source)
        if _coconut.isinstance(output, PrintHeading):  #439 (line in Coconut source)
            _coconut_case_name_3 = output.name  #439 (line in Coconut source)
            _coconut_case_start_1 = output.printHeading  #439 (line in Coconut source)
            body = output.body  #439 (line in Coconut source)
            return heading(_coconut_case_name_3, _coconut_case_start_1, _fold_output(test, heading, empty, statuses, body))  #440 (line in Coconut source)
        if _coconut.isinstance(output, Skip):  #441 (line in Coconut source)
            return empty  #441 (line in Coconut source)
        if _coconut.isinstance(output, Seq):  #442 (line in Coconut source)
            a = output.first  #442 (line in Coconut source)
            b = output.second  #442 (line in Coconut source)
            first = _fold_output(test, heading, empty, statuses, a)  #443 (line in Coconut source)
            return (mappend)(first, _fold_output(test, heading, empty, statuses, b))  #444 (line in Coconut source)


        raise _coconut.NotImplementedError  #429 (line in Coconut source)
else:  #429 (line in Coconut source)
    @_coconut_tco  #429 (line in Coconut source)
    @_coconut_match_params('5 test, heading, empty, statuses, output', {"test": '_FoldTest', "heading": '_coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any]', "empty": 'T.Any', "statuses": 'T.Iterator[TVar[T.Any]]', "output": 'TestOutput', "return": 'T.Any'})  #429 (line in Coconut source)
    def _fold_output(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #429 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #429 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #429 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #429 (line in Coconut source)
        if not _coconut_match_check_2:  #437 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("test" not in _coconut_match_kwargs) and ("statuses" not in _coconut_match_kwargs):  #437 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_args[0]  #437 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_match_args[3]  #437 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[4]  #437 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, PrintTest):  #437 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is PrintTest and _coconut.len(_coconut_match_temp_23) == 4 else _coconut_match_data_fields(_coconut_match_temp_23, PrintTest, 'PrintTest', 4)  #437 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #437 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[0]  #437 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_24[1]  #437 (line in Coconut source)
                        _coconut_match_set_name_progress = _coconut_match_temp_24[2]  #437 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_24[3]  #437 (line in Coconut source)
                        if not _coconut_match_kwargs:  #437 (line in Coconut source)
                            _coconut_match_check_2 = True  #437 (line in Coconut source)
            if _coconut_match_check_2:  #437 (line in Coconut source)
                test = _coconut_match_set_name_test  #437 (line in Coconut source)
                statuses = _coconut_match_set_name_statuses  #437 (line in Coconut source)
                name = _coconut_match_set_name_name  #437 (line in Coconut source)
                start = _coconut_match_set_name_start  #437 (line in Coconut source)
                progress = _coconut_match_set_name_progress  #437 (line in Coconut source)
                end = _coconut_match_set_name_end  #437 (line in Coconut source)

                return _coconut_tail_call_of(test)(name, start, _until_done(next(statuses), progress), end)  #438 (line in Coconut source)

        if not _coconut_match_check_2:  #439 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("test" not in _coconut_match_kwargs) and ("heading" not in _coconut_match_kwargs) and ("empty" not in _coconut_match_kwargs) and ("statuses" not in _coconut_match_kwargs):  #439 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_args[0]  #439 (line in Coconut source)
                _coconut_match_set_name_heading = _coconut_match_args[1]  #439 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #439 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_match_args[3]  #439 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[4]  #439 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, PrintHeading):  #439 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is PrintHeading and _coconut.len(_coconut_match_temp_25) == 3 else _coconut_match_data_fields(_coconut_match_temp_25, PrintHeading, 'PrintHeading', 3)  #439 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #439 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_26[0]  #439 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_26[1]  #439 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_26[2]  #439 (line in Coconut source)
                        if not _coconut_match_kwargs:  #439 (line in Coconut source)
                            _coconut_match_check_2 = True  #439 (line in Coconut source)
            if _coconut_match_check_2:  #439 (line in Coconut source)
                test = _coconut_match_set_name_test  #439 (line in Coconut source)
                heading = _coconut_match_set_name_heading  #439 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #439 (line in Coconut source)
                statuses = _coconut_match_set_name_statuses  #439 (line in Coconut source)
                name = _coconut_match_set_name_name  #439 (line in Coconut source)
                start = _coconut_match_set_name_start  #439 (line in Coconut source)
                body = _coconut_match_set_name_body  #439 (line in Coconut source)

                return _coconut_tail_call_of(heading)(name, start, _fold_output(test, heading, empty, statuses, body))  #440 (line in Coconut source)

        if not _coconut_match_check_2:  #441 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("empty" not in _coconut_match_kwargs):  #441 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #441 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[4]  #441 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Skip):  #441 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Skip and _coconut.len(_coconut_match_temp_27) == 0 else _coconut_match_data_fields(_coconut_match_temp_27, Skip, 'Skip', 0)  #441 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #441 (line in Coconut source)
                        if not _coconut_match_kwargs:  #441 (line in Coconut source)
                            _coconut_match_check_2 = True  #441 (line in Coconut source)
            if _coconut_match_check_2:  #441 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #441 (line in Coconut source)

                return empty  #441 (line in Coconut source)

        if not _coconut_match_check_2:  #442 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("test" not in _coconut_match_kwargs) and ("heading" not in _coconut_match_kwargs) and ("empty" not in _coconut_match_kwargs) and ("statuses" not in _coconut_match_kwargs):  #442 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_args[0]  #442 (line in Coconut source)
                _coconut_match_set_name_heading = _coconut_match_args[1]  #442 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #442 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_match_args[3]  #442 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[4]  #442 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Seq):  #442 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Seq and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, Seq, 'Seq', 2)  #442 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #442 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_30[0]  #442 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_30[1]  #442 (line in Coconut source)
                        if not _coconut_match_kwargs:  #442 (line in Coconut source)
                            _coconut_match_check_2 = True  #442 (line in Coconut source)
            if _coconut_match_check_2:  #442 (line in Coconut source)
                test = _coconut_match_set_name_test  #442 (line in Coconut source)
                heading = _coconut_match_set_name_heading  #442 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #442 (line in Coconut source)
                statuses = _coconut_match_set_name_statuses  #442 (line in Coconut source)
                a = _coconut_match_set_name_a  #442 (line in Coconut source)
                b = _coconut_match_set_name_b  #442 (line in Coconut source)

                first = _fold_output(test, heading, empty, statuses, a)  #443 (line in Coconut source)
                return _coconut_tail_call_of((mappend))(first, _fold_output(test, heading, empty, statuses, b))  #444 (line in Coconut source)



        if _coconut_match_check_2 is False:  #429 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fold_output', _coconut_match_args, _coconut_match_kwargs)  #429 (line in Coconut source)




class _Printing(_coconut.NamedTuple("_Printing", [("run", 'IO[T.Any]'), ("hasTests", 'bool')])):  #447 (line in Coconut source)
    """How to print part of a tree, and whether there are any tests in it."""  #448 (line in Coconut source)

    __slots__ = ()  #447 (line in Coconut source)
    _coconut_is_data = True  #447 (line in Coconut source)
    __match_args__ = ('run', 'hasTests')  #447 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #447 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #447 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #447 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #447 (line in Coconut source)
    def __eq__(self, other):  #447 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #447 (line in Coconut source)
    def __hash__(self):  #447 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #447 (line in Coconut source)
    if not TYPE_CHECKING:  #447 (line in Coconut source)
        run: IO[T.Any]  #447 (line in Coconut source)
        hasTests: bool  #447 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #447 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #447 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #447 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #447 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #447 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run, hasTests,) = _coconut.data_field_getters(2)  #447 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #447 (line in Coconut source)
    def __new__(cls, run: IO[T.Any], hasTests: bool=True):  #447 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (run, hasTests))  #447 (line in Coconut source)
    if not TYPE_CHECKING:  #447 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #447 (line in Coconut source)
        _field_defaults = {"hasTests": __new__.__defaults__[0]}  #447 (line in Coconut source)

    def __mappend__(self, other: _Printing) -> _Printing:  #450 (line in Coconut source)
        return _Printing((seqM)(self.run, other.run), self.hasTests or other.hasTests)  #451 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run', 'hasTests'))  #451 (line in Coconut source)

def _console_output(output: TestOutput, statuses: StatusMap) -> IO[T.Any]:  #454 (line in Coconut source)
    _coconut_where_nothing_printed_0 = _Printing(IO.__pure__(()), False)  #462 (line in Coconut source)


    return foldTestOutput(  #455 (line in Coconut source)
        lambda _, start, result, end: _Printing((bind)((seqM)(start, result), end)),  #456 (line in Coconut source)
        lambda _, heading, body: _Printing(  #457 (line in Coconut source)
            (seqM)(heading, body.run), True  #458 (line in Coconut source)
        ) if body.hasTests else  #459 (line in Coconut source)
        _coconut_where_nothing_printed_0, _coconut_where_nothing_printed_0, output, statuses  #460 (line in Coconut source)
        ).run  #461 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_console_output)  #454 (line in Coconut source)


class _Hiding(_coconut.NamedTuple("_Hiding", [("run", 'IO[bool]')])):  #465 (line in Coconut source)
    """Prints part of a tree without its successes, saying whether there were any failures."""  #466 (line in Coconut source)

    __slots__ = ()  #465 (line in Coconut source)
    _coconut_is_data = True  #465 (line in Coconut source)
    __match_args__ = ('run',)  #465 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #465 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #465 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #465 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #465 (line in Coconut source)
    def __eq__(self, other):  #465 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #465 (line in Coconut source)
    def __hash__(self):  #465 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #465 (line in Coconut source)
    if not TYPE_CHECKING:  #465 (line in Coconut source)
        run: IO[bool]  #465 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #465 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #465 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #465 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #465 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #465 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #465 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #465 (line in Coconut source)

    def __mappend__(self, other: _Hiding) -> _Hiding:  #468 (line in Coconut source)
        return _Hiding((bind)(self.run, (lambda a: (fmap)(lambda b: a or b, other.run))))  #469 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #469 (line in Coconut source)

def _output_hiding_successes(output: TestOutput, statuses: StatusMap) -> IO[T.Any]:  #472 (line in Coconut source)
    """Prints everything, and then clears the successes."""  #473 (line in Coconut source)
    return foldTestOutput(  #474 (line in Coconut source)
        lambda _, start, result, end: _Hiding((bind)((seqM)(start, result), (lambda r:  #475 (line in Coconut source)
        (fmap)(const(not resultSuccessful(r)), (  #477 (line in Coconut source)
            _write(_clear_line) if resultSuccessful(r) else end(r)))))),  #476 (line in Coconut source)
        lambda _, heading, body: _Hiding((bind)((seqM)(heading, body.run), (lambda failed:  #478 (line in Coconut source)
        (fmap)(const(failed), (  #480 (line in Coconut source)
            pure(()) if failed else _write("\x1b[1F" + _clear_line)))))),  #479 (line in Coconut source)
        _Hiding(IO.__pure__(False)), output, statuses  #481 (line in Coconut source)
        ).run  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_output_hiding_successes)  #472 (line in Coconut source)


class _Streaming(_coconut.NamedTuple("_Streaming", [("run", '_coconut.typing.Callable[[_coconut.typing.Sequence[IO[T.Any]]], IO[_coconut.typing.Sequence[IO[T.Any]]]]')])):  #485 (line in Coconut source)
    """Prints part of a tree, given the headings that haven't been printed yet, for those that still haven't been."""  #486 (line in Coconut source)

    __slots__ = ()  #485 (line in Coconut source)
    _coconut_is_data = True  #485 (line in Coconut source)
    __match_args__ = ('run',)  #485 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #485 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #485 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #485 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #485 (line in Coconut source)
    def __eq__(self, other):  #485 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #485 (line in Coconut source)
    def __hash__(self):  #485 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #485 (line in Coconut source)
    if not TYPE_CHECKING:  #485 (line in Coconut source)
        run: _coconut.typing.Callable[[_coconut.typing.Sequence[IO[T.Any]]], IO[_coconut.typing.Sequence[IO[T.Any]]]]  #485 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #485 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #485 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #485 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #485 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #485 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #485 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #485 (line in Coconut source)

    def __mappend__(self, other: _Streaming) -> _Streaming:  #488 (line in Coconut source)
        return _Streaming(lambda headings: (bind)(self.run(headings), other.run))  #489 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #489 (line in Coconut source)

@_coconut_tco  #492 (line in Coconut source)
def _stream_hiding_successes(output: TestOutput, statuses: StatusMap) -> IO[T.Any]:  #492 (line in Coconut source)
    """Prints each failure, after the headings above it that haven't been printed."""  #493 (line in Coconut source)
    return _coconut_tail_call_of(foldTestOutput(  #494 (line in Coconut source)
        lambda _, start, result, end: _Streaming(lambda headings: (bind)(result, (lambda r: (  #495 (line in Coconut source)
            IO.__pure__(headings) if resultSuccessful(r) else (  #496 (line in Coconut source)
                (fmap)(const(()), reduce(seqM, [*headings, start, end(r)]))))))),  #497 (line in Coconut source)
        lambda _, heading, body: _Streaming(lambda headings:  #500 (line in Coconut source)
            # (if nothing in it was printed, then its own heading wasn't either)
            ((fmap)(lambda left: left[:len(headings)], body.run([*headings, heading])))),  #502 (line in Coconut source)
        _Streaming(IO.__pure__), output, statuses  #504 (line in Coconut source)
        ).run)(())  #505 (line in Coconut source)


# Statistics:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_hiding_successes)  #492 (line in Coconut source)


class Statistics(_coconut.NamedTuple("Statistics", [("statTotal", 'int'), ("statFailures", 'int')])):  #511 (line in Coconut source)
    """
    data Statistics = Statistics {statTotal :: Int, statFailures :: Int}
    -- a Monoid
    """  #515 (line in Coconut source)

    __slots__ = ()  #511 (line in Coconut source)
    _coconut_is_data = True  #511 (line in Coconut source)
    __match_args__ = ('statTotal', 'statFailures')  #511 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #511 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #511 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #511 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #511 (line in Coconut source)
    def __eq__(self, other):  #511 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #511 (line in Coconut source)
    def __hash__(self):  #511 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #511 (line in Coconut source)
    if not TYPE_CHECKING:  #511 (line in Coconut source)
        statTotal: int  #511 (line in Coconut source)
        statFailures: int  #511 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #511 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #511 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #511 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #511 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #511 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (statTotal, statFailures,) = _coconut.data_field_getters(2)  #511 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #511 (line in Coconut source)

    def __mappend__(self, other: Statistics) -> Statistics:  #517 (line in Coconut source)
        return Statistics(  #518 (line in Coconut source)
            self.statTotal + other.statTotal, self.statFailures + other.statFailures)  #519 (line in Coconut source)


    @staticmethod  #522 (line in Coconut source)
    def __mempty__() -> Statistics:  #523 (line in Coconut source)
        return Statistics(0, 0)  #523 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('statTotal', 'statFailures'))  #523 (line in Coconut source)

@_coconut_tco  #526 (line in Coconut source)
def computeStatistics(statuses: StatusMap) -> IO[Statistics]:  #526 (line in Coconut source)
    """
    computeStatistics :: StatusMap -> IO Statistics
    -- waits for all of the tests
    """  #530 (line in Coconut source)
    return _coconut_tail_call_of(foldM)(  #531 (line in Coconut source)
        lambda total, status: (fmap)(  #532 (line in Coconut source)
            lambda result: (mappend)(total, Statistics(1, int(not resultSuccessful(result)))),  #533 (line in Coconut source)
        _until_done(status, const(IO.__pure__(())))),  #532 (line in Coconut source)
        Statistics(0, 0),  #535 (line in Coconut source)
        statuses.values())  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeStatistics)  #526 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def _statistics(colors: bool, stats: Statistics, ending: str) -> IO[Unit]:  #540 (line in Coconut source)
    if stats.statFailures:  #543 (line in Coconut source)
        return _coconut_tail_call_of(withConsoleFormat)(colors, failFormat, _write(  #541 (line in Coconut source)
            f"{stats.statFailures} out of {stats.statTotal} tests failed{ending}\n"))  #542 (line in Coconut source)
    return _coconut_tail_call_of(withConsoleFormat)(  #544 (line in Coconut source)
            colors, okFormat, _write(f"All {stats.statTotal} tests passed{ending}\n"))  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statistics)  #540 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def printStatistics(colors: bool, stats: Statistics, time: Time) -> IO[Unit]:  #550 (line in Coconut source)
    """
    printStatistics :: (?colors :: Bool) => Statistics -> Time -> IO ()
    """  #553 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_write("\n"), _statistics(colors, stats, f" ({time:.2f}s)"))  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printStatistics)  #550 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def printStatisticsNoTime(colors: bool, stats: Statistics) -> IO[Unit]:  #557 (line in Coconut source)
    """
    printStatisticsNoTime :: (?colors :: Bool) => Statistics -> IO ()
    """  #560 (line in Coconut source)
    return _coconut_tail_call_of(_statistics)(colors, stats, "")  #561 (line in Coconut source)


# The reporter:


#: consoleTestReporterOptions :: [OptionDescription]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(printStatisticsNoTime)  #557 (line in Coconut source)


consoleTestReporterOptions = [  #568 (line in Coconut source)
    Option(Quiet),  #569 (line in Coconut source)
    Option(HideSuccesses),  #570 (line in Coconut source)
    Option(MinDurationToReport),  #571 (line in Coconut source)
    Option(UseColor),  #572 (line in Coconut source)
    Option(AnsiTricks)]  #573 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def consoleTestReporterWithHook(hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]]) -> Ingredient:  #577 (line in Coconut source)
    """
    consoleTestReporterWithHook :: ([TestName] -> Result -> IO Result) -> Ingredient
    -- consoleTestReporter, with something that can change the results before
    --  they're printed, given the test's name and those of its groups, from
    --  the inside out
    """  #583 (line in Coconut source)
    return _coconut_tail_call_of(TestReporter)(  #584 (line in Coconut source)
        consoleTestReporterOptions,  #585 (line in Coconut source)
        lambda options, tree: Just(_coconut_partial(_report, hook, options, tree)))  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consoleTestReporterWithHook)  #577 (line in Coconut source)


@do  #590 (line in Coconut source)
@_coconut_lazy_annotated  #591 (line in Coconut source)
async def _report(  #591 (line in Coconut source)
    hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]],  #592 (line in Coconut source)
    options: OptionSet,  #593 (line in Coconut source)
    tree: TestTree,  #594 (line in Coconut source)
    statuses: StatusMap  #595 (line in Coconut source)
    ) -> IO[_coconut.typing.Callable[[Time], IO[bool]]]:  #596 (line in Coconut source)
    is_terminal = await IO(  #597 (line in Coconut source)
        lambda: _sys.stdout.isatty() and _os.environ.get("TERM") != "dumb")  #598 (line in Coconut source)
    colors = useColor(  #600 (line in Coconut source)
        lookupOption(UseColor, options), is_terminal and "NO_COLOR" not in _os.environ)  #601 (line in Coconut source)
    used = changeOption(  #603 (line in Coconut source)
        AnsiTricks, lambda old: AnsiTricks(old.getAnsiTricks and is_terminal), options)  #604 (line in Coconut source)
    tricks = lookupOption(AnsiTricks, used).getAnsiTricks  #606 (line in Coconut source)

    @do  #608 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Time": lambda: not TYPE_CHECKING and Time, "IO": lambda: not TYPE_CHECKING and IO, "bool": lambda: not TYPE_CHECKING and bool})  #609 (line in Coconut source)
    async def finish(time: Time) -> IO[bool]:  #609 (line in Coconut source)
        stats = await computeStatistics(statuses)  #610 (line in Coconut source)
        await when(not quiet, printStatistics(colors, stats, time))  #611 (line in Coconut source)
        return pure(stats.statFailures == 0)  #612 (line in Coconut source)


    quiet = lookupOption(Quiet, options).isQuiet  #614 (line in Coconut source)
    if quiet:  #615 (line in Coconut source)
        # (finish waits for the tests, but they'd be stopped before then)
        await computeStatistics(statuses)  #617 (line in Coconut source)
    else:  #618 (line in Coconut source)
        show_all = _printer(lookupOption(HideSuccesses, options).isHiding, tricks)  #619 (line in Coconut source)
        printing = show_all(  #620 (line in Coconut source)
            applyHook(hook, buildTestOutput(colors, used, tree)), statuses)  #621 (line in Coconut source)
        await (  #623 (line in Coconut source)
            (finally_)(  #626 (line in Coconut source)
            (seqM)(  #625 (line in Coconut source)
            _write("\x1b[?25l"),  #624 (line in Coconut source)
            printing),  #625 (line in Coconut source)
            ((seqM)(_write("\x1b[?25h"), _flush)))  #626 (line in Coconut source)
            if tricks  #627 (line in Coconut source)
            else printing)  #628 (line in Coconut source)
    return pure(finish)  #630 (line in Coconut source)



def _printer(hiding: bool, tricks: bool) -> _coconut.typing.Callable[[TestOutput, StatusMap], IO[T.Any]]:  #633 (line in Coconut source)
    return (_console_output  #634 (line in Coconut source)
        if not hiding  #635 (line in Coconut source)
        else _output_hiding_successes  #636 (line in Coconut source)
        if tricks  #637 (line in Coconut source)
        else _stream_hiding_successes)  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_printer)  #633 (line in Coconut source)


@_coconut_tco  #642 (line in Coconut source)
def _with_pattern(  #642 (line in Coconut source)
    tests: _coconut.typing.Sequence[TestName],  #643 (line in Coconut source)
    pattern: Maybe[Expr],  #644 (line in Coconut source)
    names: _coconut.typing.Sequence[TestName],  #645 (line in Coconut source)
    result: Result  #646 (line in Coconut source)
    ) -> Result:  #647 (line in Coconut source)
    """A failure, with a pattern that selects only that test (if there are others)."""  #648 (line in Coconut source)
    _coconut_where_only_0 = _narrowed(  #654 (line in Coconut source)
        [test for test in tests if names[0] in test], names[0], names[1:])  #655 (line in Coconut source)
    _coconut_where_quoted_0 = printAwkExpr(reduce(And, [*pattern, _coconut_where_only_0])).replace("'", "'\\''")  #657 (line in Coconut source)


    if resultSuccessful(result) or len(tests) == 1:  #649 (line in Coconut source)
        return result  #649 (line in Coconut source)
    return _coconut_tail_call_of(result._replace)(  #649 (line in Coconut source)
        resultDescription=f"{result.resultDescription}\nUse -p '{_coconut_where_quoted_0}' to rerun this test only.".lstrip(  #650 (line in Coconut source)
            "\n"))  #651 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_pattern)  #642 (line in Coconut source)


if TYPE_CHECKING:  #660 (line in Coconut source)
    @_coconut_tco  #660 (line in Coconut source)
    def _narrowed(tests: _coconut.typing.Sequence[TestName], name: str, groups: _coconut.typing.Sequence[TestName]) -> Expr:  #660 (line in Coconut source)
        """What selects a test, adding the groups that it's in to its name for as long as there are others."""  #660 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((tests,)))  #663 (line in Coconut source)
        if _coconut.isinstance(tests, _coconut.abc.Sequence) and not _coconut.isinstance(tests, (_coconut.str, _coconut.bytes)) and _coconut.len(tests) == 1:  #663 (line in Coconut source)
            return ERE(name)  #663 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((groups,)))  #664 (line in Coconut source)
        if _coconut.isinstance(groups, _coconut.abc.Sequence) and not _coconut.isinstance(groups, (_coconut.str, _coconut.bytes)) and _coconut.len(groups) == 0:  #664 (line in Coconut source)
            return EQ(Field(IntLit(0)), StringLit(name))  #664 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((groups,)))  #665 (line in Coconut source)
        _coconut_case_item_0 = groups  #665 (line in Coconut source)
        if _coconut.bool():  #665 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #665 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #665 (line in Coconut source)
            group = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #665 (line in Coconut source)
            _coconut_case_groups_0 = _coconut.list(_coconut_case_item_0)[1:]  #665 (line in Coconut source)
            longer = f"{group}.{name}"  #666 (line in Coconut source)
            return _narrowed([test for test in tests if longer in test], longer, _coconut_case_groups_0)  #667 (line in Coconut source)


        #: consoleTestReporter :: Ingredient
        #: -- prints the results in the terminal
        raise _coconut.NotImplementedError  #660 (line in Coconut source)
else:  #660 (line in Coconut source)
    @_coconut_tco  #660 (line in Coconut source)
    @_coconut_match_params('3 tests, name, groups', {"tests": '_coconut.typing.Sequence[TestName]', "name": 'str', "groups": '_coconut.typing.Sequence[TestName]', "return": 'Expr'})  #660 (line in Coconut source)
    def _narrowed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #660 (line in Coconut source)
        """What selects a test, adding the groups that it's in to its name for as long as there are others."""  #660 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #660 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #660 (line in Coconut source)
        while True:  #660 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #660 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #660 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #660 (line in Coconut source)
            if not _coconut_match_check_3:  #663 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs):  #663 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #663 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[1]  #663 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 1):  #663 (line in Coconut source)
                        if not _coconut_match_kwargs:  #663 (line in Coconut source)
                            _coconut_match_check_3 = True  #663 (line in Coconut source)
                if _coconut_match_check_3:  #663 (line in Coconut source)
                    name = _coconut_match_set_name_name  #663 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #663 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([_], name, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #663 (line in Coconut source)

                    return _coconut_tail_call_of(ERE)(name)  #663 (line in Coconut source)

            if not _coconut_match_check_3:  #664 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs):  #664 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[1]  #664 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2]  #664 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 0):  #664 (line in Coconut source)
                        if not _coconut_match_kwargs:  #664 (line in Coconut source)
                            _coconut_match_check_3 = True  #664 (line in Coconut source)
                if _coconut_match_check_3:  #664 (line in Coconut source)
                    name = _coconut_match_set_name_name  #664 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #664 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, name, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #664 (line in Coconut source)

                    return _coconut_tail_call_of(EQ)(Field(IntLit(0)), StringLit(name))  #664 (line in Coconut source)

            if not _coconut_match_check_3:  #665 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tests" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #665 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[2]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable)):  #665 (line in Coconut source)
                        _coconut_match_set_name_tests = _coconut_match_args[0]  #665 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_args[1]  #665 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut.list(_coconut_match_args[2])  #665 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_33) >= 1:  #665 (line in Coconut source)
                            _coconut_match_set_name_group = _coconut_match_temp_33[0]  #665 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_33[1:]  #665 (line in Coconut source)
                            _coconut_match_set_name_groups = _coconut_match_temp_34  #665 (line in Coconut source)
                            if not _coconut_match_kwargs:  #665 (line in Coconut source)
                                _coconut_match_check_3 = True  #665 (line in Coconut source)
                if _coconut_match_check_3:  #665 (line in Coconut source)
                    tests = _coconut_match_set_name_tests  #665 (line in Coconut source)
                    name = _coconut_match_set_name_name  #665 (line in Coconut source)
                    group = _coconut_match_set_name_group  #665 (line in Coconut source)
                    groups = _coconut_match_set_name_groups  #665 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types))):  #665 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tests, name, [group, *groups])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #665 (line in Coconut source)

                    longer = f"{group}.{name}"  #666 (line in Coconut source)
                    try:  #667 (line in Coconut source)
                        _coconut_tre_check_0 = _narrowed is _coconut_recursive_func_0  #667 (line in Coconut source)
                    except _coconut.NameError:  #667 (line in Coconut source)
                        _coconut_tre_check_0 = False  #667 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #667 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0([test for test in tests if longer in test], longer, groups)  #667 (line in Coconut source)
                        continue  #667 (line in Coconut source)
                    else:  #667 (line in Coconut source)
                        return _coconut_tail_call_of(_narrowed)([test for test in tests if longer in test], longer, groups)  #667 (line in Coconut source)






            if _coconut_match_check_3 is False:  #660 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _narrowed', _coconut_match_args, _coconut_match_kwargs)  #660 (line in Coconut source)
            return None  #660 (line in Coconut source)

    _coconut_recursive_func_0 = _narrowed  #660 (line in Coconut source)



consoleTestReporter = TestReporter(consoleTestReporterOptions, lambda options, tree: Just(_coconut_lambda_partial(_report,  #672 (line in Coconut source)
    lambda names, result: IO.__pure__(_with_pattern(  #673 (line in Coconut source)
        testsNames(options, tree), lookupOption(TestPattern, options).expr, names, result))  #674 (line in Coconut source)
    , options, tree)))  #675 (line in Coconut source)


__all__ = [  #679 (line in Coconut source)
    "Quiet",  #680 (line in Coconut source)
    "HideSuccesses",  #681 (line in Coconut source)
    "MinDurationToReport",  #682 (line in Coconut source)
    "UseColor",  #683 (line in Coconut source)
    "useColor",  #684 (line in Coconut source)
    "AnsiTricks",  #685 (line in Coconut source)
    "withConsoleFormat",  #686 (line in Coconut source)
    "TestOutput",  #687 (line in Coconut source)
    "applyHook",  #688 (line in Coconut source)
    "buildTestOutput",  #689 (line in Coconut source)
    "foldTestOutput",  #690 (line in Coconut source)
    "Statistics",  #691 (line in Coconut source)
    "computeStatistics",  #692 (line in Coconut source)
    "printStatistics",  #693 (line in Coconut source)
    "printStatisticsNoTime",  #694 (line in Coconut source)
    "consoleTestReporterOptions",  #695 (line in Coconut source)
    "consoleTestReporterWithHook",  #696 (line in Coconut source)
    "consoleTestReporter"]  #697 (line in Coconut source)
