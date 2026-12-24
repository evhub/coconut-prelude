#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4bf22d86

# Compiled with Coconut version 3.4.0-post_dev44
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
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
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
class Quiet(_coconut.typing.NamedTuple("Quiet", [("isQuiet", 'bool')]), IsOption):  #69 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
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
class HideSuccesses(_coconut.typing.NamedTuple("HideSuccesses", [("isHiding", 'bool')]), IsOption):  #87 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #87 (line in Coconut source)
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
class MinDurationToReport(_coconut.typing.NamedTuple("MinDurationToReport", [("minDurationMicros", 'int')]), IsOption):  #107 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #107 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #135 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #136 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)

if TYPE_CHECKING:  #130 (line in Coconut source)
    UseColor = Never | Always | Auto  #130 (line in Coconut source)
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


class AnsiTricks(_coconut.typing.NamedTuple("AnsiTricks", [("getAnsiTricks", 'bool')]), IsOption):  #178 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #178 (line in Coconut source)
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

    def __mappend__(self: TestOutput, other: TestOutput) -> TestOutput:  # pyright: ignore[reportGeneralTypeIssues]  #255 (line in Coconut source)
        return Seq(self, other)  #255 (line in Coconut source)


    @staticmethod  #257 (line in Coconut source)
    def __mempty__() -> TestOutput:  #258 (line in Coconut source)
        return Skip()  #258 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #235 (line in Coconut source)
_coconut.class_named(_coconut_py_str('TestOutput'))(_coconut_union_TestOutput)  #235 (line in Coconut source)
class PrintTest(_coconut_union_TestOutput, _coconut.typing.NamedTuple("PrintTest", [("name", 'str'), ("printName", 'IO[T.Any]'), ("printProgress", '_coconut.typing.Callable[[Progress], IO[T.Any]]'), ("printResult", '_coconut.typing.Callable[[Result], IO[T.Any]]')]), _coconut.union_variant):  #245 (line in Coconut source)
    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ('name', 'printName', 'printProgress', 'printResult')  #245 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #245 (line in Coconut source)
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
class PrintHeading(_coconut_union_TestOutput, _coconut.typing.NamedTuple("PrintHeading", [("name", 'str'), ("printHeading", 'IO[T.Any]'), ("body", 'TestOutput')]), _coconut.union_variant):  #251 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ('name', 'printHeading', 'body')  #251 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        name: str  #251 (line in Coconut source)
        printHeading: IO[T.Any]  #251 (line in Coconut source)
        body: TestOutput  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, printHeading, body,) = _coconut.data_field_getters(3)  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'printHeading', 'body'))  #251 (line in Coconut source)
class Skip(_coconut_union_TestOutput, _coconut.collections.namedtuple("Skip", ()), _coconut.union_variant):  #252 (line in Coconut source)
    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ()  #252 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)

class Seq(_coconut_union_TestOutput, _coconut.typing.NamedTuple("Seq", [("first", 'TestOutput'), ("second", 'TestOutput')]), _coconut.union_variant):  #253 (line in Coconut source)
    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('first', 'second')  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        first: TestOutput  #253 (line in Coconut source)
        second: TestOutput  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #253 (line in Coconut source)
if TYPE_CHECKING:  #235 (line in Coconut source)
    TestOutput = PrintTest | PrintHeading | Skip | Seq  #235 (line in Coconut source)
else:  #235 (line in Coconut source)
    _coconut_union_TestOutput.__union_variants__ = (PrintTest, PrintHeading, Skip, Seq)  #235 (line in Coconut source)
    _coconut_union_TestOutput.__union__ = _coconut_union_TestOutput  #235 (line in Coconut source)
    TestOutput = _coconut_union_TestOutput  #235 (line in Coconut source)

if TYPE_CHECKING:  #261 (line in Coconut source)
    def applyHook(hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]], output: TestOutput, path: _coconut.typing.Sequence[TestName]=_coconut.typing.cast(_coconut.typing.Any, ...)) -> TestOutput:  #261 (line in Coconut source)
        """
    applyHook :: ([TestName] -> Result -> IO Result) -> TestOutput -> TestOutput
    -- changes each result before it's printed; the names are the test's, and
    --  those of the groups it's in, from the inside out
    """  #261 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #261 (line in Coconut source)
            if _coconut.isinstance(output, PrintTest) or _coconut.isinstance(output, PrintHeading) or _coconut.isinstance(output, Seq) or _coconut.isinstance(output, Skip):  #261 (line in Coconut source)
                pass  #261 (line in Coconut source)
            else:  #261 (line in Coconut source)
                _coconut.match_must_be_total(output)  #261 (line in Coconut source)
        if _coconut.isinstance(output, PrintTest):  #272 (line in Coconut source)
            _coconut_case_name_0 = output.name  #272 (line in Coconut source)
            start = output.printName  #272 (line in Coconut source)
            progress = output.printProgress  #272 (line in Coconut source)
            end = output.printResult  #272 (line in Coconut source)
            return PrintTest(  #273 (line in Coconut source)
                _coconut_case_name_0, start, progress, lambda result: (bind)(hook([_coconut_case_name_0, *path], result), end))  #274 (line in Coconut source)
        if _coconut.isinstance(output, PrintHeading):  #276 (line in Coconut source)
            _coconut_case_name_1 = output.name  #276 (line in Coconut source)
            heading = output.printHeading  #276 (line in Coconut source)
            body = output.body  #276 (line in Coconut source)
            return PrintHeading(_coconut_case_name_1, heading, applyHook(hook, body, [_coconut_case_name_1, *path]))  #277 (line in Coconut source)
        if _coconut.isinstance(output, Seq):  #278 (line in Coconut source)
            a = output.first  #278 (line in Coconut source)
            b = output.second  #278 (line in Coconut source)
            return Seq(  #278 (line in Coconut source)
                applyHook(hook, a, path), applyHook(hook, b, path))  #279 (line in Coconut source)
        if _coconut.isinstance(output, Skip):  #281 (line in Coconut source)
            return Skip()  #281 (line in Coconut source)


        raise _coconut.NotImplementedError  #261 (line in Coconut source)
else:  #261 (line in Coconut source)
    @_coconut_match_params('2 hook, output, path=()', {"hook": '_coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]]', "output": 'TestOutput', "path": '_coconut.typing.Sequence[TestName]', "return": 'TestOutput'})  #261 (line in Coconut source)
    def applyHook(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #261 (line in Coconut source)
        """
    applyHook :: ([TestName] -> Result -> IO Result) -> TestOutput -> TestOutput
    -- changes each result before it's printed; the names are the test's, and
    --  those of the groups it's in, from the inside out
    """  #261 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #261 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #261 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #261 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #261 (line in Coconut source)
        if not _coconut_match_check_0:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #272 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("hook" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_match_args[0]  #272 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #272 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, PrintTest):  #272 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is PrintTest and _coconut.len(_coconut_match_temp_3) == 4 else _coconut_match_data_fields(_coconut_match_temp_3, PrintTest, 'PrintTest', 4)  #272 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #272 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #272 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_5[1]  #272 (line in Coconut source)
                        _coconut_match_set_name_progress = _coconut_match_temp_5[2]  #272 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_5[3]  #272 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_sentinel:  #272 (line in Coconut source)
                            _coconut_match_temp_4 = ()  #272 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_4  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_0 = True  #272 (line in Coconut source)
            if _coconut_match_check_0:  #272 (line in Coconut source)
                hook = _coconut_match_set_name_hook  #272 (line in Coconut source)
                name = _coconut_match_set_name_name  #272 (line in Coconut source)
                start = _coconut_match_set_name_start  #272 (line in Coconut source)
                progress = _coconut_match_set_name_progress  #272 (line in Coconut source)
                end = _coconut_match_set_name_end  #272 (line in Coconut source)
                path = _coconut_match_set_name_path  #272 (line in Coconut source)

                return PrintTest(  #273 (line in Coconut source)
                    name, start, progress, lambda result: (bind)(hook([name, *path], result), end))  #274 (line in Coconut source)

        if not _coconut_match_check_0:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("hook" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_match_args[0]  #276 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #276 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PrintHeading):  #276 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PrintHeading and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, PrintHeading, 'PrintHeading', 3)  #276 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #276 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_8[0]  #276 (line in Coconut source)
                        _coconut_match_set_name_heading = _coconut_match_temp_8[1]  #276 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_8[2]  #276 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_7 is _coconut_sentinel:  #276 (line in Coconut source)
                            _coconut_match_temp_7 = ()  #276 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_7  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_0 = True  #276 (line in Coconut source)
            if _coconut_match_check_0:  #276 (line in Coconut source)
                hook = _coconut_match_set_name_hook  #276 (line in Coconut source)
                name = _coconut_match_set_name_name  #276 (line in Coconut source)
                heading = _coconut_match_set_name_heading  #276 (line in Coconut source)
                body = _coconut_match_set_name_body  #276 (line in Coconut source)
                path = _coconut_match_set_name_path  #276 (line in Coconut source)

                return PrintHeading(name, heading, applyHook(hook, body, [name, *path]))  #277 (line in Coconut source)

        if not _coconut_match_check_0:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("hook" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_match_args[0]  #278 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #278 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Seq):  #278 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Seq and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, Seq, 'Seq', 2)  #278 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #278 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_11[0]  #278 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_11[1]  #278 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_10 is _coconut_sentinel:  #278 (line in Coconut source)
                            _coconut_match_temp_10 = ()  #278 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_10  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_0 = True  #278 (line in Coconut source)
            if _coconut_match_check_0:  #278 (line in Coconut source)
                hook = _coconut_match_set_name_hook  #278 (line in Coconut source)
                a = _coconut_match_set_name_a  #278 (line in Coconut source)
                b = _coconut_match_set_name_b  #278 (line in Coconut source)
                path = _coconut_match_set_name_path  #278 (line in Coconut source)

                return Seq(  #278 (line in Coconut source)
                    applyHook(hook, a, path), applyHook(hook, b, path))  #279 (line in Coconut source)

        if not _coconut_match_check_0:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #281 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #281 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Skip):  #281 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Skip and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, Skip, 'Skip', 0)  #281 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #281 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_13 is _coconut_sentinel:  #281 (line in Coconut source)
                            _coconut_match_temp_13 = ()  #281 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_13  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_0 = True  #281 (line in Coconut source)
            if _coconut_match_check_0:  #281 (line in Coconut source)
                path = _coconut_match_set_name_path  #281 (line in Coconut source)

                return Skip()  #281 (line in Coconut source)



        if _coconut_match_check_0 is False:  #261 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyHook', _coconut_match_args, _coconut_match_kwargs)  #261 (line in Coconut source)




def _indent(level: int) -> str:  #284 (line in Coconut source)
    return "  " * level  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indent)  #284 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _alignment(options: OptionSet, tree: TestTree) -> int:  #287 (line in Coconut source)
    """How far to the right the results go: the width of the longest name, with its indentation."""  #288 (line in Coconut source)
    return _coconut_tail_call_of(foldTestTree0(lambda level: 0, trivialFold._replace(  #289 (line in Coconut source)
        foldSingle=lambda _options, name, _test: lambda level: len(name) + 2 * level,  #290 (line in Coconut source)
        foldGroup=lambda _options, _name, widths: lambda level: max(  #291 (line in Coconut source)
            (width(level + 1) for width in widths), default=0))  #292 (line in Coconut source)
        , options, tree))(0)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alignment)  #287 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def _format_description(level: int, text: str) -> str:  #297 (line in Coconut source)
    """Text at a level of indentation, after its first line."""  #298 (line in Coconut source)
    return _coconut_tail_call_of(text.rstrip("\n").replace)("\n", "\n" + _indent(level))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_description)  #297 (line in Coconut source)


def _progress_text(progress: Progress) -> str:  #302 (line in Coconut source)
    text = progress.progressText.splitlines()[0] if progress.progressText.strip() else ""  #303 (line in Coconut source)
    percent = f"{100 * progress.progressPercent:.0f}% "  #304 (line in Coconut source)
    return (  #305 (line in Coconut source)
        percent  #306 (line in Coconut source)
        if not text  #307 (line in Coconut source)
        else text  #308 (line in Coconut source)
        if progress.progressPercent == 0  #309 (line in Coconut source)
        else f"{text}: {percent}")  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_progress_text)  #302 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def buildTestOutput(colors: bool, options: OptionSet, tree: TestTree) -> TestOutput:  #314 (line in Coconut source)
    """
    buildTestOutput :: (?colors :: Bool) => OptionSet -> TestTree -> TestOutput
    """  #317 (line in Coconut source)
    _coconut_where_tricks_0 = lookupOption(AnsiTricks, options).getAnsiTricks  #332 (line in Coconut source)
# (leaving some room for the result)
    _coconut_where_room_0 = _shutil.get_terminal_size().columns - 20 if _coconut_where_tricks_0 else _sys.maxsize  #334 (line in Coconut source)
    _coconut_where_width_0 = min(_alignment(options, tree), _coconut_where_room_0)  #335 (line in Coconut source)


    return _coconut_tail_call_of(foldTestTree0(lambda level: Skip(), trivialFold._replace(  #318 (line in Coconut source)
        foldSingle=lambda _options, name, _test: _coconut_partial(_test_output,  #319 (line in Coconut source)
            colors,  #320 (line in Coconut source)
            _coconut_where_tricks_0,  #321 (line in Coconut source)
            lookupOption(MinDurationToReport, options).minDurationMicros,  #322 (line in Coconut source)
            _coconut_where_width_0,  #323 (line in Coconut source)
            name),  #324 (line in Coconut source)
        foldGroup=lambda _options, name, outputs: lambda level: PrintHeading(  #326 (line in Coconut source)
            name,  #327 (line in Coconut source)
            _write(f"{_indent(level)}{name}\n"),  #328 (line in Coconut source)
            reduce(mappend, [f(level + 1) for f in outputs], Skip()))),  #329 (line in Coconut source)
        options, tree))(0)  #331 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildTestOutput)  #314 (line in Coconut source)


def _test_output(  #338 (line in Coconut source)
    colors: bool,  #339 (line in Coconut source)
    tricks: bool,  #340 (line in Coconut source)
    min_micros: int,  #341 (line in Coconut source)
    width: int,  #342 (line in Coconut source)
    name: str,  #343 (line in Coconut source)
    level: int  #344 (line in Coconut source)
    ) -> TestOutput:  #345 (line in Coconut source)
    title = f"{_indent(level)}{name}: ".ljust(width + 2)  #346 (line in Coconut source)
    restart = _clear_line + title if tricks else ""  #347 (line in Coconut source)

    @_coconut_tco  #349 (line in Coconut source)
    def styled(style: ConsoleFormat, text: str) -> IO[Unit]:  #349 (line in Coconut source)
        return _coconut_tail_call_of(withConsoleFormat)(  #349 (line in Coconut source)
            colors, style, _write(text))  #350 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(styled, None, lambda: {"ConsoleFormat": lambda: ConsoleFormat, "str": lambda: str, "IO": lambda: IO, "Unit": lambda: Unit})  #349 (line in Coconut source)


    @_coconut_tco  #353 (line in Coconut source)
    def print_progress(progress: Progress) -> IO[Unit]:  #353 (line in Coconut source)
        if (tricks and progress != emptyProgress):  #355 (line in Coconut source)
            return _coconut_tail_call_of((seqM))((seqM)(_write(restart), styled(infoOkFormat, _progress_text(progress))), _flush)  #354 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #356 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(print_progress, None, lambda: {"Progress": lambda: Progress, "IO": lambda: IO, "Unit": lambda: Unit})  #353 (line in Coconut source)


    @do  #358 (line in Coconut source)
    async def print_result(result: Result) -> IO[Unit]:  #359 (line in Coconut source)
        style, info_style = _styles(result)  #360 (line in Coconut source)
        time = (  #361 (line in Coconut source)
            f" ({result.resultTime:.2f}s)"  #362 (line in Coconut source)
            if result.resultTime * 10**6 >= min_micros  #363 (line in Coconut source)
            else "")  #364 (line in Coconut source)
        await _write(restart)  #366 (line in Coconut source)
        await styled(style, result.resultShortDescription + time + "\n")  #367 (line in Coconut source)
        await when(result.resultDescription != "", styled(  #368 (line in Coconut source)
            info_style,  #369 (line in Coconut source)
            f"{_indent(level + 1)}{_format_description(level + 1, result.resultDescription)}\n"))  #370 (line in Coconut source)
        await result.resultDetailsPrinter.printDetails(level, _coconut_partial(withConsoleFormat, colors))  #372 (line in Coconut source)
        return _flush  #373 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(print_result, None, lambda: {"Result": lambda: Result, "IO": lambda: IO, "Unit": lambda: Unit})  #358 (line in Coconut source)


    return PrintTest(name, (seqM)(_write(title), _flush), print_progress, print_result)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_test_output)  #338 (line in Coconut source)


def _styles(result: Result) -> (_coconut.typing.Tuple[ConsoleFormat, ConsoleFormat]):  #378 (line in Coconut source)
    """The formats of a result's short description, and of its description."""  #379 (line in Coconut source)
    _coconut_case_match_to_1 = result.resultOutcome  #380 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #381 (line in Coconut source)
    if TYPE_CHECKING:  #381 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #381 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Success):  #381 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_1, Success, 'Success', 0)  # type: _coconut_matched_fields  #381 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #381 (line in Coconut source)
            _coconut_case_match_check_1 = True  #381 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #381 (line in Coconut source)
        return (okFormat, infoOkFormat)  #381 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #382 (line in Coconut source)
        if TYPE_CHECKING:  #382 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #382 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Failure):  #382 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_1, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #382 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #382 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_temp_16[0]  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, TestDepFailed):  #382 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, TestDepFailed, 'TestDepFailed', 0)  # type: _coconut_matched_fields  #382 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #382 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #382 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #382 (line in Coconut source)
            return (skippedFormat, infoFailFormat)  #382 (line in Coconut source)
    return (failFormat, infoFailFormat)  #383 (line in Coconut source)


# Printing it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_styles)  #378 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def _until_done(  #389 (line in Coconut source)
    status: TVar[T.Any],  #390 (line in Coconut source)
    printProgress: _coconut.typing.Callable[[Progress], IO[T.Any]]  #391 (line in Coconut source)
    ) -> IO[Result]:  #392 (line in Coconut source)
    """Waits for a test's result, printing its progress."""  #393 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda old: (bind)(patiently(atomically((bind)(readTVar(status), _coconut_partial(_news, old)))),  #394 (line in Coconut source)
        (_coconut_lambda_partial(either,  #395 (line in Coconut source)
            lambda progress: (fmap)(const(Left(progress)), printProgress(progress)),  #396 (line in Coconut source)
            _coconut_base_compose(Right, (pure, 0, False)))))  #397 (line in Coconut source)
        , emptyProgress)  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_done)  #389 (line in Coconut source)


if TYPE_CHECKING:  #402 (line in Coconut source)
    @_coconut_tco  #402 (line in Coconut source)
    def _news(old: Progress, status: Status) -> STM[Either[Progress, Result]]:  #402 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Executing, 'Executing', 1)  # type: _coconut_matched_fields  #404 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Done, 'Done', 1)  # type: _coconut_matched_fields  #405 (line in Coconut source)
        if _coconut.isinstance(status, Executing):  #404 (line in Coconut source)
            progress = _coconut.fields_of(Executing)(status)[0]  #404 (line in Coconut source)
            if progress != old:  #404 (line in Coconut source)
                return pure(Left(progress))  #404 (line in Coconut source)
        if _coconut.isinstance(status, Done):  #405 (line in Coconut source)
            result = _coconut.fields_of(Done)(status)[0]  #405 (line in Coconut source)
            return pure(Right(result))  #405 (line in Coconut source)
        return retry  #406 (line in Coconut source)


else:  #402 (line in Coconut source)
    @_coconut_tco  #402 (line in Coconut source)
    @_coconut_match_params('2 old, status', {"old": 'Progress', "status": 'Status', "return": 'STM[Either[Progress, Result]]'})  #402 (line in Coconut source)
    def _news(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #402 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #402 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #402 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #402 (line in Coconut source)
        if not _coconut_match_check_1:  #404 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("old" not in _coconut_match_kwargs):  #404 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[0]  #404 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #404 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Executing):  #404 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Executing, 'Executing', 1)  # type: _coconut_matched_fields  #404 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #404 (line in Coconut source)
                        _coconut_match_set_name_progress = _coconut_match_temp_20[0]  #404 (line in Coconut source)
                        if not _coconut_match_kwargs:  #404 (line in Coconut source)
                            _coconut_match_check_1 = True  #404 (line in Coconut source)
            if _coconut_match_check_1:  #404 (line in Coconut source)
                old = _coconut_match_set_name_old  #404 (line in Coconut source)
                progress = _coconut_match_set_name_progress  #404 (line in Coconut source)
                if progress != old:  #404 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(Left(progress))  #404 (line in Coconut source)
                else:  #404 (line in Coconut source)
                    _coconut_match_check_1 = False  #404 (line in Coconut source)

        if not _coconut_match_check_1:  #405 (line in Coconut source)
            if _coconut_match_args_len == 2:  #405 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #405 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Done):  #405 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Done, 'Done', 1)  # type: _coconut_matched_fields  #405 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #405 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_22[0]  #405 (line in Coconut source)
                        if not _coconut_match_kwargs:  #405 (line in Coconut source)
                            _coconut_match_check_1 = True  #405 (line in Coconut source)
            if _coconut_match_check_1:  #405 (line in Coconut source)
                result = _coconut_match_set_name_result  #405 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Right(result))  #405 (line in Coconut source)

        if not _coconut_match_check_1:  #406 (line in Coconut source)
            if _coconut_match_args_len == 2:  #406 (line in Coconut source)
                if not _coconut_match_kwargs:  #406 (line in Coconut source)
                    _coconut_match_check_1 = True  #406 (line in Coconut source)
            if _coconut_match_check_1:  #406 (line in Coconut source)

                return retry  #406 (line in Coconut source)



        if _coconut_match_check_1 is False:  #402 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _news', _coconut_match_args, _coconut_match_kwargs)  #402 (line in Coconut source)




if TYPE_CHECKING:  #409 (line in Coconut source)
    _FoldTest = _coconut.TypeAliasType("_FoldTest", '_coconut.typing.Callable[[str, IO[T.Any], IO[Result], _coconut.typing.Callable[[Result], IO[T.Any]]], T.Any]')  # type: _coconut.typing.TypeAlias  #409 (line in Coconut source)
else:  #409 (line in Coconut source)
    _FoldTest = _coconut_type_alias('_FoldTest', '_coconut.typing.Callable[[str, IO[T.Any], IO[Result], _coconut.typing.Callable[[Result], IO[T.Any]]], T.Any]', _coconut.globals())  #409 (line in Coconut source)



@_coconut_tco  #412 (line in Coconut source)
def foldTestOutput(  #412 (line in Coconut source)
    foldTest: _FoldTest,  #413 (line in Coconut source)
    foldHeading: _coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any],  #414 (line in Coconut source)
    empty: T.Any,  #415 (line in Coconut source)
    output: TestOutput,  #416 (line in Coconut source)
    statuses: StatusMap  #417 (line in Coconut source)
    ) -> T.Any:  #418 (line in Coconut source)
    """
    foldTestOutput :: Monoid b => (String -> IO () -> IO Result -> (Result -> IO ()) -> b) -> (String -> IO () -> b -> b) -> TestOutput -> StatusMap -> b
    -- what's to be done for each test and heading, given how to print it and
    --  how to wait for the result; empty is the monoid's mempty
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of(_fold_output)(foldTest, foldHeading, empty, iter(statuses.values()), output)  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldTestOutput)  #412 (line in Coconut source)


if TYPE_CHECKING:  #427 (line in Coconut source)
    @_coconut_tco  #427 (line in Coconut source)
    def _fold_output(test: _FoldTest, heading: _coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any], empty: T.Any, statuses: T.Iterator[TVar[T.Any]], output: TestOutput) -> T.Any:  #427 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #427 (line in Coconut source)
            if _coconut.isinstance(output, PrintTest) or _coconut.isinstance(output, PrintHeading) or _coconut.isinstance(output, Skip) or _coconut.isinstance(output, Seq):  #427 (line in Coconut source)
                pass  #427 (line in Coconut source)
            else:  #427 (line in Coconut source)
                _coconut.match_must_be_total(output)  #427 (line in Coconut source)
        if _coconut.isinstance(output, PrintTest):  #435 (line in Coconut source)
            _coconut_case_name_2 = output.name  #435 (line in Coconut source)
            _coconut_case_start_0 = output.printName  #435 (line in Coconut source)
            progress = output.printProgress  #435 (line in Coconut source)
            end = output.printResult  #435 (line in Coconut source)
            return test(_coconut_case_name_2, _coconut_case_start_0, _until_done(next(statuses), progress), end)  #436 (line in Coconut source)
        if _coconut.isinstance(output, PrintHeading):  #437 (line in Coconut source)
            _coconut_case_name_3 = output.name  #437 (line in Coconut source)
            _coconut_case_start_1 = output.printHeading  #437 (line in Coconut source)
            body = output.body  #437 (line in Coconut source)
            return heading(_coconut_case_name_3, _coconut_case_start_1, _fold_output(test, heading, empty, statuses, body))  #438 (line in Coconut source)
        if _coconut.isinstance(output, Skip):  #439 (line in Coconut source)
            return empty  #439 (line in Coconut source)
        if _coconut.isinstance(output, Seq):  #440 (line in Coconut source)
            a = output.first  #440 (line in Coconut source)
            b = output.second  #440 (line in Coconut source)
            first = _fold_output(test, heading, empty, statuses, a)  #441 (line in Coconut source)
            return (mappend)(first, _fold_output(test, heading, empty, statuses, b))  #442 (line in Coconut source)


        raise _coconut.NotImplementedError  #427 (line in Coconut source)
else:  #427 (line in Coconut source)
    @_coconut_tco  #427 (line in Coconut source)
    @_coconut_match_params('5 test, heading, empty, statuses, output', {"test": '_FoldTest', "heading": '_coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any]', "empty": 'T.Any', "statuses": 'T.Iterator[TVar[T.Any]]', "output": 'TestOutput', "return": 'T.Any'})  #427 (line in Coconut source)
    def _fold_output(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #427 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #427 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #427 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #427 (line in Coconut source)
        if not _coconut_match_check_2:  #435 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("test" not in _coconut_match_kwargs) and ("statuses" not in _coconut_match_kwargs):  #435 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_args[0]  #435 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_match_args[3]  #435 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[4]  #435 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, PrintTest):  #435 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is PrintTest and _coconut.len(_coconut_match_temp_23) == 4 else _coconut_match_data_fields(_coconut_match_temp_23, PrintTest, 'PrintTest', 4)  #435 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #435 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[0]  #435 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_24[1]  #435 (line in Coconut source)
                        _coconut_match_set_name_progress = _coconut_match_temp_24[2]  #435 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_24[3]  #435 (line in Coconut source)
                        if not _coconut_match_kwargs:  #435 (line in Coconut source)
                            _coconut_match_check_2 = True  #435 (line in Coconut source)
            if _coconut_match_check_2:  #435 (line in Coconut source)
                test = _coconut_match_set_name_test  #435 (line in Coconut source)
                statuses = _coconut_match_set_name_statuses  #435 (line in Coconut source)
                name = _coconut_match_set_name_name  #435 (line in Coconut source)
                start = _coconut_match_set_name_start  #435 (line in Coconut source)
                progress = _coconut_match_set_name_progress  #435 (line in Coconut source)
                end = _coconut_match_set_name_end  #435 (line in Coconut source)

                return _coconut_tail_call_of(test)(name, start, _until_done(next(statuses), progress), end)  #436 (line in Coconut source)

        if not _coconut_match_check_2:  #437 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("test" not in _coconut_match_kwargs) and ("heading" not in _coconut_match_kwargs) and ("empty" not in _coconut_match_kwargs) and ("statuses" not in _coconut_match_kwargs):  #437 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_args[0]  #437 (line in Coconut source)
                _coconut_match_set_name_heading = _coconut_match_args[1]  #437 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #437 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_match_args[3]  #437 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[4]  #437 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, PrintHeading):  #437 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is PrintHeading and _coconut.len(_coconut_match_temp_25) == 3 else _coconut_match_data_fields(_coconut_match_temp_25, PrintHeading, 'PrintHeading', 3)  #437 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #437 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_26[0]  #437 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_26[1]  #437 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_26[2]  #437 (line in Coconut source)
                        if not _coconut_match_kwargs:  #437 (line in Coconut source)
                            _coconut_match_check_2 = True  #437 (line in Coconut source)
            if _coconut_match_check_2:  #437 (line in Coconut source)
                test = _coconut_match_set_name_test  #437 (line in Coconut source)
                heading = _coconut_match_set_name_heading  #437 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #437 (line in Coconut source)
                statuses = _coconut_match_set_name_statuses  #437 (line in Coconut source)
                name = _coconut_match_set_name_name  #437 (line in Coconut source)
                start = _coconut_match_set_name_start  #437 (line in Coconut source)
                body = _coconut_match_set_name_body  #437 (line in Coconut source)

                return _coconut_tail_call_of(heading)(name, start, _fold_output(test, heading, empty, statuses, body))  #438 (line in Coconut source)

        if not _coconut_match_check_2:  #439 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("empty" not in _coconut_match_kwargs):  #439 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #439 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[4]  #439 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Skip):  #439 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Skip and _coconut.len(_coconut_match_temp_27) == 0 else _coconut_match_data_fields(_coconut_match_temp_27, Skip, 'Skip', 0)  #439 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #439 (line in Coconut source)
                        if not _coconut_match_kwargs:  #439 (line in Coconut source)
                            _coconut_match_check_2 = True  #439 (line in Coconut source)
            if _coconut_match_check_2:  #439 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #439 (line in Coconut source)

                return empty  #439 (line in Coconut source)

        if not _coconut_match_check_2:  #440 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("test" not in _coconut_match_kwargs) and ("heading" not in _coconut_match_kwargs) and ("empty" not in _coconut_match_kwargs) and ("statuses" not in _coconut_match_kwargs):  #440 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_args[0]  #440 (line in Coconut source)
                _coconut_match_set_name_heading = _coconut_match_args[1]  #440 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #440 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_match_args[3]  #440 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[4]  #440 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Seq):  #440 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Seq and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, Seq, 'Seq', 2)  #440 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #440 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_30[0]  #440 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_30[1]  #440 (line in Coconut source)
                        if not _coconut_match_kwargs:  #440 (line in Coconut source)
                            _coconut_match_check_2 = True  #440 (line in Coconut source)
            if _coconut_match_check_2:  #440 (line in Coconut source)
                test = _coconut_match_set_name_test  #440 (line in Coconut source)
                heading = _coconut_match_set_name_heading  #440 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #440 (line in Coconut source)
                statuses = _coconut_match_set_name_statuses  #440 (line in Coconut source)
                a = _coconut_match_set_name_a  #440 (line in Coconut source)
                b = _coconut_match_set_name_b  #440 (line in Coconut source)

                first = _fold_output(test, heading, empty, statuses, a)  #441 (line in Coconut source)
                return _coconut_tail_call_of((mappend))(first, _fold_output(test, heading, empty, statuses, b))  #442 (line in Coconut source)



        if _coconut_match_check_2 is False:  #427 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fold_output', _coconut_match_args, _coconut_match_kwargs)  #427 (line in Coconut source)




class _Printing(_coconut.typing.NamedTuple("_Printing", [("run", 'IO[T.Any]'), ("hasTests", 'bool')])):  #445 (line in Coconut source)
    """How to print part of a tree, and whether there are any tests in it."""  #446 (line in Coconut source)

    __slots__ = ()  #445 (line in Coconut source)
    _coconut_is_data = True  #445 (line in Coconut source)
    __match_args__ = ('run', 'hasTests')  #445 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #445 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #445 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #445 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #445 (line in Coconut source)
    def __eq__(self, other):  #445 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #445 (line in Coconut source)
    def __hash__(self):  #445 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #445 (line in Coconut source)
    if not TYPE_CHECKING:  #445 (line in Coconut source)
        run: IO[T.Any]  #445 (line in Coconut source)
        hasTests: bool  #445 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #445 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #445 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #445 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #445 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #445 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run, hasTests,) = _coconut.data_field_getters(2)  #445 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #445 (line in Coconut source)
    def __new__(cls, run: IO[T.Any], hasTests: bool=True):  #445 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (run, hasTests))  #445 (line in Coconut source)
    if not TYPE_CHECKING:  #445 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #445 (line in Coconut source)
        _field_defaults = {"hasTests": __new__.__defaults__[0]}  #445 (line in Coconut source)

    def __mappend__(self, other: _Printing) -> _Printing:  #448 (line in Coconut source)
        return _Printing((seqM)(self.run, other.run), self.hasTests or other.hasTests)  #449 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run', 'hasTests'))  #449 (line in Coconut source)

def _console_output(output: TestOutput, statuses: StatusMap) -> IO[T.Any]:  #452 (line in Coconut source)
    _coconut_where_nothing_printed_0 = _Printing(IO.__pure__(()), False)  #460 (line in Coconut source)


    return foldTestOutput(  #453 (line in Coconut source)
        lambda _, start, result, end: _Printing((bind)((seqM)(start, result), end)),  #454 (line in Coconut source)
        lambda _, heading, body: _Printing(  #455 (line in Coconut source)
            (seqM)(heading, body.run), True  #456 (line in Coconut source)
        ) if body.hasTests else  #457 (line in Coconut source)
        _coconut_where_nothing_printed_0, _coconut_where_nothing_printed_0, output, statuses  #458 (line in Coconut source)
        ).run  #459 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_console_output)  #452 (line in Coconut source)


class _Hiding(_coconut.typing.NamedTuple("_Hiding", [("run", 'IO[bool]')])):  #463 (line in Coconut source)
    """Prints part of a tree without its successes, saying whether there were any failures."""  #464 (line in Coconut source)

    __slots__ = ()  #463 (line in Coconut source)
    _coconut_is_data = True  #463 (line in Coconut source)
    __match_args__ = ('run',)  #463 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #463 (line in Coconut source)
    def __eq__(self, other):  #463 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #463 (line in Coconut source)
    def __hash__(self):  #463 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #463 (line in Coconut source)
    if not TYPE_CHECKING:  #463 (line in Coconut source)
        run: IO[bool]  #463 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #463 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #463 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #463 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #463 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #463 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #463 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #463 (line in Coconut source)

    def __mappend__(self, other: _Hiding) -> _Hiding:  #466 (line in Coconut source)
        return _Hiding((bind)(self.run, (lambda a: (fmap)(lambda b: a or b, other.run))))  #467 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #467 (line in Coconut source)

def _output_hiding_successes(output: TestOutput, statuses: StatusMap) -> IO[T.Any]:  #470 (line in Coconut source)
    """Prints everything, and then clears the successes."""  #471 (line in Coconut source)
    return foldTestOutput(  #472 (line in Coconut source)
        lambda _, start, result, end: _Hiding((bind)((seqM)(start, result), (lambda r:  #473 (line in Coconut source)
        (fmap)(const(not resultSuccessful(r)), (  #475 (line in Coconut source)
            _write(_clear_line) if resultSuccessful(r) else end(r)))))),  #474 (line in Coconut source)
        lambda _, heading, body: _Hiding((bind)((seqM)(heading, body.run), (lambda failed:  #476 (line in Coconut source)
        (fmap)(const(failed), (  #478 (line in Coconut source)
            pure(()) if failed else _write("\x1b[1F" + _clear_line)))))),  #477 (line in Coconut source)
        _Hiding(IO.__pure__(False)), output, statuses  #479 (line in Coconut source)
        ).run  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_output_hiding_successes)  #470 (line in Coconut source)


class _Streaming(_coconut.typing.NamedTuple("_Streaming", [("run", '_coconut.typing.Callable[[_coconut.typing.Sequence[IO[T.Any]]], IO[_coconut.typing.Sequence[IO[T.Any]]]]')])):  #483 (line in Coconut source)
    """Prints part of a tree, given the headings that haven't been printed yet, for those that still haven't been."""  #484 (line in Coconut source)

    __slots__ = ()  #483 (line in Coconut source)
    _coconut_is_data = True  #483 (line in Coconut source)
    __match_args__ = ('run',)  #483 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #483 (line in Coconut source)
    def __eq__(self, other):  #483 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #483 (line in Coconut source)
    def __hash__(self):  #483 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #483 (line in Coconut source)
    if not TYPE_CHECKING:  #483 (line in Coconut source)
        run: _coconut.typing.Callable[[_coconut.typing.Sequence[IO[T.Any]]], IO[_coconut.typing.Sequence[IO[T.Any]]]]  #483 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #483 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #483 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #483 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #483 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #483 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #483 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #483 (line in Coconut source)

    def __mappend__(self, other: _Streaming) -> _Streaming:  #486 (line in Coconut source)
        return _Streaming(lambda headings: (bind)(self.run(headings), other.run))  #487 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #487 (line in Coconut source)

@_coconut_tco  #490 (line in Coconut source)
def _stream_hiding_successes(output: TestOutput, statuses: StatusMap) -> IO[T.Any]:  #490 (line in Coconut source)
    """Prints each failure, after the headings above it that haven't been printed."""  #491 (line in Coconut source)
    return _coconut_tail_call_of(foldTestOutput(  #492 (line in Coconut source)
        lambda _, start, result, end: _Streaming(lambda headings: (bind)(result, (lambda r: (  #493 (line in Coconut source)
            IO.__pure__(headings) if resultSuccessful(r) else (  #494 (line in Coconut source)
                (fmap)(const(()), reduce(seqM, [*headings, start, end(r)]))))))),  #495 (line in Coconut source)
        lambda _, heading, body: _Streaming(lambda headings:  #498 (line in Coconut source)
            ((fmap)(lambda left: left[:len(headings)], body.run([*headings, heading])))),  #500 (line in Coconut source)
        _Streaming(IO.__pure__), output, statuses  #502 (line in Coconut source)
        ).run)(())  #503 (line in Coconut source)


# Statistics:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_hiding_successes)  #490 (line in Coconut source)


class Statistics(_coconut.typing.NamedTuple("Statistics", [("statTotal", 'int'), ("statFailures", 'int')])):  #509 (line in Coconut source)
    """
    data Statistics = Statistics {statTotal :: Int, statFailures :: Int}
    -- a Monoid
    """  #513 (line in Coconut source)

    __slots__ = ()  #509 (line in Coconut source)
    _coconut_is_data = True  #509 (line in Coconut source)
    __match_args__ = ('statTotal', 'statFailures')  #509 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #509 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #509 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #509 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #509 (line in Coconut source)
    def __eq__(self, other):  #509 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #509 (line in Coconut source)
    def __hash__(self):  #509 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #509 (line in Coconut source)
    if not TYPE_CHECKING:  #509 (line in Coconut source)
        statTotal: int  #509 (line in Coconut source)
        statFailures: int  #509 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #509 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #509 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #509 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #509 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #509 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (statTotal, statFailures,) = _coconut.data_field_getters(2)  #509 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #509 (line in Coconut source)

    def __mappend__(self, other: Statistics) -> Statistics:  #515 (line in Coconut source)
        return Statistics(  #516 (line in Coconut source)
            self.statTotal + other.statTotal, self.statFailures + other.statFailures)  #517 (line in Coconut source)


    @staticmethod  #520 (line in Coconut source)
    def __mempty__() -> Statistics:  #521 (line in Coconut source)
        return Statistics(0, 0)  #521 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('statTotal', 'statFailures'))  #521 (line in Coconut source)

@_coconut_tco  #524 (line in Coconut source)
def computeStatistics(statuses: StatusMap) -> IO[Statistics]:  #524 (line in Coconut source)
    """
    computeStatistics :: StatusMap -> IO Statistics
    -- waits for all of the tests
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of(foldM)(  #529 (line in Coconut source)
        lambda total, status: (fmap)(  #530 (line in Coconut source)
            lambda result: (mappend)(total, Statistics(1, int(not resultSuccessful(result)))),  #531 (line in Coconut source)
        _until_done(status, const(IO.__pure__(())))),  #530 (line in Coconut source)
        Statistics(0, 0),  #533 (line in Coconut source)
        statuses.values())  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeStatistics)  #524 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def _statistics(colors: bool, stats: Statistics, ending: str) -> IO[Unit]:  #538 (line in Coconut source)
    if stats.statFailures:  #541 (line in Coconut source)
        return _coconut_tail_call_of(withConsoleFormat)(colors, failFormat, _write(  #539 (line in Coconut source)
            f"{stats.statFailures} out of {stats.statTotal} tests failed{ending}\n"))  #540 (line in Coconut source)
    return _coconut_tail_call_of(withConsoleFormat)(  #542 (line in Coconut source)
            colors, okFormat, _write(f"All {stats.statTotal} tests passed{ending}\n"))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statistics)  #538 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def printStatistics(colors: bool, stats: Statistics, time: Time) -> IO[Unit]:  #548 (line in Coconut source)
    """
    printStatistics :: (?colors :: Bool) => Statistics -> Time -> IO ()
    """  #551 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_write("\n"), _statistics(colors, stats, f" ({time:.2f}s)"))  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printStatistics)  #548 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def printStatisticsNoTime(colors: bool, stats: Statistics) -> IO[Unit]:  #555 (line in Coconut source)
    """
    printStatisticsNoTime :: (?colors :: Bool) => Statistics -> IO ()
    """  #558 (line in Coconut source)
    return _coconut_tail_call_of(_statistics)(colors, stats, "")  #559 (line in Coconut source)


# The reporter:


#: consoleTestReporterOptions :: [OptionDescription]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(printStatisticsNoTime)  #555 (line in Coconut source)


consoleTestReporterOptions = [  #566 (line in Coconut source)
    Option(Quiet),  #567 (line in Coconut source)
    Option(HideSuccesses),  #568 (line in Coconut source)
    Option(MinDurationToReport),  #569 (line in Coconut source)
    Option(UseColor),  #570 (line in Coconut source)
    Option(AnsiTricks)]  #571 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def consoleTestReporterWithHook(hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]]) -> Ingredient:  #575 (line in Coconut source)
    """
    consoleTestReporterWithHook :: ([TestName] -> Result -> IO Result) -> Ingredient
    -- consoleTestReporter, with something that can change the results before
    --  they're printed, given the test's name and those of its groups, from
    --  the inside out
    """  #581 (line in Coconut source)
    return _coconut_tail_call_of(TestReporter)(  #582 (line in Coconut source)
        consoleTestReporterOptions,  #583 (line in Coconut source)
        lambda options, tree: Just(_coconut_partial(_report, hook, options, tree)))  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consoleTestReporterWithHook)  #575 (line in Coconut source)


@do  #588 (line in Coconut source)
async def _report(  #589 (line in Coconut source)
    hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]],  #590 (line in Coconut source)
    options: OptionSet,  #591 (line in Coconut source)
    tree: TestTree,  #592 (line in Coconut source)
    statuses: StatusMap  #593 (line in Coconut source)
    ) -> IO[_coconut.typing.Callable[[Time], IO[bool]]]:  #594 (line in Coconut source)
    is_terminal = await IO(  #595 (line in Coconut source)
        lambda: _sys.stdout.isatty() and _os.environ.get("TERM") != "dumb")  #596 (line in Coconut source)
    colors = useColor(  #598 (line in Coconut source)
        lookupOption(UseColor, options), is_terminal and "NO_COLOR" not in _os.environ)  #599 (line in Coconut source)
    used = changeOption(  #601 (line in Coconut source)
        AnsiTricks, lambda old: AnsiTricks(old.getAnsiTricks and is_terminal), options)  #602 (line in Coconut source)
    tricks = lookupOption(AnsiTricks, used).getAnsiTricks  #604 (line in Coconut source)

    @do  #606 (line in Coconut source)
    async def finish(time: Time) -> IO[bool]:  #607 (line in Coconut source)
        stats = await computeStatistics(statuses)  #608 (line in Coconut source)
        await when(not quiet, printStatistics(colors, stats, time))  #609 (line in Coconut source)
        return pure(stats.statFailures == 0)  #610 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(finish, None, lambda: {"Time": lambda: Time, "IO": lambda: IO, "bool": lambda: bool})  #606 (line in Coconut source)


    quiet = lookupOption(Quiet, options).isQuiet  #612 (line in Coconut source)
    if quiet:  #613 (line in Coconut source)
# (finish waits for the tests, but they'd be stopped before then)
        await computeStatistics(statuses)  #615 (line in Coconut source)
    else:  #616 (line in Coconut source)
        show_all = _printer(lookupOption(HideSuccesses, options).isHiding, tricks)  #617 (line in Coconut source)
        printing = show_all(  #618 (line in Coconut source)
            applyHook(hook, buildTestOutput(colors, used, tree)), statuses)  #619 (line in Coconut source)
        await (  #621 (line in Coconut source)
            (finally_)(  #624 (line in Coconut source)
            (seqM)(  #623 (line in Coconut source)
            _write("\x1b[?25l"),  #622 (line in Coconut source)
            printing),  #623 (line in Coconut source)
            ((seqM)(_write("\x1b[?25h"), _flush)))  #624 (line in Coconut source)
            if tricks  #625 (line in Coconut source)
            else printing)  #626 (line in Coconut source)
    return pure(finish)  #628 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #588 (line in Coconut source)


def _printer(hiding: bool, tricks: bool) -> _coconut.typing.Callable[[TestOutput, StatusMap], IO[T.Any]]:  #631 (line in Coconut source)
    return (  #632 (line in Coconut source)
        _console_output  #633 (line in Coconut source)
        if not hiding  #634 (line in Coconut source)
        else _output_hiding_successes  #635 (line in Coconut source)
        if tricks  #636 (line in Coconut source)
        else _stream_hiding_successes)  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_printer)  #631 (line in Coconut source)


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

        if _coconut.isinstance(tests, _coconut.abc.Sequence) and not _coconut.isinstance(tests, (_coconut.str, _coconut.bytes)) and _coconut.len(tests) == 1:  #662 (line in Coconut source)
            return ERE(name)  #662 (line in Coconut source)
        if _coconut.isinstance(groups, _coconut.abc.Sequence) and not _coconut.isinstance(groups, (_coconut.str, _coconut.bytes)) and _coconut.len(groups) == 0:  #663 (line in Coconut source)
            return EQ(Field(IntLit(0)), StringLit(name))  #663 (line in Coconut source)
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
                    if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 1):  #662 (line in Coconut source)
                        if not _coconut_match_kwargs:  #662 (line in Coconut source)
                            _coconut_match_check_3 = True  #662 (line in Coconut source)
                if _coconut_match_check_3:  #662 (line in Coconut source)
                    name = _coconut_match_set_name_name  #662 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #662 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _narrowed\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #662 (line in Coconut source)

                    return _coconut_tail_call_of(ERE)(name)  #662 (line in Coconut source)

            if not _coconut_match_check_3:  #663 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs):  #663 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[1]  #663 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2]  #663 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 0):  #663 (line in Coconut source)
                        if not _coconut_match_kwargs:  #663 (line in Coconut source)
                            _coconut_match_check_3 = True  #663 (line in Coconut source)
                if _coconut_match_check_3:  #663 (line in Coconut source)
                    name = _coconut_match_set_name_name  #663 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #663 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _narrowed\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #663 (line in Coconut source)

                    return _coconut_tail_call_of(EQ)(Field(IntLit(0)), StringLit(name))  #663 (line in Coconut source)

            if not _coconut_match_check_3:  #664 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tests" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #664 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable)):  #664 (line in Coconut source)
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
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _narrowed\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #664 (line in Coconut source)

                    longer = f"{group}.{name}"  #665 (line in Coconut source)
                    try:  #666 (line in Coconut source)
                        _coconut_tre_check_0 = _narrowed is _coconut_recursive_func_0  #666 (line in Coconut source)
                    except _coconut.NameError:  #666 (line in Coconut source)
                        _coconut_tre_check_0 = False  #666 (line in Coconut source)
                    if _coconut_tre_check_0:  #666 (line in Coconut source)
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
