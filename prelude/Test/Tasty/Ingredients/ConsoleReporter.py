#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2a473f7b

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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
from prelude.base.windows import write_report  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.base.types import either  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Control.Exception import finally_  #17 (line in Coconut source)
from prelude.Control.Monad import foldM  #18 (line in Coconut source)
from prelude.Control.Monad import when  #18 (line in Coconut source)
from prelude.Control.Monad.Extra import loopM  #19 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #20 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #20 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #20 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #20 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #20 (line in Coconut source)
from prelude.Options.Applicative import Parser  #21 (line in Coconut source)
from prelude.Options.Applicative import metavar  #21 (line in Coconut source)
from prelude.Options.Applicative import short  #21 (line in Coconut source)
from prelude.Test.Tasty.Core import Failure  #22 (line in Coconut source)
from prelude.Test.Tasty.Core import Progress  #22 (line in Coconut source)
from prelude.Test.Tasty.Core import Result  #22 (line in Coconut source)
from prelude.Test.Tasty.Core import Success  #22 (line in Coconut source)
from prelude.Test.Tasty.Core import TestDepFailed  #22 (line in Coconut source)
from prelude.Test.Tasty.Core import TestName  #22 (line in Coconut source)
from prelude.Test.Tasty.Core import TestTree  #22 (line in Coconut source)
from prelude.Test.Tasty.Core import Time  #22 (line in Coconut source)
from prelude.Test.Tasty.Core import emptyProgress  #22 (line in Coconut source)
from prelude.Test.Tasty.Core import foldTestTree0  #22 (line in Coconut source)
from prelude.Test.Tasty.Core import resultSuccessful  #22 (line in Coconut source)
from prelude.Test.Tasty.Core import trivialFold  #22 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import Ingredient  #35 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import TestReporter  #35 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ListTests import testsNames  #36 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #37 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #37 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #37 (line in Coconut source)
from prelude.Test.Tasty.Options import changeOption  #37 (line in Coconut source)
from prelude.Test.Tasty.Options import idm  #37 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #37 (line in Coconut source)
from prelude.Test.Tasty.Options import mkFlagCLParser  #37 (line in Coconut source)
from prelude.Test.Tasty.Options import mkOptionCLParser  #37 (line in Coconut source)
from prelude.Test.Tasty.Options import safeReadBool  #37 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import parseDuration  #48 (line in Coconut source)
from prelude.Test.Tasty.Patterns import TestPattern  #49 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Printer import printAwkExpr  #50 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import And  #51 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import EQ  #51 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import ERE  #51 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Expr  #51 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Field  #51 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import IntLit  #51 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import StringLit  #51 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import ConsoleFormat  #60 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import failFormat  #60 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import infoFailFormat  #60 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import infoOkFormat  #60 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import okFormat  #60 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import skippedFormat  #60 (line in Coconut source)
from prelude.Test.Tasty.Run import Done  #63 (line in Coconut source)
from prelude.Test.Tasty.Run import Executing  #63 (line in Coconut source)
from prelude.Test.Tasty.Run import Status  #63 (line in Coconut source)
from prelude.Test.Tasty.Run import StatusMap  #63 (line in Coconut source)
from prelude.Test.Tasty.Run import patiently  #63 (line in Coconut source)


# Options:


@deriving(Ord)  #69 (line in Coconut source)
class Quiet(_coconut.NamedTuple("Quiet", [("isQuiet", 'bool')]), IsOption):  #70 (line in Coconut source)
    """
    newtype Quiet = Quiet Bool
    """  #73 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('isQuiet',)  #70 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #70 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #70 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        isQuiet: bool  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isQuiet,) = _coconut.data_field_getters(1)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #70 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #70 (line in Coconut source)
        __iter_getitem__ = None  #70 (line in Coconut source)
    __optionName__ = "quiet"  #74 (line in Coconut source)
    __optionHelp__ = "Do not produce any output; indicate success only by the exit code"  #75 (line in Coconut source)

    @staticmethod  #77 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def __defaultValue__() -> Quiet:  #78 (line in Coconut source)
        return _coconut_tail_call_of(Quiet)(False)  #78 (line in Coconut source)


    @staticmethod  #80 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[Quiet]:  #81 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Quiet, safeReadBool(text))  #81 (line in Coconut source)


    @classmethod  #83 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #84 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(short("q"), Quiet(True))  #84 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isQuiet',))  #84 (line in Coconut source)

@deriving(Ord)  #87 (line in Coconut source)
class HideSuccesses(_coconut.NamedTuple("HideSuccesses", [("isHiding", 'bool')]), IsOption):  #88 (line in Coconut source)
    """
    newtype HideSuccesses = HideSuccesses Bool
    """  #91 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('isHiding',)  #88 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #88 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #88 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        isHiding: bool  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isHiding,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #88 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #88 (line in Coconut source)
        __iter_getitem__ = None  #88 (line in Coconut source)
    __optionName__ = "hide-successes"  #92 (line in Coconut source)
    __optionHelp__ = "Do not print tests that passed successfully"  #93 (line in Coconut source)

    @staticmethod  #95 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def __defaultValue__() -> HideSuccesses:  #96 (line in Coconut source)
        return _coconut_tail_call_of(HideSuccesses)(False)  #96 (line in Coconut source)


    @staticmethod  #98 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HideSuccesses]:  #99 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #99 (line in Coconut source)
            HideSuccesses,  #100 (line in Coconut source)
            safeReadBool(text))  #99 (line in Coconut source)


    @classmethod  #103 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #104 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(idm, HideSuccesses(True))  #104 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isHiding',))  #104 (line in Coconut source)

@deriving(Ord)  #107 (line in Coconut source)
class MinDurationToReport(_coconut.NamedTuple("MinDurationToReport", [("minDurationMicros", 'int')]), IsOption):  #108 (line in Coconut source)
    """
    newtype MinDurationToReport = MinDurationToReport {minDurationMicros :: Integer}
    """  #111 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('minDurationMicros',)  #108 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #108 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #108 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        minDurationMicros: int  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (minDurationMicros,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #108 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #108 (line in Coconut source)
        __iter_getitem__ = None  #108 (line in Coconut source)
    __optionName__ = "min-duration-to-report"  #112 (line in Coconut source)
    __optionHelp__ = (  #113 (line in Coconut source)
        "The minimum amount of time a test can take before tasty prints timing information"  #114 (line in Coconut source)
        + " (suffixes: ms,s,m,h; default: s)")  #115 (line in Coconut source)

    @staticmethod  #118 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def __defaultValue__() -> MinDurationToReport:  #119 (line in Coconut source)
        return _coconut_tail_call_of(MinDurationToReport)(10000)  #119 (line in Coconut source)


    @staticmethod  #121 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[MinDurationToReport]:  #122 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(MinDurationToReport, parseDuration(text))  #123 (line in Coconut source)


    @classmethod  #126 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #127 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("DURATION"))  #127 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('minDurationMicros',))  #127 (line in Coconut source)

@deriving(Ord)  #130 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('UseColor'))  #131 (line in Coconut source)
class _coconut_union_UseColor(_coconut.union_base, IsOption):  #131 (line in Coconut source)
    """
    data UseColor = Never | Always | Auto
    -- Auto is for only in a terminal
    """  #135 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    if TYPE_CHECKING:  #131 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Never], _coconut.typing.Type[Always], _coconut.typing.Type[Auto]], ...]]'  #131 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UseColor]]'  #131 (line in Coconut source)
    else:  #131 (line in Coconut source)
        _coconut_union_variants = ('Never', 'Always', 'Auto')  #131 (line in Coconut source)
    __optionName__ = "color"  #140 (line in Coconut source)
    __optionHelp__ = "When to use colored output"  #141 (line in Coconut source)

    @staticmethod  #143 (line in Coconut source)
    def __defaultValue__() -> UseColor:  #144 (line in Coconut source)
        return Auto()  #144 (line in Coconut source)


    @staticmethod  #146 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[UseColor]:  #147 (line in Coconut source)
        return next((  #148 (line in Coconut source)
                Just(x)  #150 (line in Coconut source)
                for x in (Never(), Always(), Auto())  #151 (line in Coconut source)
                if _shown(x) == text.lower()),  #152 (line in Coconut source)
            nothing)  #154 (line in Coconut source)


    @staticmethod  #157 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    def __showDefaultValue__(x: UseColor) -> Maybe[str]:  #158 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_shown(x))  #158 (line in Coconut source)


    @classmethod  #160 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #161 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(  #161 (line in Coconut source)
            cls, metavar("never|always|auto"))  #162 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #131 (line in Coconut source)
class Never(_coconut_union_UseColor, _coconut.collections.namedtuple("Never", ()), _coconut.union_variant, IsOption):  #136 (line in Coconut source)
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
        __reduce_ex__ = _coconut.object.__reduce_ex__  #136 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #136 (line in Coconut source)
        __iter_getitem__ = None  #136 (line in Coconut source)

class Always(_coconut_union_UseColor, _coconut.collections.namedtuple("Always", ()), _coconut.union_variant, IsOption):  #137 (line in Coconut source)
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
        __reduce_ex__ = _coconut.object.__reduce_ex__  #137 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #137 (line in Coconut source)
        __iter_getitem__ = None  #137 (line in Coconut source)

class Auto(_coconut_union_UseColor, _coconut.collections.namedtuple("Auto", ()), _coconut.union_variant, IsOption):  #138 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ()  #138 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #138 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #138 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #138 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #138 (line in Coconut source)
        __iter_getitem__ = None  #138 (line in Coconut source)

if TYPE_CHECKING:  #131 (line in Coconut source)
    UseColor: _coconut.typing.TypeAlias = Never | Always | Auto  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    _coconut_union_UseColor.__union_variants__ = (Never, Always, Auto)  #131 (line in Coconut source)
    _coconut_union_UseColor.__union__ = _coconut_union_UseColor  #131 (line in Coconut source)
    UseColor = _coconut_union_UseColor  #131 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def _shown(x: UseColor) -> str:  #166 (line in Coconut source)
    return _coconut_tail_call_of(type(x).__name__.lower)()  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #166 (line in Coconut source)


def useColor(when_: UseColor, isTerm: bool) -> bool:  #169 (line in Coconut source)
    """
    useColor :: UseColor -> Bool -> Bool
    """  #172 (line in Coconut source)
    _coconut_case_match_to_0 = when_  #173 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #174 (line in Coconut source)
    if TYPE_CHECKING:  #174 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #174 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Never):  #174 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, Never, 'Never', 0)  #174 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #174 (line in Coconut source)
            _coconut_case_match_check_0 = True  #174 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #174 (line in Coconut source)
        return False  #174 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #175 (line in Coconut source)
        if TYPE_CHECKING:  #175 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #175 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Always):  #175 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, Always, 'Always', 0)  #175 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #175 (line in Coconut source)
                _coconut_case_match_check_0 = True  #175 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #175 (line in Coconut source)
            return True  #175 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #176 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #176 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Auto):  #176 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, Auto, 'Auto', 0)  #176 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #176 (line in Coconut source)
                _coconut_case_match_check_0 = True  #176 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #176 (line in Coconut source)
            return isTerm  #176 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #173 (line in Coconut source)
        if TYPE_CHECKING:  #173 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #173 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Never) or _coconut.isinstance(_coconut_case_match_to_0, Always) or _coconut.isinstance(_coconut_case_match_to_0, Auto):  #173 (line in Coconut source)
                _coconut.match_already_handled()  #173 (line in Coconut source)
            else:  #173 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #173 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #173 (line in Coconut source)

    raise _coconut_MatchError('match when_:', _coconut_case_match_to_0)  #173 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(useColor)  #169 (line in Coconut source)


class AnsiTricks(_coconut.NamedTuple("AnsiTricks", [("getAnsiTricks", 'bool')]), IsOption):  #179 (line in Coconut source)
    """
    newtype AnsiTricks = AnsiTricks {getAnsiTricks :: Bool}
    """  #182 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ('getAnsiTricks',)  #179 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #179 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #179 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        getAnsiTricks: bool  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAnsiTricks,) = _coconut.data_field_getters(1)  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #179 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #179 (line in Coconut source)
        __iter_getitem__ = None  #179 (line in Coconut source)
    __optionName__ = "ansi-tricks"  #183 (line in Coconut source)
    __optionHelp__ = (  #184 (line in Coconut source)
        "Enable various ANSI terminal tricks. Can be set to 'true' or 'false'.")  #185 (line in Coconut source)

    @staticmethod  #188 (line in Coconut source)
    def __defaultValue__() -> AnsiTricks:  #189 (line in Coconut source)
        return AnsiTricks(True)  #189 (line in Coconut source)


    @staticmethod  #191 (line in Coconut source)
    @_coconut_tco  #192 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[AnsiTricks]:  #192 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #192 (line in Coconut source)
            AnsiTricks,  #193 (line in Coconut source)
            safeReadBool(text))  #192 (line in Coconut source)


    @staticmethod  #196 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    def __showDefaultValue__(x: AnsiTricks) -> Maybe[str]:  #197 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #197 (line in Coconut source)
            str(x.getAnsiTricks).lower())  #198 (line in Coconut source)


    # Writing:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAnsiTricks',))  #197 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def _write(text: str) -> IO[Unit]:  #205 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: write_report(text))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #205 (line in Coconut source)


_flush: IO[Unit] = IO(lambda: ident((), side_effect=lambda _: _sys.stdout.flush()))  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #208 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def withConsoleFormat(  #211 (line in Coconut source)
    colors: bool,  #212 (line in Coconut source)
    style: ConsoleFormat,  #213 (line in Coconut source)
    action: IO[T.Any]  #214 (line in Coconut source)
    ) -> IO[T.Any]:  #215 (line in Coconut source)
    """
    withConsoleFormat :: (?colors :: Bool) => ConsoleFormatPrinter
    -- runs an action whose output has a format, if there are colors
    """  #219 (line in Coconut source)
    if colors:  #222 (line in Coconut source)
        return _coconut_tail_call_of((finally_))(((seqM)(_write(f"\x1b[{style.codes}m"), action)), _write("\x1b[0m"))  #221 (line in Coconut source)
    return action  #222 (line in Coconut source)


#: what goes to the start of the line, and clears it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConsoleFormat)  #211 (line in Coconut source)


_clear_line = "\r\x1b[2K"  #228 (line in Coconut source)


# What there is to print:


class _coconut_union_TestOutput(_coconut.union_base):  #234 (line in Coconut source)
    """
    data TestOutput
      = PrintTest String (IO ()) (Progress -> IO ()) (Result -> IO ())
      | PrintHeading String (IO ()) TestOutput
      | Skip
      | Seq TestOutput TestOutput
    -- a Monoid: how to print a test's name, its progress, and its result, or
    --  the name of a group and what's in it
    """  #243 (line in Coconut source)

    __slots__ = ()  #234 (line in Coconut source)
    if TYPE_CHECKING:  #234 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PrintTest], _coconut.typing.Type[PrintHeading], _coconut.typing.Type[Skip], _coconut.typing.Type[Seq]], ...]]'  #234 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TestOutput]]'  #234 (line in Coconut source)
    else:  #234 (line in Coconut source)
        _coconut_union_variants = ('PrintTest', 'PrintHeading', 'Skip', 'Seq')  #234 (line in Coconut source)

    def __mappend__(self: TestOutput, other: TestOutput) -> TestOutput:  # pyright: ignore[reportGeneralTypeIssues]  #256 (line in Coconut source)
        return Seq(self, other)  #256 (line in Coconut source)


    @staticmethod  #258 (line in Coconut source)
    def __mempty__() -> TestOutput:  #259 (line in Coconut source)
        return Skip()  #259 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #234 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TestOutput = _coconut.class_named(_coconut_py_str('TestOutput'))(_coconut_union_TestOutput)  #234 (line in Coconut source)
class PrintTest(_coconut_union_TestOutput, _coconut.NamedTuple("PrintTest", [("name", 'str'), ("printName", 'IO[T.Any]'), ("printProgress", '_coconut.typing.Callable[[Progress], IO[T.Any]]'), ("printResult", '_coconut.typing.Callable[[Result], IO[T.Any]]')]), _coconut.union_variant):  #245 (line in Coconut source)
    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ('name', 'printName', 'printProgress', 'printResult')  #245 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        name: str  #245 (line in Coconut source)
        printName: IO[T.Any]  #245 (line in Coconut source)
        printProgress: _coconut.typing.Callable[[Progress], IO[T.Any]]  #245 (line in Coconut source)
        printResult: _coconut.typing.Callable[[Result], IO[T.Any]]  #245 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #245 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #245 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #245 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #245 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #245 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, printName, printProgress, printResult,) = _coconut.data_field_getters(4)  #245 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #245 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'printName', 'printProgress', 'printResult'))  #245 (line in Coconut source)

class PrintHeading(_coconut_union_TestOutput, _coconut.NamedTuple("PrintHeading", [("name", 'str'), ("printHeading", 'IO[T.Any]'), ("body", 'TestOutput')]), _coconut.union_variant):  #252 (line in Coconut source)
    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ('name', 'printHeading', 'body')  #252 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        name: str  #252 (line in Coconut source)
        printHeading: IO[T.Any]  #252 (line in Coconut source)
        body: TestOutput  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, printHeading, body,) = _coconut.data_field_getters(3)  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'printHeading', 'body'))  #252 (line in Coconut source)
class Skip(_coconut_union_TestOutput, _coconut.collections.namedtuple("Skip", ()), _coconut.union_variant):  #253 (line in Coconut source)
    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ()  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)

class Seq(_coconut_union_TestOutput, _coconut.NamedTuple("Seq", [("first", 'TestOutput'), ("second", 'TestOutput')]), _coconut.union_variant):  #254 (line in Coconut source)
    __slots__ = ()  #254 (line in Coconut source)
    _coconut_is_data = True  #254 (line in Coconut source)
    __match_args__ = ('first', 'second')  #254 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #254 (line in Coconut source)
    def __eq__(self, other):  #254 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #254 (line in Coconut source)
    def __hash__(self):  #254 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #254 (line in Coconut source)
    if not TYPE_CHECKING:  #254 (line in Coconut source)
        first: TestOutput  #254 (line in Coconut source)
        second: TestOutput  #254 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #254 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #254 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #254 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #254 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #254 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #254 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #254 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #254 (line in Coconut source)
if TYPE_CHECKING:  #234 (line in Coconut source)
    TestOutput: _coconut.typing.TypeAlias = PrintTest | PrintHeading | Skip | Seq  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    _coconut_union_TestOutput.__union_variants__ = (PrintTest, PrintHeading, Skip, Seq)  #234 (line in Coconut source)
    _coconut_union_TestOutput.__union__ = _coconut_union_TestOutput  #234 (line in Coconut source)
    TestOutput = _coconut_union_TestOutput  #234 (line in Coconut source)

if TYPE_CHECKING:  #262 (line in Coconut source)
    def applyHook(hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]], output: TestOutput, path: _coconut.typing.Sequence[TestName]=_coconut.typing.cast(_coconut.typing.Any, ...)) -> TestOutput:  #262 (line in Coconut source)
        """
    applyHook :: ([TestName] -> Result -> IO Result) -> TestOutput -> TestOutput
    -- changes each result before it's printed; the names are the test's, and
    --  those of the groups it's in, from the inside out
    """  #262 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #262 (line in Coconut source)
            if _coconut.isinstance(output, PrintTest) or _coconut.isinstance(output, PrintHeading) or _coconut.isinstance(output, Seq) or _coconut.isinstance(output, Skip):  #262 (line in Coconut source)
                pass  #262 (line in Coconut source)
            else:  #262 (line in Coconut source)
                _coconut.match_must_be_total(output)  #262 (line in Coconut source)
        if _coconut.isinstance(output, PrintTest):  #273 (line in Coconut source)
            _coconut_case_name_0 = output.name  #273 (line in Coconut source)
            start = output.printName  #273 (line in Coconut source)
            progress = output.printProgress  #273 (line in Coconut source)
            end = output.printResult  #273 (line in Coconut source)
            return PrintTest(  #274 (line in Coconut source)
                _coconut_case_name_0, start, progress, lambda result: (bind)(hook([_coconut_case_name_0, *path], result), end))  #275 (line in Coconut source)
        if _coconut.isinstance(output, PrintHeading):  #277 (line in Coconut source)
            _coconut_case_name_1 = output.name  #277 (line in Coconut source)
            heading = output.printHeading  #277 (line in Coconut source)
            body = output.body  #277 (line in Coconut source)
            return PrintHeading(_coconut_case_name_1, heading, applyHook(hook, body, [_coconut_case_name_1, *path]))  #278 (line in Coconut source)
        if _coconut.isinstance(output, Seq):  #279 (line in Coconut source)
            a = output.first  #279 (line in Coconut source)
            b = output.second  #279 (line in Coconut source)
            return Seq(  #279 (line in Coconut source)
                applyHook(hook, a, path), applyHook(hook, b, path))  #280 (line in Coconut source)
        if _coconut.isinstance(output, Skip):  #282 (line in Coconut source)
            return Skip()  #282 (line in Coconut source)


        raise _coconut.NotImplementedError  #262 (line in Coconut source)
else:  #262 (line in Coconut source)
    @_coconut_match_params('2 hook, output, path=()', {"hook": '_coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]]', "output": 'TestOutput', "path": '_coconut.typing.Sequence[TestName]', "return": 'TestOutput'})  #262 (line in Coconut source)
    def applyHook(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)
        """
    applyHook :: ([TestName] -> Result -> IO Result) -> TestOutput -> TestOutput
    -- changes each result before it's printed; the names are the test's, and
    --  those of the groups it's in, from the inside out
    """  #262 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #262 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #262 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #262 (line in Coconut source)
        if not _coconut_match_check_0:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #273 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("hook" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_match_args[0]  #273 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #273 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #273 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, PrintTest):  #273 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is PrintTest and _coconut.len(_coconut_match_temp_3) == 4 else _coconut_match_data_fields(_coconut_match_temp_3, PrintTest, 'PrintTest', 4)  #273 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #273 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #273 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_5[1]  #273 (line in Coconut source)
                        _coconut_match_set_name_progress = _coconut_match_temp_5[2]  #273 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_5[3]  #273 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_sentinel:  #273 (line in Coconut source)
                            _coconut_match_temp_4 = ()  #273 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_4  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_0 = True  #273 (line in Coconut source)
            if _coconut_match_check_0:  #273 (line in Coconut source)
                hook = _coconut_match_set_name_hook  #273 (line in Coconut source)
                name = _coconut_match_set_name_name  #273 (line in Coconut source)
                start = _coconut_match_set_name_start  #273 (line in Coconut source)
                progress = _coconut_match_set_name_progress  #273 (line in Coconut source)
                end = _coconut_match_set_name_end  #273 (line in Coconut source)
                path = _coconut_match_set_name_path  #273 (line in Coconut source)

                return PrintTest(  #274 (line in Coconut source)
                    name, start, progress, lambda result: (bind)(hook([name, *path], result), end))  #275 (line in Coconut source)

        if not _coconut_match_check_0:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #277 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("hook" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_match_args[0]  #277 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #277 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #277 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PrintHeading):  #277 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PrintHeading and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, PrintHeading, 'PrintHeading', 3)  #277 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #277 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_8[0]  #277 (line in Coconut source)
                        _coconut_match_set_name_heading = _coconut_match_temp_8[1]  #277 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_8[2]  #277 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_7 is _coconut_sentinel:  #277 (line in Coconut source)
                            _coconut_match_temp_7 = ()  #277 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_7  #277 (line in Coconut source)
                        if not _coconut_match_kwargs:  #277 (line in Coconut source)
                            _coconut_match_check_0 = True  #277 (line in Coconut source)
            if _coconut_match_check_0:  #277 (line in Coconut source)
                hook = _coconut_match_set_name_hook  #277 (line in Coconut source)
                name = _coconut_match_set_name_name  #277 (line in Coconut source)
                heading = _coconut_match_set_name_heading  #277 (line in Coconut source)
                body = _coconut_match_set_name_body  #277 (line in Coconut source)
                path = _coconut_match_set_name_path  #277 (line in Coconut source)

                return PrintHeading(name, heading, applyHook(hook, body, [name, *path]))  #278 (line in Coconut source)

        if not _coconut_match_check_0:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("hook" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_match_args[0]  #279 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #279 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #279 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Seq):  #279 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Seq and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, Seq, 'Seq', 2)  #279 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #279 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_11[0]  #279 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_11[1]  #279 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_10 is _coconut_sentinel:  #279 (line in Coconut source)
                            _coconut_match_temp_10 = ()  #279 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_10  #279 (line in Coconut source)
                        if not _coconut_match_kwargs:  #279 (line in Coconut source)
                            _coconut_match_check_0 = True  #279 (line in Coconut source)
            if _coconut_match_check_0:  #279 (line in Coconut source)
                hook = _coconut_match_set_name_hook  #279 (line in Coconut source)
                a = _coconut_match_set_name_a  #279 (line in Coconut source)
                b = _coconut_match_set_name_b  #279 (line in Coconut source)
                path = _coconut_match_set_name_path  #279 (line in Coconut source)

                return Seq(  #279 (line in Coconut source)
                    applyHook(hook, a, path), applyHook(hook, b, path))  #280 (line in Coconut source)

        if not _coconut_match_check_0:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #282 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #282 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #282 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #282 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Skip):  #282 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Skip and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, Skip, 'Skip', 0)  #282 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #282 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_13 is _coconut_sentinel:  #282 (line in Coconut source)
                            _coconut_match_temp_13 = ()  #282 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_13  #282 (line in Coconut source)
                        if not _coconut_match_kwargs:  #282 (line in Coconut source)
                            _coconut_match_check_0 = True  #282 (line in Coconut source)
            if _coconut_match_check_0:  #282 (line in Coconut source)
                path = _coconut_match_set_name_path  #282 (line in Coconut source)

                return Skip()  #282 (line in Coconut source)



        if _coconut_match_check_0 is False:  #262 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyHook', _coconut_match_args, _coconut_match_kwargs)  #262 (line in Coconut source)




def _indent(level: int) -> str:  #285 (line in Coconut source)
    return "  " * level  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indent)  #285 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def _alignment(options: OptionSet, tree: TestTree) -> int:  #288 (line in Coconut source)
    """How far to the right the results go: the width of the longest name, with its indentation."""  #289 (line in Coconut source)
    return _coconut_tail_call_of(foldTestTree0(lambda level: 0, trivialFold._replace(  #290 (line in Coconut source)
        foldSingle=lambda _options, name, _test: lambda level: len(name) + 2 * level,  #291 (line in Coconut source)
        foldGroup=lambda _options, _name, widths: lambda level: max(  #292 (line in Coconut source)
            (width(level + 1) for width in widths), default=0))  #293 (line in Coconut source)
        , options, tree))(0)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alignment)  #288 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def _format_description(level: int, text: str) -> str:  #298 (line in Coconut source)
    """Text at a level of indentation, after its first line."""  #299 (line in Coconut source)
    return _coconut_tail_call_of(text.rstrip("\n").replace)("\n", "\n" + _indent(level))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_description)  #298 (line in Coconut source)


def _progress_text(progress: Progress) -> str:  #303 (line in Coconut source)
    text = progress.progressText.splitlines()[0] if progress.progressText.strip() else ""  #304 (line in Coconut source)
    percent = f"{100 * progress.progressPercent:.0f}% "  #305 (line in Coconut source)
    return (  #306 (line in Coconut source)
        percent  #307 (line in Coconut source)
        if not text  #308 (line in Coconut source)
        else text  #309 (line in Coconut source)
        if progress.progressPercent == 0  #310 (line in Coconut source)
        else f"{text}: {percent}")  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_progress_text)  #303 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def buildTestOutput(colors: bool, options: OptionSet, tree: TestTree) -> TestOutput:  #315 (line in Coconut source)
    """
    buildTestOutput :: (?colors :: Bool) => OptionSet -> TestTree -> TestOutput
    """  #318 (line in Coconut source)
    _coconut_where_tricks_0 = lookupOption(AnsiTricks, options).getAnsiTricks  #333 (line in Coconut source)
    # (leaving some room for the result)
    _coconut_where_room_0 = _shutil.get_terminal_size().columns - 20 if _coconut_where_tricks_0 else _sys.maxsize  #335 (line in Coconut source)
    _coconut_where_width_0 = min(_alignment(options, tree), _coconut_where_room_0)  #336 (line in Coconut source)


    return _coconut_tail_call_of(foldTestTree0(lambda level: Skip(), trivialFold._replace(  #319 (line in Coconut source)
        foldSingle=lambda _options, name, _test: _coconut_partial(_test_output,  #320 (line in Coconut source)
            colors,  #321 (line in Coconut source)
            _coconut_where_tricks_0,  #322 (line in Coconut source)
            lookupOption(MinDurationToReport, options).minDurationMicros,  #323 (line in Coconut source)
            _coconut_where_width_0,  #324 (line in Coconut source)
            name),  #325 (line in Coconut source)
        foldGroup=lambda _options, name, outputs: lambda level: PrintHeading(  #327 (line in Coconut source)
            name,  #328 (line in Coconut source)
            _write(f"{_indent(level)}{name}\n"),  #329 (line in Coconut source)
            reduce(mappend, [f(level + 1) for f in outputs], Skip()))),  #330 (line in Coconut source)
        options, tree))(0)  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildTestOutput)  #315 (line in Coconut source)


def _test_output(  #339 (line in Coconut source)
    colors: bool,  #340 (line in Coconut source)
    tricks: bool,  #341 (line in Coconut source)
    min_micros: int,  #342 (line in Coconut source)
    width: int,  #343 (line in Coconut source)
    name: str,  #344 (line in Coconut source)
    level: int  #345 (line in Coconut source)
    ) -> TestOutput:  #346 (line in Coconut source)
    title = f"{_indent(level)}{name}: ".ljust(width + 2)  #347 (line in Coconut source)
    restart = _clear_line + title if tricks else ""  #348 (line in Coconut source)

    @_coconut_tco  #350 (line in Coconut source)
    def styled(style: ConsoleFormat, text: str) -> IO[Unit]:  #350 (line in Coconut source)
        return _coconut_tail_call_of(withConsoleFormat)(  #350 (line in Coconut source)
            colors, style, _write(text))  #351 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(styled, None, lambda: {"ConsoleFormat": lambda: ConsoleFormat, "str": lambda: str, "IO": lambda: IO, "Unit": lambda: Unit})  #350 (line in Coconut source)


    @_coconut_tco  #354 (line in Coconut source)
    def print_progress(progress: Progress) -> IO[Unit]:  #354 (line in Coconut source)
        if (tricks and progress != emptyProgress):  #356 (line in Coconut source)
            return _coconut_tail_call_of((seqM))((seqM)(_write(restart), styled(infoOkFormat, _progress_text(progress))), _flush)  #355 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #357 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(print_progress, None, lambda: {"Progress": lambda: Progress, "IO": lambda: IO, "Unit": lambda: Unit})  #354 (line in Coconut source)


    @do  #359 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Result": lambda: not TYPE_CHECKING and Result, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #360 (line in Coconut source)
    async def print_result(result: Result) -> IO[Unit]:  #360 (line in Coconut source)
        style, info_style = _styles(result)  #361 (line in Coconut source)
        time = (  #362 (line in Coconut source)
            f" ({result.resultTime:.2f}s)"  #363 (line in Coconut source)
            if result.resultTime * 10**6 >= min_micros  #364 (line in Coconut source)
            else "")  #365 (line in Coconut source)
        await _write(restart)  #367 (line in Coconut source)
        await styled(style, result.resultShortDescription + time + "\n")  #368 (line in Coconut source)
        await when(result.resultDescription != "", styled(  #369 (line in Coconut source)
            info_style,  #370 (line in Coconut source)
            f"{_indent(level + 1)}{_format_description(level + 1, result.resultDescription)}\n"))  #371 (line in Coconut source)
        await result.resultDetailsPrinter.printDetails(level, _coconut_partial(withConsoleFormat, colors))  #373 (line in Coconut source)
        return _flush  #374 (line in Coconut source)


    return PrintTest(name, (seqM)(_write(title), _flush), print_progress, print_result)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_test_output)  #339 (line in Coconut source)


def _styles(result: Result) -> (_coconut.typing.Tuple[ConsoleFormat, ConsoleFormat]):  #379 (line in Coconut source)
    """The formats of a result's short description, and of its description."""  #380 (line in Coconut source)
    _coconut_case_match_to_1 = result.resultOutcome  #381 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #382 (line in Coconut source)
    if TYPE_CHECKING:  #382 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #382 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #382 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_1, Success, 'Success', 0)  # type: _coconut_matched_fields  #382 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #382 (line in Coconut source)
            _coconut_case_match_check_1 = True  #382 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #382 (line in Coconut source)
        return (okFormat, infoOkFormat)  #382 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #383 (line in Coconut source)
        if TYPE_CHECKING:  #383 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #383 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Failure if TYPE_CHECKING or _coconut_type(Failure) is _coconut_type else _coconut_checkable(Failure)):  #383 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_1, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #383 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #383 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_temp_16[0]  #383 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, TestDepFailed if TYPE_CHECKING or _coconut_type(TestDepFailed) is _coconut_type else _coconut_checkable(TestDepFailed)):  #383 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, TestDepFailed, 'TestDepFailed', 0)  # type: _coconut_matched_fields  #383 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #383 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #383 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #383 (line in Coconut source)
            return (skippedFormat, infoFailFormat)  #383 (line in Coconut source)
    return (failFormat, infoFailFormat)  #384 (line in Coconut source)


# Printing it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_styles)  #379 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def _until_done(  #390 (line in Coconut source)
    status: TVar[T.Any],  #391 (line in Coconut source)
    printProgress: _coconut.typing.Callable[[Progress], IO[T.Any]]  #392 (line in Coconut source)
    ) -> IO[Result]:  #393 (line in Coconut source)
    """Waits for a test's result, printing its progress."""  #394 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda old: (bind)(patiently(atomically((bind)(readTVar(status), _coconut_partial(_news, old)))),  #395 (line in Coconut source)
        (_coconut_lambda_partial(either,  #396 (line in Coconut source)
            lambda progress: (fmap)(const(Left(progress)), printProgress(progress)),  #397 (line in Coconut source)
            _coconut_base_compose(Right, (pure, 0, False)))))  #398 (line in Coconut source)
        , emptyProgress)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_done)  #390 (line in Coconut source)


if TYPE_CHECKING:  #403 (line in Coconut source)
    @_coconut_tco  #403 (line in Coconut source)
    def _news(old: Progress, status: Status) -> STM[Either[Progress, Result]]:  #403 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Executing, 'Executing', 1)  # type: _coconut_matched_fields  #405 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Done, 'Done', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
        if _coconut.isinstance(status, Executing):  #405 (line in Coconut source)
            progress = _coconut.data_fields_tuple(_coconut.fields_of(Executing)(status))[0]  #405 (line in Coconut source)
            if progress != old:  #405 (line in Coconut source)
                return pure(Left(progress))  #405 (line in Coconut source)
        if _coconut.isinstance(status, Done):  #406 (line in Coconut source)
            result = _coconut.data_fields_tuple(_coconut.fields_of(Done)(status))[0]  #406 (line in Coconut source)
            return pure(Right(result))  #406 (line in Coconut source)
        return retry  #407 (line in Coconut source)


else:  #403 (line in Coconut source)
    @_coconut_tco  #403 (line in Coconut source)
    @_coconut_match_params('2 old, status', {"old": 'Progress', "status": 'Status', "return": 'STM[Either[Progress, Result]]'})  #403 (line in Coconut source)
    def _news(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #403 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #403 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #403 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #403 (line in Coconut source)
        if not _coconut_match_check_1:  #405 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("old" not in _coconut_match_kwargs):  #405 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[0]  #405 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #405 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Executing if TYPE_CHECKING or _coconut_type(Executing) is _coconut_type else _coconut_checkable(Executing)):  #405 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Executing, 'Executing', 1)  # type: _coconut_matched_fields  #405 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #405 (line in Coconut source)
                        _coconut_match_set_name_progress = _coconut_match_temp_20[0]  #405 (line in Coconut source)
                        if not _coconut_match_kwargs:  #405 (line in Coconut source)
                            _coconut_match_check_1 = True  #405 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #405 (line in Coconut source)
                        _coconut_match_check_1 = None  #405 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_19, Executing, 'Executing', 1, ())  #405 (line in Coconut source)
            if _coconut_match_check_1:  #405 (line in Coconut source)
                old = _coconut_match_set_name_old  #405 (line in Coconut source)
                progress = _coconut_match_set_name_progress  #405 (line in Coconut source)
                if progress != old:  #405 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(Left(progress))  #405 (line in Coconut source)
                else:  #405 (line in Coconut source)
                    _coconut_match_check_1 = False  #405 (line in Coconut source)

        if not _coconut_match_check_1:  #406 (line in Coconut source)
            if _coconut_match_args_len == 2:  #406 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #406 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #406 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Done, 'Done', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #406 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_22[0]  #406 (line in Coconut source)
                        if not _coconut_match_kwargs:  #406 (line in Coconut source)
                            _coconut_match_check_1 = True  #406 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #406 (line in Coconut source)
                        _coconut_match_check_1 = None  #406 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_21, Done, 'Done', 1, ())  #406 (line in Coconut source)
            if _coconut_match_check_1:  #406 (line in Coconut source)
                result = _coconut_match_set_name_result  #406 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Right(result))  #406 (line in Coconut source)

        if not _coconut_match_check_1:  #407 (line in Coconut source)
            if _coconut_match_args_len == 2:  #407 (line in Coconut source)
                if not _coconut_match_kwargs:  #407 (line in Coconut source)
                    _coconut_match_check_1 = True  #407 (line in Coconut source)
            if _coconut_match_check_1:  #407 (line in Coconut source)

                return retry  #407 (line in Coconut source)



        if not _coconut_match_check_1:  #403 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _news', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #403 (line in Coconut source)




if TYPE_CHECKING:  #410 (line in Coconut source)
    _FoldTest = _coconut.TypeAliasType("_FoldTest", '_coconut.typing.Callable[[str, IO[T.Any], IO[Result], _coconut.typing.Callable[[Result], IO[T.Any]]], T.Any]')  # type: _coconut.typing.TypeAlias  #410 (line in Coconut source)
else:  #410 (line in Coconut source)
    _FoldTest = _coconut_type_alias('_FoldTest', '_coconut.typing.Callable[[str, IO[T.Any], IO[Result], _coconut.typing.Callable[[Result], IO[T.Any]]], T.Any]', _coconut.globals())  #410 (line in Coconut source)



@_coconut_tco  #413 (line in Coconut source)
def foldTestOutput(  #413 (line in Coconut source)
    foldTest: _FoldTest,  #414 (line in Coconut source)
    foldHeading: _coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any],  #415 (line in Coconut source)
    empty: T.Any,  #416 (line in Coconut source)
    output: TestOutput,  #417 (line in Coconut source)
    statuses: StatusMap  #418 (line in Coconut source)
    ) -> T.Any:  #419 (line in Coconut source)
    """
    foldTestOutput :: Monoid b => (String -> IO () -> IO Result -> (Result -> IO ()) -> b) -> (String -> IO () -> b -> b) -> TestOutput -> StatusMap -> b
    -- what's to be done for each test and heading, given how to print it and
    --  how to wait for the result; empty is the monoid's mempty
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(_fold_output)(foldTest, foldHeading, empty, iter(statuses.values()), output)  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldTestOutput)  #413 (line in Coconut source)


if TYPE_CHECKING:  #428 (line in Coconut source)
    @_coconut_tco  #428 (line in Coconut source)
    def _fold_output(test: _FoldTest, heading: _coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any], empty: T.Any, statuses: T.Iterator[TVar[T.Any]], output: TestOutput) -> T.Any:  #428 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #428 (line in Coconut source)
            if _coconut.isinstance(output, PrintTest) or _coconut.isinstance(output, PrintHeading) or _coconut.isinstance(output, Skip) or _coconut.isinstance(output, Seq):  #428 (line in Coconut source)
                pass  #428 (line in Coconut source)
            else:  #428 (line in Coconut source)
                _coconut.match_must_be_total(output)  #428 (line in Coconut source)
        if _coconut.isinstance(output, PrintTest):  #436 (line in Coconut source)
            _coconut_case_name_2 = output.name  #436 (line in Coconut source)
            _coconut_case_start_0 = output.printName  #436 (line in Coconut source)
            progress = output.printProgress  #436 (line in Coconut source)
            end = output.printResult  #436 (line in Coconut source)
            return test(_coconut_case_name_2, _coconut_case_start_0, _until_done(next(statuses), progress), end)  #437 (line in Coconut source)
        if _coconut.isinstance(output, PrintHeading):  #438 (line in Coconut source)
            _coconut_case_name_3 = output.name  #438 (line in Coconut source)
            _coconut_case_start_1 = output.printHeading  #438 (line in Coconut source)
            body = output.body  #438 (line in Coconut source)
            return heading(_coconut_case_name_3, _coconut_case_start_1, _fold_output(test, heading, empty, statuses, body))  #439 (line in Coconut source)
        if _coconut.isinstance(output, Skip):  #440 (line in Coconut source)
            return empty  #440 (line in Coconut source)
        if _coconut.isinstance(output, Seq):  #441 (line in Coconut source)
            a = output.first  #441 (line in Coconut source)
            b = output.second  #441 (line in Coconut source)
            first = _fold_output(test, heading, empty, statuses, a)  #442 (line in Coconut source)
            return (mappend)(first, _fold_output(test, heading, empty, statuses, b))  #443 (line in Coconut source)


        raise _coconut.NotImplementedError  #428 (line in Coconut source)
else:  #428 (line in Coconut source)
    @_coconut_tco  #428 (line in Coconut source)
    @_coconut_match_params('5 test, heading, empty, statuses, output', {"test": '_FoldTest', "heading": '_coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any]', "empty": 'T.Any', "statuses": 'T.Iterator[TVar[T.Any]]', "output": 'TestOutput', "return": 'T.Any'})  #428 (line in Coconut source)
    def _fold_output(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #428 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #428 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #428 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #428 (line in Coconut source)
        if not _coconut_match_check_2:  #436 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("test" not in _coconut_match_kwargs) and ("statuses" not in _coconut_match_kwargs):  #436 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_args[0]  #436 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_match_args[3]  #436 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[4]  #436 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, PrintTest):  #436 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is PrintTest and _coconut.len(_coconut_match_temp_23) == 4 else _coconut_match_data_fields(_coconut_match_temp_23, PrintTest, 'PrintTest', 4)  #436 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #436 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[0]  #436 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_24[1]  #436 (line in Coconut source)
                        _coconut_match_set_name_progress = _coconut_match_temp_24[2]  #436 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_24[3]  #436 (line in Coconut source)
                        if not _coconut_match_kwargs:  #436 (line in Coconut source)
                            _coconut_match_check_2 = True  #436 (line in Coconut source)
            if _coconut_match_check_2:  #436 (line in Coconut source)
                test = _coconut_match_set_name_test  #436 (line in Coconut source)
                statuses = _coconut_match_set_name_statuses  #436 (line in Coconut source)
                name = _coconut_match_set_name_name  #436 (line in Coconut source)
                start = _coconut_match_set_name_start  #436 (line in Coconut source)
                progress = _coconut_match_set_name_progress  #436 (line in Coconut source)
                end = _coconut_match_set_name_end  #436 (line in Coconut source)

                return _coconut_tail_call_of(test)(name, start, _until_done(next(statuses), progress), end)  #437 (line in Coconut source)

        if not _coconut_match_check_2:  #438 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("test" not in _coconut_match_kwargs) and ("heading" not in _coconut_match_kwargs) and ("empty" not in _coconut_match_kwargs) and ("statuses" not in _coconut_match_kwargs):  #438 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_args[0]  #438 (line in Coconut source)
                _coconut_match_set_name_heading = _coconut_match_args[1]  #438 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #438 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_match_args[3]  #438 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[4]  #438 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, PrintHeading):  #438 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is PrintHeading and _coconut.len(_coconut_match_temp_25) == 3 else _coconut_match_data_fields(_coconut_match_temp_25, PrintHeading, 'PrintHeading', 3)  #438 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #438 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_26[0]  #438 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_26[1]  #438 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_26[2]  #438 (line in Coconut source)
                        if not _coconut_match_kwargs:  #438 (line in Coconut source)
                            _coconut_match_check_2 = True  #438 (line in Coconut source)
            if _coconut_match_check_2:  #438 (line in Coconut source)
                test = _coconut_match_set_name_test  #438 (line in Coconut source)
                heading = _coconut_match_set_name_heading  #438 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #438 (line in Coconut source)
                statuses = _coconut_match_set_name_statuses  #438 (line in Coconut source)
                name = _coconut_match_set_name_name  #438 (line in Coconut source)
                start = _coconut_match_set_name_start  #438 (line in Coconut source)
                body = _coconut_match_set_name_body  #438 (line in Coconut source)

                return _coconut_tail_call_of(heading)(name, start, _fold_output(test, heading, empty, statuses, body))  #439 (line in Coconut source)

        if not _coconut_match_check_2:  #440 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("empty" not in _coconut_match_kwargs):  #440 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #440 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[4]  #440 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Skip):  #440 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Skip and _coconut.len(_coconut_match_temp_27) == 0 else _coconut_match_data_fields(_coconut_match_temp_27, Skip, 'Skip', 0)  #440 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #440 (line in Coconut source)
                        if not _coconut_match_kwargs:  #440 (line in Coconut source)
                            _coconut_match_check_2 = True  #440 (line in Coconut source)
            if _coconut_match_check_2:  #440 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #440 (line in Coconut source)

                return empty  #440 (line in Coconut source)

        if not _coconut_match_check_2:  #441 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("test" not in _coconut_match_kwargs) and ("heading" not in _coconut_match_kwargs) and ("empty" not in _coconut_match_kwargs) and ("statuses" not in _coconut_match_kwargs):  #441 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_args[0]  #441 (line in Coconut source)
                _coconut_match_set_name_heading = _coconut_match_args[1]  #441 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #441 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_match_args[3]  #441 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[4]  #441 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Seq):  #441 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Seq and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, Seq, 'Seq', 2)  #441 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #441 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_30[0]  #441 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_30[1]  #441 (line in Coconut source)
                        if not _coconut_match_kwargs:  #441 (line in Coconut source)
                            _coconut_match_check_2 = True  #441 (line in Coconut source)
            if _coconut_match_check_2:  #441 (line in Coconut source)
                test = _coconut_match_set_name_test  #441 (line in Coconut source)
                heading = _coconut_match_set_name_heading  #441 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #441 (line in Coconut source)
                statuses = _coconut_match_set_name_statuses  #441 (line in Coconut source)
                a = _coconut_match_set_name_a  #441 (line in Coconut source)
                b = _coconut_match_set_name_b  #441 (line in Coconut source)

                first = _fold_output(test, heading, empty, statuses, a)  #442 (line in Coconut source)
                return _coconut_tail_call_of((mappend))(first, _fold_output(test, heading, empty, statuses, b))  #443 (line in Coconut source)



        if _coconut_match_check_2 is False:  #428 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fold_output', _coconut_match_args, _coconut_match_kwargs)  #428 (line in Coconut source)




class _Printing(_coconut.NamedTuple("_Printing", [("run", 'IO[T.Any]'), ("hasTests", 'bool')])):  #446 (line in Coconut source)
    """How to print part of a tree, and whether there are any tests in it."""  #447 (line in Coconut source)

    __slots__ = ()  #446 (line in Coconut source)
    _coconut_is_data = True  #446 (line in Coconut source)
    __match_args__ = ('run', 'hasTests')  #446 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #446 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #446 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #446 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #446 (line in Coconut source)
    def __eq__(self, other):  #446 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #446 (line in Coconut source)
    def __hash__(self):  #446 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #446 (line in Coconut source)
    if not TYPE_CHECKING:  #446 (line in Coconut source)
        run: IO[T.Any]  #446 (line in Coconut source)
        hasTests: bool  #446 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #446 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #446 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #446 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #446 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #446 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run, hasTests,) = _coconut.data_field_getters(2)  #446 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #446 (line in Coconut source)
    def __new__(cls, run: IO[T.Any], hasTests: bool=True):  #446 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (run, hasTests))  #446 (line in Coconut source)
    if not TYPE_CHECKING:  #446 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #446 (line in Coconut source)
        _field_defaults = {"hasTests": __new__.__defaults__[0]}  #446 (line in Coconut source)

    def __mappend__(self, other: _Printing) -> _Printing:  #449 (line in Coconut source)
        return _Printing((seqM)(self.run, other.run), self.hasTests or other.hasTests)  #450 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run', 'hasTests'))  #450 (line in Coconut source)

def _console_output(output: TestOutput, statuses: StatusMap) -> IO[T.Any]:  #453 (line in Coconut source)
    _coconut_where_nothing_printed_0 = _Printing(IO.__pure__(()), False)  #461 (line in Coconut source)


    return foldTestOutput(  #454 (line in Coconut source)
        lambda _, start, result, end: _Printing((bind)((seqM)(start, result), end)),  #455 (line in Coconut source)
        lambda _, heading, body: _Printing(  #456 (line in Coconut source)
            (seqM)(heading, body.run), True  #457 (line in Coconut source)
        ) if body.hasTests else  #458 (line in Coconut source)
        _coconut_where_nothing_printed_0, _coconut_where_nothing_printed_0, output, statuses  #459 (line in Coconut source)
        ).run  #460 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_console_output)  #453 (line in Coconut source)


class _Hiding(_coconut.NamedTuple("_Hiding", [("run", 'IO[bool]')])):  #464 (line in Coconut source)
    """Prints part of a tree without its successes, saying whether there were any failures."""  #465 (line in Coconut source)

    __slots__ = ()  #464 (line in Coconut source)
    _coconut_is_data = True  #464 (line in Coconut source)
    __match_args__ = ('run',)  #464 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #464 (line in Coconut source)
    def __eq__(self, other):  #464 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #464 (line in Coconut source)
    def __hash__(self):  #464 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #464 (line in Coconut source)
    if not TYPE_CHECKING:  #464 (line in Coconut source)
        run: IO[bool]  #464 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #464 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #464 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #464 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #464 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #464 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #464 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #464 (line in Coconut source)

    def __mappend__(self, other: _Hiding) -> _Hiding:  #467 (line in Coconut source)
        return _Hiding((bind)(self.run, (lambda a: (fmap)(lambda b: a or b, other.run))))  #468 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #468 (line in Coconut source)

def _output_hiding_successes(output: TestOutput, statuses: StatusMap) -> IO[T.Any]:  #471 (line in Coconut source)
    """Prints everything, and then clears the successes."""  #472 (line in Coconut source)
    return foldTestOutput(  #473 (line in Coconut source)
        lambda _, start, result, end: _Hiding((bind)((seqM)(start, result), (lambda r:  #474 (line in Coconut source)
        (fmap)(const(not resultSuccessful(r)), (  #476 (line in Coconut source)
            _write(_clear_line) if resultSuccessful(r) else end(r)))))),  #475 (line in Coconut source)
        lambda _, heading, body: _Hiding((bind)((seqM)(heading, body.run), (lambda failed:  #477 (line in Coconut source)
        (fmap)(const(failed), (  #479 (line in Coconut source)
            pure(()) if failed else _write("\x1b[1F" + _clear_line)))))),  #478 (line in Coconut source)
        _Hiding(IO.__pure__(False)), output, statuses  #480 (line in Coconut source)
        ).run  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_output_hiding_successes)  #471 (line in Coconut source)


class _Streaming(_coconut.NamedTuple("_Streaming", [("run", '_coconut.typing.Callable[[_coconut.typing.Sequence[IO[T.Any]]], IO[_coconut.typing.Sequence[IO[T.Any]]]]')])):  #484 (line in Coconut source)
    """Prints part of a tree, given the headings that haven't been printed yet, for those that still haven't been."""  #485 (line in Coconut source)

    __slots__ = ()  #484 (line in Coconut source)
    _coconut_is_data = True  #484 (line in Coconut source)
    __match_args__ = ('run',)  #484 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #484 (line in Coconut source)
    def __eq__(self, other):  #484 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #484 (line in Coconut source)
    def __hash__(self):  #484 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #484 (line in Coconut source)
    if not TYPE_CHECKING:  #484 (line in Coconut source)
        run: _coconut.typing.Callable[[_coconut.typing.Sequence[IO[T.Any]]], IO[_coconut.typing.Sequence[IO[T.Any]]]]  #484 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #484 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #484 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #484 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #484 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #484 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #484 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #484 (line in Coconut source)

    def __mappend__(self, other: _Streaming) -> _Streaming:  #487 (line in Coconut source)
        return _Streaming(lambda headings: (bind)(self.run(headings), other.run))  #488 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #488 (line in Coconut source)

@_coconut_tco  #491 (line in Coconut source)
def _stream_hiding_successes(output: TestOutput, statuses: StatusMap) -> IO[T.Any]:  #491 (line in Coconut source)
    """Prints each failure, after the headings above it that haven't been printed."""  #492 (line in Coconut source)
    return _coconut_tail_call_of(foldTestOutput(  #493 (line in Coconut source)
        lambda _, start, result, end: _Streaming(lambda headings: (bind)(result, (lambda r: (  #494 (line in Coconut source)
            IO.__pure__(headings) if resultSuccessful(r) else (  #495 (line in Coconut source)
                (fmap)(const(()), reduce(seqM, [*headings, start, end(r)]))))))),  #496 (line in Coconut source)
        lambda _, heading, body: _Streaming(lambda headings:  #499 (line in Coconut source)
            # (if nothing in it was printed, then its own heading wasn't either)
            ((fmap)(lambda left: left[:len(headings)], body.run([*headings, heading])))),  #501 (line in Coconut source)
        _Streaming(IO.__pure__), output, statuses  #503 (line in Coconut source)
        ).run)(())  #504 (line in Coconut source)


# Statistics:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_hiding_successes)  #491 (line in Coconut source)


class Statistics(_coconut.NamedTuple("Statistics", [("statTotal", 'int'), ("statFailures", 'int')])):  #510 (line in Coconut source)
    """
    data Statistics = Statistics {statTotal :: Int, statFailures :: Int}
    -- a Monoid
    """  #514 (line in Coconut source)

    __slots__ = ()  #510 (line in Coconut source)
    _coconut_is_data = True  #510 (line in Coconut source)
    __match_args__ = ('statTotal', 'statFailures')  #510 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #510 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #510 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #510 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #510 (line in Coconut source)
    def __eq__(self, other):  #510 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #510 (line in Coconut source)
    def __hash__(self):  #510 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #510 (line in Coconut source)
    if not TYPE_CHECKING:  #510 (line in Coconut source)
        statTotal: int  #510 (line in Coconut source)
        statFailures: int  #510 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #510 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #510 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #510 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #510 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #510 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (statTotal, statFailures,) = _coconut.data_field_getters(2)  #510 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #510 (line in Coconut source)

    def __mappend__(self, other: Statistics) -> Statistics:  #516 (line in Coconut source)
        return Statistics(  #517 (line in Coconut source)
            self.statTotal + other.statTotal, self.statFailures + other.statFailures)  #518 (line in Coconut source)


    @staticmethod  #521 (line in Coconut source)
    def __mempty__() -> Statistics:  #522 (line in Coconut source)
        return Statistics(0, 0)  #522 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('statTotal', 'statFailures'))  #522 (line in Coconut source)

@_coconut_tco  #525 (line in Coconut source)
def computeStatistics(statuses: StatusMap) -> IO[Statistics]:  #525 (line in Coconut source)
    """
    computeStatistics :: StatusMap -> IO Statistics
    -- waits for all of the tests
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(foldM)(  #530 (line in Coconut source)
        lambda total, status: (fmap)(  #531 (line in Coconut source)
            lambda result: (mappend)(total, Statistics(1, int(not resultSuccessful(result)))),  #532 (line in Coconut source)
        _until_done(status, const(IO.__pure__(())))),  #531 (line in Coconut source)
        Statistics(0, 0),  #534 (line in Coconut source)
        statuses.values())  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeStatistics)  #525 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def _statistics(colors: bool, stats: Statistics, ending: str) -> IO[Unit]:  #539 (line in Coconut source)
    if stats.statFailures:  #542 (line in Coconut source)
        return _coconut_tail_call_of(withConsoleFormat)(colors, failFormat, _write(  #540 (line in Coconut source)
            f"{stats.statFailures} out of {stats.statTotal} tests failed{ending}\n"))  #541 (line in Coconut source)
    return _coconut_tail_call_of(withConsoleFormat)(  #543 (line in Coconut source)
            colors, okFormat, _write(f"All {stats.statTotal} tests passed{ending}\n"))  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statistics)  #539 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def printStatistics(colors: bool, stats: Statistics, time: Time) -> IO[Unit]:  #549 (line in Coconut source)
    """
    printStatistics :: (?colors :: Bool) => Statistics -> Time -> IO ()
    """  #552 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_write("\n"), _statistics(colors, stats, f" ({time:.2f}s)"))  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printStatistics)  #549 (line in Coconut source)


@_coconut_tco  #556 (line in Coconut source)
def printStatisticsNoTime(colors: bool, stats: Statistics) -> IO[Unit]:  #556 (line in Coconut source)
    """
    printStatisticsNoTime :: (?colors :: Bool) => Statistics -> IO ()
    """  #559 (line in Coconut source)
    return _coconut_tail_call_of(_statistics)(colors, stats, "")  #560 (line in Coconut source)


# The reporter:


#: consoleTestReporterOptions :: [OptionDescription]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(printStatisticsNoTime)  #556 (line in Coconut source)


consoleTestReporterOptions = [  #567 (line in Coconut source)
    Option(Quiet),  #568 (line in Coconut source)
    Option(HideSuccesses),  #569 (line in Coconut source)
    Option(MinDurationToReport),  #570 (line in Coconut source)
    Option(UseColor),  #571 (line in Coconut source)
    Option(AnsiTricks)]  #572 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def consoleTestReporterWithHook(hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]]) -> Ingredient:  #576 (line in Coconut source)
    """
    consoleTestReporterWithHook :: ([TestName] -> Result -> IO Result) -> Ingredient
    -- consoleTestReporter, with something that can change the results before
    --  they're printed, given the test's name and those of its groups, from
    --  the inside out
    """  #582 (line in Coconut source)
    return _coconut_tail_call_of(TestReporter)(  #583 (line in Coconut source)
        consoleTestReporterOptions,  #584 (line in Coconut source)
        lambda options, tree: Just(_coconut_partial(_report, hook, options, tree)))  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consoleTestReporterWithHook)  #576 (line in Coconut source)


@do  #589 (line in Coconut source)
@_coconut_lazy_annotated  #590 (line in Coconut source)
async def _report(  #590 (line in Coconut source)
    hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]],  #591 (line in Coconut source)
    options: OptionSet,  #592 (line in Coconut source)
    tree: TestTree,  #593 (line in Coconut source)
    statuses: StatusMap  #594 (line in Coconut source)
    ) -> IO[_coconut.typing.Callable[[Time], IO[bool]]]:  #595 (line in Coconut source)
    is_terminal = await IO(  #596 (line in Coconut source)
        lambda: _sys.stdout.isatty() and _os.environ.get("TERM") != "dumb")  #597 (line in Coconut source)
    colors = useColor(  #599 (line in Coconut source)
        lookupOption(UseColor, options), is_terminal and "NO_COLOR" not in _os.environ)  #600 (line in Coconut source)
    used = changeOption(  #602 (line in Coconut source)
        AnsiTricks, lambda old: AnsiTricks(old.getAnsiTricks and is_terminal), options)  #603 (line in Coconut source)
    tricks = lookupOption(AnsiTricks, used).getAnsiTricks  #605 (line in Coconut source)

    @do  #607 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Time": lambda: not TYPE_CHECKING and Time, "IO": lambda: not TYPE_CHECKING and IO, "bool": lambda: not TYPE_CHECKING and bool})  #608 (line in Coconut source)
    async def finish(time: Time) -> IO[bool]:  #608 (line in Coconut source)
        stats = await computeStatistics(statuses)  #609 (line in Coconut source)
        await when(not quiet, printStatistics(colors, stats, time))  #610 (line in Coconut source)
        return pure(stats.statFailures == 0)  #611 (line in Coconut source)


    quiet = lookupOption(Quiet, options).isQuiet  #613 (line in Coconut source)
    if quiet:  #614 (line in Coconut source)
        # (finish waits for the tests, but they'd be stopped before then)
        await computeStatistics(statuses)  #616 (line in Coconut source)
    else:  #617 (line in Coconut source)
        show_all = _printer(lookupOption(HideSuccesses, options).isHiding, tricks)  #618 (line in Coconut source)
        printing = show_all(  #619 (line in Coconut source)
            applyHook(hook, buildTestOutput(colors, used, tree)), statuses)  #620 (line in Coconut source)
        await (  #622 (line in Coconut source)
            (finally_)(  #625 (line in Coconut source)
            (seqM)(  #624 (line in Coconut source)
            _write("\x1b[?25l"),  #623 (line in Coconut source)
            printing),  #624 (line in Coconut source)
            ((seqM)(_write("\x1b[?25h"), _flush)))  #625 (line in Coconut source)
            if tricks  #626 (line in Coconut source)
            else printing)  #627 (line in Coconut source)
    return pure(finish)  #629 (line in Coconut source)



def _printer(hiding: bool, tricks: bool) -> _coconut.typing.Callable[[TestOutput, StatusMap], IO[T.Any]]:  #632 (line in Coconut source)
    return (_console_output  #633 (line in Coconut source)
        if not hiding  #634 (line in Coconut source)
        else _output_hiding_successes  #635 (line in Coconut source)
        if tricks  #636 (line in Coconut source)
        else _stream_hiding_successes)  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_printer)  #632 (line in Coconut source)


@_coconut_tco  #641 (line in Coconut source)
def _with_pattern(  #641 (line in Coconut source)
    tests: _coconut.typing.Sequence[TestName],  #642 (line in Coconut source)
    pattern: Maybe[Expr],  #643 (line in Coconut source)
    names: _coconut.typing.Sequence[TestName],  #644 (line in Coconut source)
    result: Result  #645 (line in Coconut source)
    ) -> Result:  #646 (line in Coconut source)
    """A failure, with a pattern that selects only that test (if there are others)."""  #647 (line in Coconut source)
    _coconut_where_only_0 = _narrowed(  #653 (line in Coconut source)
        [test for test in tests if names[0] in test], names[0], names[1:])  #654 (line in Coconut source)
    _coconut_where_quoted_0 = printAwkExpr(reduce(And, [*pattern, _coconut_where_only_0])).replace("'", "'\\''")  #656 (line in Coconut source)


    if resultSuccessful(result) or len(tests) == 1:  #648 (line in Coconut source)
        return result  #648 (line in Coconut source)
    return _coconut_tail_call_of(result._replace)(  #648 (line in Coconut source)
        resultDescription=f"{result.resultDescription}\nUse -p '{_coconut_where_quoted_0}' to rerun this test only.".lstrip(  #649 (line in Coconut source)
            "\n"))  #650 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_pattern)  #641 (line in Coconut source)


if TYPE_CHECKING:  #659 (line in Coconut source)
    @_coconut_tco  #659 (line in Coconut source)
    def _narrowed(tests: _coconut.typing.Sequence[TestName], name: str, groups: _coconut.typing.Sequence[TestName]) -> Expr:  #659 (line in Coconut source)
        """What selects a test, adding the groups that it's in to its name for as long as there are others."""  #659 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((tests,)))  #662 (line in Coconut source)
        if _coconut.isinstance(tests, _coconut.abc.Sequence) and not _coconut.isinstance(tests, (_coconut.str, _coconut.bytes)) and _coconut.len(tests) == 1:  #662 (line in Coconut source)
            return ERE(name)  #662 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((groups,)))  #663 (line in Coconut source)
        if _coconut.isinstance(groups, _coconut.abc.Sequence) and not _coconut.isinstance(groups, (_coconut.str, _coconut.bytes)) and _coconut.len(groups) == 0:  #663 (line in Coconut source)
            return EQ(Field(IntLit(0)), StringLit(name))  #663 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((groups,)))  #664 (line in Coconut source)
        _coconut_case_item_0 = groups  #664 (line in Coconut source)
        if _coconut.bool():  #664 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #664 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #664 (line in Coconut source)
            group = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #664 (line in Coconut source)
            _coconut_case_groups_0 = _coconut.list(_coconut_case_item_0)[1:]  #664 (line in Coconut source)
            longer = f"{group}.{name}"  #665 (line in Coconut source)
            return _narrowed([test for test in tests if longer in test], longer, _coconut_case_groups_0)  #666 (line in Coconut source)


        #: consoleTestReporter :: Ingredient
        #: -- prints the results in the terminal
        raise _coconut.NotImplementedError  #659 (line in Coconut source)
else:  #659 (line in Coconut source)
    @_coconut_tco  #659 (line in Coconut source)
    @_coconut_match_params('3 tests, name, groups', {"tests": '_coconut.typing.Sequence[TestName]', "name": 'str', "groups": '_coconut.typing.Sequence[TestName]', "return": 'Expr'})  #659 (line in Coconut source)
    def _narrowed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #659 (line in Coconut source)
        """What selects a test, adding the groups that it's in to its name for as long as there are others."""  #659 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #659 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #659 (line in Coconut source)
        while True:  #659 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #659 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #659 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #659 (line in Coconut source)
            if not _coconut_match_check_3:  #662 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs):  #662 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #662 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[1]  #662 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 1):  #662 (line in Coconut source)
                        if not _coconut_match_kwargs:  #662 (line in Coconut source)
                            _coconut_match_check_3 = True  #662 (line in Coconut source)
                if _coconut_match_check_3:  #662 (line in Coconut source)
                    name = _coconut_match_set_name_name  #662 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #662 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([_], name, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #662 (line in Coconut source)

                    return _coconut_tail_call_of(ERE)(name)  #662 (line in Coconut source)

            if not _coconut_match_check_3:  #663 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs):  #663 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[1]  #663 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2]  #663 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) == 0):  #663 (line in Coconut source)
                        if not _coconut_match_kwargs:  #663 (line in Coconut source)
                            _coconut_match_check_3 = True  #663 (line in Coconut source)
                if _coconut_match_check_3:  #663 (line in Coconut source)
                    name = _coconut_match_set_name_name  #663 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #663 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, name, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #663 (line in Coconut source)

                    return _coconut_tail_call_of(EQ)(Field(IntLit(0)), StringLit(name))  #663 (line in Coconut source)

            if not _coconut_match_check_3:  #664 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tests" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #664 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[2]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)):  #664 (line in Coconut source)
                        _coconut_match_set_name_tests = _coconut_match_args[0]  #664 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_args[1]  #664 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut.list(_coconut_match_args[2])  #664 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_33) >= 1:  #664 (line in Coconut source)
                            _coconut_match_set_name_group = _coconut_match_temp_33[0]  #664 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_33[1:]  #664 (line in Coconut source)
                            _coconut_match_set_name_groups = _coconut_match_temp_34  #664 (line in Coconut source)
                            if not _coconut_match_kwargs:  #664 (line in Coconut source)
                                _coconut_match_check_3 = True  #664 (line in Coconut source)
                if _coconut_match_check_3:  #664 (line in Coconut source)
                    tests = _coconut_match_set_name_tests  #664 (line in Coconut source)
                    name = _coconut_match_set_name_name  #664 (line in Coconut source)
                    group = _coconut_match_set_name_group  #664 (line in Coconut source)
                    groups = _coconut_match_set_name_groups  #664 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types))):  #664 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tests, name, [group, *groups])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #664 (line in Coconut source)

                    longer = f"{group}.{name}"  #665 (line in Coconut source)
                    try:  #666 (line in Coconut source)
                        _coconut_tre_check_0 = _narrowed is _coconut_recursive_func_0  #666 (line in Coconut source)
                    except _coconut.NameError:  #666 (line in Coconut source)
                        _coconut_tre_check_0 = False  #666 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #666 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0([test for test in tests if longer in test], longer, groups)  #666 (line in Coconut source)
                        continue  #666 (line in Coconut source)
                    else:  #666 (line in Coconut source)
                        return _coconut_tail_call_of(_narrowed)([test for test in tests if longer in test], longer, groups)  #666 (line in Coconut source)






            if _coconut_match_check_3 is False:  #659 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _narrowed', _coconut_match_args, _coconut_match_kwargs)  #659 (line in Coconut source)
            return None  #659 (line in Coconut source)

    _coconut_recursive_func_0 = _narrowed  #659 (line in Coconut source)



consoleTestReporter = TestReporter(consoleTestReporterOptions, lambda options, tree: Just(_coconut_lambda_partial(_report,  #671 (line in Coconut source)
    lambda names, result: IO.__pure__(_with_pattern(  #672 (line in Coconut source)
        testsNames(options, tree), lookupOption(TestPattern, options).expr, names, result))  #673 (line in Coconut source)
    , options, tree)))  #674 (line in Coconut source)


__all__ = [  #678 (line in Coconut source)
    "Quiet",  #679 (line in Coconut source)
    "HideSuccesses",  #680 (line in Coconut source)
    "MinDurationToReport",  #681 (line in Coconut source)
    "UseColor",  #682 (line in Coconut source)
    "useColor",  #683 (line in Coconut source)
    "AnsiTricks",  #684 (line in Coconut source)
    "withConsoleFormat",  #685 (line in Coconut source)
    "TestOutput",  #686 (line in Coconut source)
    "applyHook",  #687 (line in Coconut source)
    "buildTestOutput",  #688 (line in Coconut source)
    "foldTestOutput",  #689 (line in Coconut source)
    "Statistics",  #690 (line in Coconut source)
    "computeStatistics",  #691 (line in Coconut source)
    "printStatistics",  #692 (line in Coconut source)
    "printStatisticsNoTime",  #693 (line in Coconut source)
    "consoleTestReporterOptions",  #694 (line in Coconut source)
    "consoleTestReporterWithHook",  #695 (line in Coconut source)
    "consoleTestReporter"]  #696 (line in Coconut source)
