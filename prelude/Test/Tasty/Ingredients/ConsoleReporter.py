#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdb353eac

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from prelude.Test.Tasty.Ingredients import Ingredient  #25 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import TestReporter  #25 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ListTests import testsNames  #26 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #27 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #27 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #27 (line in Coconut source)
from prelude.Test.Tasty.Options import changeOption  #27 (line in Coconut source)
from prelude.Test.Tasty.Options import idm  #27 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #27 (line in Coconut source)
from prelude.Test.Tasty.Options import mkFlagCLParser  #27 (line in Coconut source)
from prelude.Test.Tasty.Options import mkOptionCLParser  #27 (line in Coconut source)
from prelude.Test.Tasty.Options import safeReadBool  #27 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import parseDuration  #30 (line in Coconut source)
from prelude.Test.Tasty.Patterns import TestPattern  #31 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Printer import printAwkExpr  #32 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import And  #33 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import EQ  #33 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import ERE  #33 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Expr  #33 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Field  #33 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import IntLit  #33 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import StringLit  #33 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import ConsoleFormat  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import failFormat  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import infoFailFormat  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import infoOkFormat  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import okFormat  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import skippedFormat  #34 (line in Coconut source)
from prelude.Test.Tasty.Run import Done  #37 (line in Coconut source)
from prelude.Test.Tasty.Run import Executing  #37 (line in Coconut source)
from prelude.Test.Tasty.Run import Status  #37 (line in Coconut source)
from prelude.Test.Tasty.Run import StatusMap  #37 (line in Coconut source)
from prelude.Test.Tasty.Run import patiently  #37 (line in Coconut source)


# Options:


@deriving(Ord)  #43 (line in Coconut source)
class Quiet(_coconut.typing.NamedTuple("Quiet", [("isQuiet", 'bool')]), IsOption):  #44 (line in Coconut source)
    """
    newtype Quiet = Quiet Bool
    """  #47 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('isQuiet',)  #44 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        isQuiet: bool  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isQuiet,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    __optionName__ = "quiet"  #48 (line in Coconut source)
    __optionHelp__ = "Do not produce any output; indicate success only by the exit code"  #49 (line in Coconut source)

    @staticmethod  #51 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    def __defaultValue__() -> Quiet:  #52 (line in Coconut source)
        return _coconut_tail_call_of(Quiet)(False)  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[Quiet]:  #55 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Quiet, safeReadBool(text))  #55 (line in Coconut source)


    @classmethod  #57 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #58 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(short("q"), Quiet(True))  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isQuiet',))  #58 (line in Coconut source)

@deriving(Ord)  #61 (line in Coconut source)
class HideSuccesses(_coconut.typing.NamedTuple("HideSuccesses", [("isHiding", 'bool')]), IsOption):  #62 (line in Coconut source)
    """
    newtype HideSuccesses = HideSuccesses Bool
    """  #65 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('isHiding',)  #62 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        isHiding: bool  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isHiding,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    __optionName__ = "hide-successes"  #66 (line in Coconut source)
    __optionHelp__ = "Do not print tests that passed successfully"  #67 (line in Coconut source)

    @staticmethod  #69 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def __defaultValue__() -> HideSuccesses:  #70 (line in Coconut source)
        return _coconut_tail_call_of(HideSuccesses)(False)  #70 (line in Coconut source)


    @staticmethod  #72 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HideSuccesses]:  #73 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(HideSuccesses, safeReadBool(text))  #73 (line in Coconut source)


    @classmethod  #75 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #76 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(idm, HideSuccesses(True))  #76 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isHiding',))  #76 (line in Coconut source)

@deriving(Ord)  #79 (line in Coconut source)
class MinDurationToReport(_coconut.typing.NamedTuple("MinDurationToReport", [("minDurationMicros", 'int')]), IsOption):  #80 (line in Coconut source)
    """
    newtype MinDurationToReport = MinDurationToReport {minDurationMicros :: Integer}
    """  #83 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('minDurationMicros',)  #80 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #80 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #80 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        minDurationMicros: int  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (minDurationMicros,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    __optionName__ = "min-duration-to-report"  #84 (line in Coconut source)
    __optionHelp__ = (  #85 (line in Coconut source)
        "The minimum amount of time a test can take before tasty prints timing information"  #86 (line in Coconut source)
        + " (suffixes: ms,s,m,h; default: s)")  #87 (line in Coconut source)

    @staticmethod  #90 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def __defaultValue__() -> MinDurationToReport:  #91 (line in Coconut source)
        return _coconut_tail_call_of(MinDurationToReport)(10000)  #91 (line in Coconut source)


    @staticmethod  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[MinDurationToReport]:  #94 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(MinDurationToReport, parseDuration(text))  #94 (line in Coconut source)


    @classmethod  #96 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #97 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("DURATION"))  #97 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('minDurationMicros',))  #97 (line in Coconut source)

@deriving(Ord)  #100 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('UseColor'))  #101 (line in Coconut source)
class _coconut_union_UseColor(_coconut.union_base, IsOption):  #101 (line in Coconut source)
    """
    data UseColor = Never | Always | Auto
    -- Auto is for only in a terminal
    """  #105 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    if TYPE_CHECKING:  #101 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Never], _coconut.typing.Type[Always], _coconut.typing.Type[Auto]], ...]]'  #101 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UseColor]]'  #101 (line in Coconut source)
    else:  #101 (line in Coconut source)
        _coconut_union_variants = ('Never', 'Always', 'Auto')  #101 (line in Coconut source)
    __optionName__ = "color"  #110 (line in Coconut source)
    __optionHelp__ = "When to use colored output"  #111 (line in Coconut source)

    @staticmethod  #113 (line in Coconut source)
    def __defaultValue__() -> UseColor:  #114 (line in Coconut source)
        return Auto()  #114 (line in Coconut source)


    @staticmethod  #116 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[UseColor]:  #117 (line in Coconut source)
        return next((Just(x) for x in (Never(), Always(), Auto()) if _shown(x) == text.lower()), nothing)  #118 (line in Coconut source)


    @staticmethod  #120 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def __showDefaultValue__(x: UseColor) -> Maybe[str]:  #121 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_shown(x))  #121 (line in Coconut source)


    @classmethod  #123 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #124 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("never|always|auto"))  #124 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #101 (line in Coconut source)
class Never(_coconut_union_UseColor, _coconut.collections.namedtuple("Never", ()), _coconut.union_variant, IsOption):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ()  #106 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)

class Always(_coconut_union_UseColor, _coconut.collections.namedtuple("Always", ()), _coconut.union_variant, IsOption):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ()  #107 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #107 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #107 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)

class Auto(_coconut_union_UseColor, _coconut.collections.namedtuple("Auto", ()), _coconut.union_variant, IsOption):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ()  #108 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #108 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #108 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)

if TYPE_CHECKING:  #101 (line in Coconut source)
    UseColor = Never | Always | Auto  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    _coconut_union_UseColor.__union_variants__ = (Never, Always, Auto)  #101 (line in Coconut source)
    _coconut_union_UseColor.__union__ = _coconut_union_UseColor  #101 (line in Coconut source)
    UseColor = _coconut_union_UseColor  #101 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def _shown(x: UseColor) -> str:  #127 (line in Coconut source)
    return _coconut_tail_call_of(type(x).__name__.lower)()  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #127 (line in Coconut source)


def useColor(when_: UseColor, isTerm: bool) -> bool:  #130 (line in Coconut source)
    """
    useColor :: UseColor -> Bool -> Bool
    """  #133 (line in Coconut source)
    _coconut_case_match_to_0 = when_  #134 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #135 (line in Coconut source)
    if TYPE_CHECKING:  #135 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #135 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Never):  #135 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, Never, 'Never', 0)  #135 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #135 (line in Coconut source)
            _coconut_case_match_check_0 = True  #135 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #135 (line in Coconut source)
        return False  #135 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #136 (line in Coconut source)
        if TYPE_CHECKING:  #136 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #136 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Always):  #136 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, Always, 'Always', 0)  #136 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #136 (line in Coconut source)
                _coconut_case_match_check_0 = True  #136 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #136 (line in Coconut source)
            return True  #136 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #137 (line in Coconut source)
        if TYPE_CHECKING:  #137 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #137 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Auto):  #137 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, Auto, 'Auto', 0)  #137 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #137 (line in Coconut source)
                _coconut_case_match_check_0 = True  #137 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #137 (line in Coconut source)
            return isTerm  #137 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #134 (line in Coconut source)
        if TYPE_CHECKING:  #134 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #134 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Never) or _coconut.isinstance(_coconut_case_match_to_0, Always) or _coconut.isinstance(_coconut_case_match_to_0, Auto):  #134 (line in Coconut source)
                _coconut.match_already_handled()  #134 (line in Coconut source)
            else:  #134 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #134 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #134 (line in Coconut source)

    raise _coconut_MatchError('match when_:', _coconut_case_match_to_0)  #134 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(useColor)  #130 (line in Coconut source)


class AnsiTricks(_coconut.typing.NamedTuple("AnsiTricks", [("getAnsiTricks", 'bool')]), IsOption):  #140 (line in Coconut source)
    """
    newtype AnsiTricks = AnsiTricks {getAnsiTricks :: Bool}
    """  #143 (line in Coconut source)
    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('getAnsiTricks',)  #140 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #140 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #140 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        getAnsiTricks: bool  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAnsiTricks,) = _coconut.data_field_getters(1)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)
    __optionName__ = "ansi-tricks"  #144 (line in Coconut source)
    __optionHelp__ = "Enable various ANSI terminal tricks. Can be set to 'true' or 'false'."  #145 (line in Coconut source)

    @staticmethod  #147 (line in Coconut source)
    def __defaultValue__() -> AnsiTricks:  #148 (line in Coconut source)
        return AnsiTricks(True)  #148 (line in Coconut source)


    @staticmethod  #150 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[AnsiTricks]:  #151 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(AnsiTricks, safeReadBool(text))  #151 (line in Coconut source)


    @staticmethod  #153 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def __showDefaultValue__(x: AnsiTricks) -> Maybe[str]:  #154 (line in Coconut source)
        return _coconut_tail_call_of(Just)(str(x.getAnsiTricks).lower())  #154 (line in Coconut source)


# Writing:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAnsiTricks',))  #154 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def _write(text: str) -> IO[Unit]:  #160 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: _sys.stdout.write(text)))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #160 (line in Coconut source)


_flush: IO[Unit] = IO(lambda: ident((), side_effect=lambda _: _sys.stdout.flush()))  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def withConsoleFormat(colors: bool, style: ConsoleFormat, action: IO[T.Any]) -> IO[T.Any]:  #166 (line in Coconut source)
    """
    withConsoleFormat :: (?colors :: Bool) => ConsoleFormatPrinter
    -- runs an action whose output has a format, if there are colors
    """  #170 (line in Coconut source)
    if colors:  #171 (line in Coconut source)
        return _coconut_tail_call_of((finally_))(((seqM)(_write(f"\x1b[{style.codes}m"), action)), _write("\x1b[0m"))  #171 (line in Coconut source)
    return action  #171 (line in Coconut source)


#: what goes to the start of the line, and clears it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConsoleFormat)  #166 (line in Coconut source)


_clear_line = "\r\x1b[2K"  #175 (line in Coconut source)


# What there is to print:


class _coconut_union_TestOutput(_coconut.union_base):  #181 (line in Coconut source)
    """
    data TestOutput
      = PrintTest String (IO ()) (Progress -> IO ()) (Result -> IO ())
      | PrintHeading String (IO ()) TestOutput
      | Skip
      | Seq TestOutput TestOutput
    -- a Monoid: how to print a test's name, its progress, and its result, or
    --  the name of a group and what's in it
    """  #190 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    if TYPE_CHECKING:  #181 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PrintTest], _coconut.typing.Type[PrintHeading], _coconut.typing.Type[Skip], _coconut.typing.Type[Seq]], ...]]'  #181 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TestOutput]]'  #181 (line in Coconut source)
    else:  #181 (line in Coconut source)
        _coconut_union_variants = ('PrintTest', 'PrintHeading', 'Skip', 'Seq')  #181 (line in Coconut source)

    def __mappend__(self: TestOutput, other: TestOutput) -> TestOutput:  # pyright: ignore[reportGeneralTypeIssues]  #198 (line in Coconut source)
        return Seq(self, other)  #198 (line in Coconut source)


    @staticmethod  #200 (line in Coconut source)
    def __mempty__() -> TestOutput:  #201 (line in Coconut source)
        return Skip()  #201 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #181 (line in Coconut source)
_coconut.class_named(_coconut_py_str('TestOutput'))(_coconut_union_TestOutput)  #181 (line in Coconut source)
class PrintTest(_coconut_union_TestOutput, _coconut.typing.NamedTuple("PrintTest", [("name", 'str'), ("printName", 'IO[T.Any]'), ("printProgress", '_coconut.typing.Callable[[Progress], IO[T.Any]]'), ("printResult", '_coconut.typing.Callable[[Result], IO[T.Any]]')]), _coconut.union_variant):  #191 (line in Coconut source)
    __slots__ = ()  #191 (line in Coconut source)
    _coconut_is_data = True  #191 (line in Coconut source)
    __match_args__ = ('name', 'printName', 'printProgress', 'printResult')  #191 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #191 (line in Coconut source)
    def __eq__(self, other):  #191 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #191 (line in Coconut source)
    def __hash__(self):  #191 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        name: str  #191 (line in Coconut source)
        printName: IO[T.Any]  #191 (line in Coconut source)
        printProgress: _coconut.typing.Callable[[Progress], IO[T.Any]]  #191 (line in Coconut source)
        printResult: _coconut.typing.Callable[[Result], IO[T.Any]]  #191 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #191 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #191 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #191 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #191 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #191 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, printName, printProgress, printResult,) = _coconut.data_field_getters(4)  #191 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #191 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'printName', 'printProgress', 'printResult'))  #191 (line in Coconut source)
class PrintHeading(_coconut_union_TestOutput, _coconut.typing.NamedTuple("PrintHeading", [("name", 'str'), ("printHeading", 'IO[T.Any]'), ("body", 'TestOutput')]), _coconut.union_variant):  #194 (line in Coconut source)
    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ('name', 'printHeading', 'body')  #194 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        name: str  #194 (line in Coconut source)
        printHeading: IO[T.Any]  #194 (line in Coconut source)
        body: TestOutput  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #194 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #194 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, printHeading, body,) = _coconut.data_field_getters(3)  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'printHeading', 'body'))  #194 (line in Coconut source)
class Skip(_coconut_union_TestOutput, _coconut.collections.namedtuple("Skip", ()), _coconut.union_variant):  #195 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ()  #195 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)

class Seq(_coconut_union_TestOutput, _coconut.typing.NamedTuple("Seq", [("first", 'TestOutput'), ("second", 'TestOutput')]), _coconut.union_variant):  #196 (line in Coconut source)
    __slots__ = ()  #196 (line in Coconut source)
    _coconut_is_data = True  #196 (line in Coconut source)
    __match_args__ = ('first', 'second')  #196 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #196 (line in Coconut source)
    def __eq__(self, other):  #196 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #196 (line in Coconut source)
    def __hash__(self):  #196 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #196 (line in Coconut source)
    if not TYPE_CHECKING:  #196 (line in Coconut source)
        first: TestOutput  #196 (line in Coconut source)
        second: TestOutput  #196 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #196 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #196 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #196 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #196 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #196 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #196 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #196 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #196 (line in Coconut source)
if TYPE_CHECKING:  #181 (line in Coconut source)
    TestOutput = PrintTest | PrintHeading | Skip | Seq  #181 (line in Coconut source)
else:  #181 (line in Coconut source)
    _coconut_union_TestOutput.__union_variants__ = (PrintTest, PrintHeading, Skip, Seq)  #181 (line in Coconut source)
    _coconut_union_TestOutput.__union__ = _coconut_union_TestOutput  #181 (line in Coconut source)
    TestOutput = _coconut_union_TestOutput  #181 (line in Coconut source)

if TYPE_CHECKING:  #204 (line in Coconut source)
    def applyHook(hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]], output: TestOutput, path: _coconut.typing.Sequence[TestName]=_coconut.typing.cast(_coconut.typing.Any, ...)) -> TestOutput:  #204 (line in Coconut source)
        """
    applyHook :: ([TestName] -> Result -> IO Result) -> TestOutput -> TestOutput
    -- changes each result before it's printed; the names are the test's, and
    --  those of the groups it's in, from the inside out
    """  #204 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #204 (line in Coconut source)
            if _coconut.isinstance(output, PrintTest) or _coconut.isinstance(output, PrintHeading) or _coconut.isinstance(output, Seq) or _coconut.isinstance(output, Skip):  #204 (line in Coconut source)
                pass  #204 (line in Coconut source)
            else:  #204 (line in Coconut source)
                _coconut.match_must_be_total(output)  #204 (line in Coconut source)
        if _coconut.isinstance(output, PrintTest):  #211 (line in Coconut source)
            _coconut_case_name_0 = output.name  #211 (line in Coconut source)
            start = output.printName  #211 (line in Coconut source)
            progress = output.printProgress  #211 (line in Coconut source)
            end = output.printResult  #211 (line in Coconut source)
            return PrintTest(_coconut_case_name_0, start, progress, lambda result: (bind)(hook([_coconut_case_name_0, *path], result), end))  #212 (line in Coconut source)
        if _coconut.isinstance(output, PrintHeading):  #213 (line in Coconut source)
            _coconut_case_name_1 = output.name  #213 (line in Coconut source)
            heading = output.printHeading  #213 (line in Coconut source)
            body = output.body  #213 (line in Coconut source)
            return PrintHeading(_coconut_case_name_1, heading, applyHook(hook, body, [_coconut_case_name_1, *path]))  #214 (line in Coconut source)
        if _coconut.isinstance(output, Seq):  #215 (line in Coconut source)
            a = output.first  #215 (line in Coconut source)
            b = output.second  #215 (line in Coconut source)
            return Seq(applyHook(hook, a, path), applyHook(hook, b, path))  #215 (line in Coconut source)
        if _coconut.isinstance(output, Skip):  #216 (line in Coconut source)
            return Skip()  #216 (line in Coconut source)


        raise _coconut.NotImplementedError  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    @_coconut_match_params('2 hook, output, path=()', {"hook": '_coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]]', "output": 'TestOutput', "path": '_coconut.typing.Sequence[TestName]', "return": 'TestOutput'})  #204 (line in Coconut source)
    def applyHook(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #204 (line in Coconut source)
        """
    applyHook :: ([TestName] -> Result -> IO Result) -> TestOutput -> TestOutput
    -- changes each result before it's printed; the names are the test's, and
    --  those of the groups it's in, from the inside out
    """  #204 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #204 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #204 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #204 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #204 (line in Coconut source)
        if not _coconut_match_check_0:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("hook" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_match_args[0]  #211 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #211 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, PrintTest):  #211 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is PrintTest and _coconut.len(_coconut_match_temp_3) == 4 else _coconut_match_data_fields(_coconut_match_temp_3, PrintTest, 'PrintTest', 4)  #211 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #211 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_5[1]  #211 (line in Coconut source)
                        _coconut_match_set_name_progress = _coconut_match_temp_5[2]  #211 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_5[3]  #211 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_sentinel:  #211 (line in Coconut source)
                            _coconut_match_temp_4 = ()  #211 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_4  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_0 = True  #211 (line in Coconut source)
            if _coconut_match_check_0:  #211 (line in Coconut source)
                hook = _coconut_match_set_name_hook  #211 (line in Coconut source)
                name = _coconut_match_set_name_name  #211 (line in Coconut source)
                start = _coconut_match_set_name_start  #211 (line in Coconut source)
                progress = _coconut_match_set_name_progress  #211 (line in Coconut source)
                end = _coconut_match_set_name_end  #211 (line in Coconut source)
                path = _coconut_match_set_name_path  #211 (line in Coconut source)

                return PrintTest(name, start, progress, lambda result: (bind)(hook([name, *path], result), end))  #212 (line in Coconut source)

        if not _coconut_match_check_0:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("hook" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #213 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PrintHeading):  #213 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PrintHeading and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, PrintHeading, 'PrintHeading', 3)  #213 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_8[0]  #213 (line in Coconut source)
                        _coconut_match_set_name_heading = _coconut_match_temp_8[1]  #213 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_8[2]  #213 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_7 is _coconut_sentinel:  #213 (line in Coconut source)
                            _coconut_match_temp_7 = ()  #213 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_7  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_0 = True  #213 (line in Coconut source)
            if _coconut_match_check_0:  #213 (line in Coconut source)
                hook = _coconut_match_set_name_hook  #213 (line in Coconut source)
                name = _coconut_match_set_name_name  #213 (line in Coconut source)
                heading = _coconut_match_set_name_heading  #213 (line in Coconut source)
                body = _coconut_match_set_name_body  #213 (line in Coconut source)
                path = _coconut_match_set_name_path  #213 (line in Coconut source)

                return PrintHeading(name, heading, applyHook(hook, body, [name, *path]))  #214 (line in Coconut source)

        if not _coconut_match_check_0:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("hook" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_match_args[0]  #215 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #215 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Seq):  #215 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Seq and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, Seq, 'Seq', 2)  #215 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #215 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_11[0]  #215 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_11[1]  #215 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_10 is _coconut_sentinel:  #215 (line in Coconut source)
                            _coconut_match_temp_10 = ()  #215 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_10  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_0 = True  #215 (line in Coconut source)
            if _coconut_match_check_0:  #215 (line in Coconut source)
                hook = _coconut_match_set_name_hook  #215 (line in Coconut source)
                a = _coconut_match_set_name_a  #215 (line in Coconut source)
                b = _coconut_match_set_name_b  #215 (line in Coconut source)
                path = _coconut_match_set_name_path  #215 (line in Coconut source)

                return Seq(applyHook(hook, a, path), applyHook(hook, b, path))  #215 (line in Coconut source)

        if not _coconut_match_check_0:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #216 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Skip):  #216 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Skip and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, Skip, 'Skip', 0)  #216 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #216 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_13 is _coconut_sentinel:  #216 (line in Coconut source)
                            _coconut_match_temp_13 = ()  #216 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_13  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_0 = True  #216 (line in Coconut source)
            if _coconut_match_check_0:  #216 (line in Coconut source)
                path = _coconut_match_set_name_path  #216 (line in Coconut source)

                return Skip()  #216 (line in Coconut source)



        if _coconut_match_check_0 is False:  #204 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyHook:', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)




def _indent(level: int) -> str:  #219 (line in Coconut source)
    return "  " * level  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indent)  #219 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _alignment(options: OptionSet, tree: TestTree) -> int:  #222 (line in Coconut source)
    """How far to the right the results go: the width of the longest name, with its indentation."""  #223 (line in Coconut source)
    return _coconut_tail_call_of(foldTestTree0(lambda level: 0, trivialFold._replace(  #224 (line in Coconut source)
        foldSingle=lambda _options, name, _test: lambda level: len(name) + 2 * level,  #225 (line in Coconut source)
        foldGroup=lambda _options, _name, widths: lambda level: max((width(level + 1) for width in widths), default=0))  #226 (line in Coconut source)
        , options, tree))(0)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alignment)  #222 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _format_description(level: int, text: str) -> str:  #230 (line in Coconut source)
    """Text at a level of indentation, after its first line."""  #231 (line in Coconut source)
    return _coconut_tail_call_of(text.rstrip("\n").replace)("\n", "\n" + _indent(level))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_description)  #230 (line in Coconut source)


def _progress_text(progress: Progress) -> str:  #235 (line in Coconut source)
    text = progress.progressText.splitlines()[0] if progress.progressText.strip() else ""  #236 (line in Coconut source)
    percent = f"{100 * progress.progressPercent:.0f}% "  #237 (line in Coconut source)
    return percent if not text else text if progress.progressPercent == 0 else f"{text}: {percent}"  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_progress_text)  #235 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def buildTestOutput(colors: bool, options: OptionSet, tree: TestTree) -> TestOutput:  #241 (line in Coconut source)
    """
    buildTestOutput :: (?colors :: Bool) => OptionSet -> TestTree -> TestOutput
    """  #244 (line in Coconut source)
    _coconut_where_tricks_0 = lookupOption(AnsiTricks, options).getAnsiTricks  #253 (line in Coconut source)
# (leaving some room for the result)
    _coconut_where_room_0 = _shutil.get_terminal_size().columns - 20 if _coconut_where_tricks_0 else _sys.maxsize  #255 (line in Coconut source)
    _coconut_where_width_0 = min(_alignment(options, tree), _coconut_where_room_0)  #256 (line in Coconut source)


    return _coconut_tail_call_of(foldTestTree0(lambda level: Skip(), trivialFold._replace(  #245 (line in Coconut source)
        foldSingle=lambda _options, name, _test: _coconut_partial(_test_output,  #246 (line in Coconut source)
            colors, _coconut_where_tricks_0, lookupOption(MinDurationToReport, options).minDurationMicros, _coconut_where_width_0, name),  #247 (line in Coconut source)
        foldGroup=lambda _options, name, outputs: lambda level: PrintHeading(  #249 (line in Coconut source)
            name, _write(f"{_indent(level)}{name}\n"), reduce(mappend, [f(level + 1) for f in outputs], Skip()))),  #250 (line in Coconut source)
        options, tree))(0)  #252 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildTestOutput)  #241 (line in Coconut source)


def _test_output(colors: bool, tricks: bool, min_micros: int, width: int, name: str, level: int) -> TestOutput:  #259 (line in Coconut source)
    title = f"{_indent(level)}{name}: ".ljust(width + 2)  #260 (line in Coconut source)
    restart = _clear_line + title if tricks else ""  #261 (line in Coconut source)

    @_coconut_tco  #263 (line in Coconut source)
    def styled(style: ConsoleFormat, text: str) -> IO[Unit]:  #263 (line in Coconut source)
        return _coconut_tail_call_of(withConsoleFormat)(colors, style, _write(text))  #263 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(styled, None, lambda: {"ConsoleFormat": lambda: ConsoleFormat, "str": lambda: str, "IO": lambda: IO, "Unit": lambda: Unit})  #263 (line in Coconut source)


    @_coconut_tco  #265 (line in Coconut source)
    def print_progress(progress: Progress) -> IO[Unit]:  #265 (line in Coconut source)
        if (tricks and progress != emptyProgress):  #267 (line in Coconut source)
            return _coconut_tail_call_of((seqM))((seqM)(_write(restart), styled(infoOkFormat, _progress_text(progress))), _flush)  #266 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #268 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(print_progress, None, lambda: {"Progress": lambda: Progress, "IO": lambda: IO, "Unit": lambda: Unit})  #265 (line in Coconut source)


    @do  #270 (line in Coconut source)
    async def print_result(result: Result) -> IO[Unit]:  #271 (line in Coconut source)
        style, info_style = _styles(result)  #272 (line in Coconut source)
        time = f" ({result.resultTime:.2f}s)" if result.resultTime * 10**6 >= min_micros else ""  #273 (line in Coconut source)
        await _write(restart)  #274 (line in Coconut source)
        await styled(style, result.resultShortDescription + time + "\n")  #275 (line in Coconut source)
        await when(result.resultDescription != "", styled(  #276 (line in Coconut source)
            info_style, f"{_indent(level + 1)}{_format_description(level + 1, result.resultDescription)}\n"))  #277 (line in Coconut source)
        await result.resultDetailsPrinter.printDetails(level, _coconut_partial(withConsoleFormat, colors))  #279 (line in Coconut source)
        return _flush  #280 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(print_result, None, lambda: {"Result": lambda: Result, "IO": lambda: IO, "Unit": lambda: Unit})  #270 (line in Coconut source)


    return PrintTest(name, (seqM)(_write(title), _flush), print_progress, print_result)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_test_output)  #259 (line in Coconut source)


def _styles(result: Result) -> (_coconut.typing.Tuple[ConsoleFormat, ConsoleFormat]):  #285 (line in Coconut source)
    """The formats of a result's short description, and of its description."""  #286 (line in Coconut source)
    _coconut_case_match_to_1 = result.resultOutcome  #287 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #288 (line in Coconut source)
    if TYPE_CHECKING:  #288 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #288 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Success):  #288 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_1, Success, 'Success', 0)  # type: _coconut_matched_fields  #288 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #288 (line in Coconut source)
            _coconut_case_match_check_1 = True  #288 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #288 (line in Coconut source)
        return (okFormat, infoOkFormat)  #288 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #289 (line in Coconut source)
        if TYPE_CHECKING:  #289 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #289 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Failure):  #289 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_1, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #289 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #289 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_temp_16[0]  #289 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, TestDepFailed):  #289 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, TestDepFailed, 'TestDepFailed', 0)  # type: _coconut_matched_fields  #289 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #289 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #289 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #289 (line in Coconut source)
            return (skippedFormat, infoFailFormat)  #289 (line in Coconut source)
    return (failFormat, infoFailFormat)  #290 (line in Coconut source)


# Printing it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_styles)  #285 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def _until_done(status: TVar[T.Any], printProgress: _coconut.typing.Callable[[Progress], IO[T.Any]]) -> IO[Result]:  #296 (line in Coconut source)
    """Waits for a test's result, printing its progress."""  #297 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda old: (bind)(patiently(atomically((bind)(readTVar(status), _coconut_partial(_news, old)))),  #298 (line in Coconut source)
        (_coconut_lambda_partial(either, lambda progress: (fmap)(const(Left(progress)), printProgress(progress)), _coconut_base_compose(Right, (pure, 0, False)))))  #299 (line in Coconut source)
        , emptyProgress)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_done)  #296 (line in Coconut source)


if TYPE_CHECKING:  #303 (line in Coconut source)
    @_coconut_tco  #303 (line in Coconut source)
    def _news(old: Progress, status: Status) -> STM[Either[Progress, Result]]:  #303 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Executing, 'Executing', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Done, 'Done', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        if _coconut.isinstance(status, Executing):  #305 (line in Coconut source)
            progress = _coconut.fields_of(Executing)(status)[0]  #305 (line in Coconut source)
            if progress != old:  #305 (line in Coconut source)
                return pure(Left(progress))  #305 (line in Coconut source)
        if _coconut.isinstance(status, Done):  #306 (line in Coconut source)
            result = _coconut.fields_of(Done)(status)[0]  #306 (line in Coconut source)
            return pure(Right(result))  #306 (line in Coconut source)
        return retry  #307 (line in Coconut source)


else:  #303 (line in Coconut source)
    @_coconut_tco  #303 (line in Coconut source)
    @_coconut_match_params('2 old, status', {"old": 'Progress', "status": 'Status', "return": 'STM[Either[Progress, Result]]'})  #304 (line in Coconut source)
    def _news(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #303 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #303 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #303 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #303 (line in Coconut source)
        if not _coconut_match_check_1:  #305 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("old" not in _coconut_match_kwargs):  #305 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[0]  #305 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #305 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Executing):  #305 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Executing, 'Executing', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #305 (line in Coconut source)
                        _coconut_match_set_name_progress = _coconut_match_temp_20[0]  #305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #305 (line in Coconut source)
                            _coconut_match_check_1 = True  #305 (line in Coconut source)
            if _coconut_match_check_1:  #305 (line in Coconut source)
                old = _coconut_match_set_name_old  #305 (line in Coconut source)
                progress = _coconut_match_set_name_progress  #305 (line in Coconut source)
                if progress != old:  #305 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(Left(progress))  #305 (line in Coconut source)
                else:  #305 (line in Coconut source)
                    _coconut_match_check_1 = False  #305 (line in Coconut source)

        if not _coconut_match_check_1:  #306 (line in Coconut source)
            if _coconut_match_args_len == 2:  #306 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Done):  #306 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Done, 'Done', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_22[0]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_1 = True  #306 (line in Coconut source)
            if _coconut_match_check_1:  #306 (line in Coconut source)
                result = _coconut_match_set_name_result  #306 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Right(result))  #306 (line in Coconut source)

        if not _coconut_match_check_1:  #307 (line in Coconut source)
            if _coconut_match_args_len == 2:  #307 (line in Coconut source)
                if not _coconut_match_kwargs:  #307 (line in Coconut source)
                    _coconut_match_check_1 = True  #307 (line in Coconut source)
            if _coconut_match_check_1:  #307 (line in Coconut source)

                return retry  #307 (line in Coconut source)



        if _coconut_match_check_1 is False:  #303 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _news:', _coconut_match_args, _coconut_match_kwargs)  #303 (line in Coconut source)




if TYPE_CHECKING:  #310 (line in Coconut source)
    _FoldTest = _coconut.TypeAliasType("_FoldTest", '_coconut.typing.Callable[[str, IO[T.Any], IO[Result], _coconut.typing.Callable[[Result], IO[T.Any]]], T.Any]')  # type: _coconut.typing.TypeAlias  #310 (line in Coconut source)
else:  #310 (line in Coconut source)
    _FoldTest = _coconut_type_alias('_FoldTest', '_coconut.typing.Callable[[str, IO[T.Any], IO[Result], _coconut.typing.Callable[[Result], IO[T.Any]]], T.Any]', _coconut.globals())  #310 (line in Coconut source)



@_coconut_tco  #313 (line in Coconut source)
def foldTestOutput(  #313 (line in Coconut source)
    foldTest: _FoldTest,  #314 (line in Coconut source)
    foldHeading: _coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any],  #315 (line in Coconut source)
    empty: T.Any,  #316 (line in Coconut source)
    output: TestOutput,  #317 (line in Coconut source)
    statuses: StatusMap  #318 (line in Coconut source)
    ) -> T.Any:  #319 (line in Coconut source)
    """
    foldTestOutput :: Monoid b => (String -> IO () -> IO Result -> (Result -> IO ()) -> b) -> (String -> IO () -> b -> b) -> TestOutput -> StatusMap -> b
    -- what's to be done for each test and heading, given how to print it and
    --  how to wait for the result; empty is the monoid's mempty
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(_fold_output)(foldTest, foldHeading, empty, iter(statuses.values()), output)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldTestOutput)  #313 (line in Coconut source)


if TYPE_CHECKING:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    def _fold_output(test: _FoldTest, heading: _coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any], empty: T.Any, statuses: T.Iterator[TVar[T.Any]], output: TestOutput,) -> T.Any:  #328 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #328 (line in Coconut source)
            if _coconut.isinstance(output, PrintTest) or _coconut.isinstance(output, PrintHeading) or _coconut.isinstance(output, Skip) or _coconut.isinstance(output, Seq):  #328 (line in Coconut source)
                pass  #328 (line in Coconut source)
            else:  #328 (line in Coconut source)
                _coconut.match_must_be_total(output)  #328 (line in Coconut source)
        if _coconut.isinstance(output, PrintTest):  #336 (line in Coconut source)
            _coconut_case_name_2 = output.name  #336 (line in Coconut source)
            _coconut_case_start_0 = output.printName  #336 (line in Coconut source)
            progress = output.printProgress  #336 (line in Coconut source)
            end = output.printResult  #336 (line in Coconut source)
            return test(_coconut_case_name_2, _coconut_case_start_0, _until_done(next(statuses), progress), end)  #337 (line in Coconut source)
        if _coconut.isinstance(output, PrintHeading):  #338 (line in Coconut source)
            _coconut_case_name_3 = output.name  #338 (line in Coconut source)
            _coconut_case_start_1 = output.printHeading  #338 (line in Coconut source)
            body = output.body  #338 (line in Coconut source)
            return heading(_coconut_case_name_3, _coconut_case_start_1, _fold_output(test, heading, empty, statuses, body))  #339 (line in Coconut source)
        if _coconut.isinstance(output, Skip):  #340 (line in Coconut source)
            return empty  #340 (line in Coconut source)
        if _coconut.isinstance(output, Seq):  #341 (line in Coconut source)
            a = output.first  #341 (line in Coconut source)
            b = output.second  #341 (line in Coconut source)
            first = _fold_output(test, heading, empty, statuses, a)  #342 (line in Coconut source)
            return (mappend)(first, _fold_output(test, heading, empty, statuses, b))  #343 (line in Coconut source)


        raise _coconut.NotImplementedError  #328 (line in Coconut source)
else:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    @_coconut_match_params('5 test, heading, empty, statuses, output', {"test": '_FoldTest', "heading": '_coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any]', "empty": 'T.Any', "statuses": 'T.Iterator[TVar[T.Any]]', "output": 'TestOutput', "return": 'T.Any'})  #329 (line in Coconut source)
    def _fold_output(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #328 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #328 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #328 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #328 (line in Coconut source)
        if not _coconut_match_check_2:  #336 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("test" not in _coconut_match_kwargs) and ("statuses" not in _coconut_match_kwargs):  #336 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_args[0]  #336 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_match_args[3]  #336 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[4]  #336 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, PrintTest):  #336 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is PrintTest and _coconut.len(_coconut_match_temp_23) == 4 else _coconut_match_data_fields(_coconut_match_temp_23, PrintTest, 'PrintTest', 4)  #336 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #336 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[0]  #336 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_24[1]  #336 (line in Coconut source)
                        _coconut_match_set_name_progress = _coconut_match_temp_24[2]  #336 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_24[3]  #336 (line in Coconut source)
                        if not _coconut_match_kwargs:  #336 (line in Coconut source)
                            _coconut_match_check_2 = True  #336 (line in Coconut source)
            if _coconut_match_check_2:  #336 (line in Coconut source)
                test = _coconut_match_set_name_test  #336 (line in Coconut source)
                statuses = _coconut_match_set_name_statuses  #336 (line in Coconut source)
                name = _coconut_match_set_name_name  #336 (line in Coconut source)
                start = _coconut_match_set_name_start  #336 (line in Coconut source)
                progress = _coconut_match_set_name_progress  #336 (line in Coconut source)
                end = _coconut_match_set_name_end  #336 (line in Coconut source)

                return _coconut_tail_call_of(test)(name, start, _until_done(next(statuses), progress), end)  #337 (line in Coconut source)

        if not _coconut_match_check_2:  #338 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("test" not in _coconut_match_kwargs) and ("heading" not in _coconut_match_kwargs) and ("empty" not in _coconut_match_kwargs) and ("statuses" not in _coconut_match_kwargs):  #338 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_args[0]  #338 (line in Coconut source)
                _coconut_match_set_name_heading = _coconut_match_args[1]  #338 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #338 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_match_args[3]  #338 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[4]  #338 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, PrintHeading):  #338 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is PrintHeading and _coconut.len(_coconut_match_temp_25) == 3 else _coconut_match_data_fields(_coconut_match_temp_25, PrintHeading, 'PrintHeading', 3)  #338 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #338 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_26[0]  #338 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_26[1]  #338 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_26[2]  #338 (line in Coconut source)
                        if not _coconut_match_kwargs:  #338 (line in Coconut source)
                            _coconut_match_check_2 = True  #338 (line in Coconut source)
            if _coconut_match_check_2:  #338 (line in Coconut source)
                test = _coconut_match_set_name_test  #338 (line in Coconut source)
                heading = _coconut_match_set_name_heading  #338 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #338 (line in Coconut source)
                statuses = _coconut_match_set_name_statuses  #338 (line in Coconut source)
                name = _coconut_match_set_name_name  #338 (line in Coconut source)
                start = _coconut_match_set_name_start  #338 (line in Coconut source)
                body = _coconut_match_set_name_body  #338 (line in Coconut source)

                return _coconut_tail_call_of(heading)(name, start, _fold_output(test, heading, empty, statuses, body))  #339 (line in Coconut source)

        if not _coconut_match_check_2:  #340 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("empty" not in _coconut_match_kwargs):  #340 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #340 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[4]  #340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Skip):  #340 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Skip and _coconut.len(_coconut_match_temp_27) == 0 else _coconut_match_data_fields(_coconut_match_temp_27, Skip, 'Skip', 0)  #340 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_2 = True  #340 (line in Coconut source)
            if _coconut_match_check_2:  #340 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #340 (line in Coconut source)

                return empty  #340 (line in Coconut source)

        if not _coconut_match_check_2:  #341 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("test" not in _coconut_match_kwargs) and ("heading" not in _coconut_match_kwargs) and ("empty" not in _coconut_match_kwargs) and ("statuses" not in _coconut_match_kwargs):  #341 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_args[0]  #341 (line in Coconut source)
                _coconut_match_set_name_heading = _coconut_match_args[1]  #341 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #341 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_match_args[3]  #341 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[4]  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Seq):  #341 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Seq and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, Seq, 'Seq', 2)  #341 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #341 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_30[0]  #341 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_30[1]  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_2 = True  #341 (line in Coconut source)
            if _coconut_match_check_2:  #341 (line in Coconut source)
                test = _coconut_match_set_name_test  #341 (line in Coconut source)
                heading = _coconut_match_set_name_heading  #341 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #341 (line in Coconut source)
                statuses = _coconut_match_set_name_statuses  #341 (line in Coconut source)
                a = _coconut_match_set_name_a  #341 (line in Coconut source)
                b = _coconut_match_set_name_b  #341 (line in Coconut source)

                first = _fold_output(test, heading, empty, statuses, a)  #342 (line in Coconut source)
                return _coconut_tail_call_of((mappend))(first, _fold_output(test, heading, empty, statuses, b))  #343 (line in Coconut source)



        if _coconut_match_check_2 is False:  #328 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fold_output:', _coconut_match_args, _coconut_match_kwargs)  #328 (line in Coconut source)




class _Printing(_coconut.typing.NamedTuple("_Printing", [("run", 'IO[T.Any]'), ("hasTests", 'bool')])):  #346 (line in Coconut source)
    """How to print part of a tree, and whether there are any tests in it."""  #347 (line in Coconut source)

    __slots__ = ()  #346 (line in Coconut source)
    _coconut_is_data = True  #346 (line in Coconut source)
    __match_args__ = ('run', 'hasTests')  #346 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #346 (line in Coconut source)
    def __eq__(self, other):  #346 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #346 (line in Coconut source)
    def __hash__(self):  #346 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #346 (line in Coconut source)
    if not TYPE_CHECKING:  #346 (line in Coconut source)
        run: IO[T.Any]  #346 (line in Coconut source)
        hasTests: bool  #346 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #346 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #346 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #346 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #346 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #346 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run, hasTests,) = _coconut.data_field_getters(2)  #346 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #346 (line in Coconut source)
    def __new__(cls, run: IO[T.Any], hasTests: bool=True):  #346 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (run, hasTests))  #346 (line in Coconut source)
    if not TYPE_CHECKING:  #346 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #346 (line in Coconut source)
        _field_defaults = {"hasTests": __new__.__defaults__[0]}  #346 (line in Coconut source)

    def __mappend__(self, other: _Printing) -> _Printing:  #349 (line in Coconut source)
        return _Printing((seqM)(self.run, other.run), self.hasTests or other.hasTests)  #350 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run', 'hasTests'))  #350 (line in Coconut source)

def _console_output(output: TestOutput, statuses: StatusMap) -> IO[T.Any]:  #353 (line in Coconut source)
    _coconut_where_nothing_printed_0 = _Printing(IO.__pure__(()), False)  #359 (line in Coconut source)


    return foldTestOutput(  #354 (line in Coconut source)
        lambda _, start, result, end: _Printing((bind)((seqM)(start, result), end)),  #355 (line in Coconut source)
        lambda _, heading, body: _Printing((seqM)(heading, body.run), True) if body.hasTests else  #356 (line in Coconut source)
        _coconut_where_nothing_printed_0, _coconut_where_nothing_printed_0, output, statuses  #357 (line in Coconut source)
        ).run  #358 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_console_output)  #353 (line in Coconut source)


class _Hiding(_coconut.typing.NamedTuple("_Hiding", [("run", 'IO[bool]')])):  #362 (line in Coconut source)
    """Prints part of a tree without its successes, saying whether there were any failures."""  #363 (line in Coconut source)

    __slots__ = ()  #362 (line in Coconut source)
    _coconut_is_data = True  #362 (line in Coconut source)
    __match_args__ = ('run',)  #362 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #362 (line in Coconut source)
    def __eq__(self, other):  #362 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #362 (line in Coconut source)
    def __hash__(self):  #362 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #362 (line in Coconut source)
    if not TYPE_CHECKING:  #362 (line in Coconut source)
        run: IO[bool]  #362 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #362 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #362 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #362 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #362 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #362 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #362 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #362 (line in Coconut source)

    def __mappend__(self, other: _Hiding) -> _Hiding:  #365 (line in Coconut source)
        return _Hiding((bind)(self.run, (lambda a: (fmap)(lambda b: a or b, other.run))))  #366 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #366 (line in Coconut source)

def _output_hiding_successes(output: TestOutput, statuses: StatusMap) -> IO[T.Any]:  #369 (line in Coconut source)
    """Prints everything, and then clears the successes."""  #370 (line in Coconut source)
    return foldTestOutput(  #371 (line in Coconut source)
        lambda _, start, result, end: _Hiding((bind)((seqM)(start, result), (lambda r:  #372 (line in Coconut source)
        (fmap)(const(not resultSuccessful(r)), (  #374 (line in Coconut source)
            _write(_clear_line) if resultSuccessful(r) else end(r)))))),  #373 (line in Coconut source)
        lambda _, heading, body: _Hiding((bind)((seqM)(heading, body.run), (lambda failed:  #375 (line in Coconut source)
        (fmap)(const(failed), (  #377 (line in Coconut source)
            pure(()) if failed else _write("\x1b[1F" + _clear_line)))))),  #376 (line in Coconut source)
        _Hiding(IO.__pure__(False)), output, statuses  #378 (line in Coconut source)
        ).run  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_output_hiding_successes)  #369 (line in Coconut source)


class _Streaming(_coconut.typing.NamedTuple("_Streaming", [("run", '_coconut.typing.Callable[[_coconut.typing.Sequence[IO[T.Any]]], IO[_coconut.typing.Sequence[IO[T.Any]]]]')])):  #382 (line in Coconut source)
    """Prints part of a tree, given the headings that haven't been printed yet, for those that still haven't been."""  #383 (line in Coconut source)

    __slots__ = ()  #382 (line in Coconut source)
    _coconut_is_data = True  #382 (line in Coconut source)
    __match_args__ = ('run',)  #382 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #382 (line in Coconut source)
    def __eq__(self, other):  #382 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #382 (line in Coconut source)
    def __hash__(self):  #382 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #382 (line in Coconut source)
    if not TYPE_CHECKING:  #382 (line in Coconut source)
        run: _coconut.typing.Callable[[_coconut.typing.Sequence[IO[T.Any]]], IO[_coconut.typing.Sequence[IO[T.Any]]]]  #382 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #382 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #382 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #382 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #382 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #382 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #382 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #382 (line in Coconut source)

    def __mappend__(self, other: _Streaming) -> _Streaming:  #385 (line in Coconut source)
        return _Streaming(lambda headings: (bind)(self.run(headings), other.run))  #386 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #386 (line in Coconut source)

@_coconut_tco  #389 (line in Coconut source)
def _stream_hiding_successes(output: TestOutput, statuses: StatusMap) -> IO[T.Any]:  #389 (line in Coconut source)
    """Prints each failure, after the headings above it that haven't been printed."""  #390 (line in Coconut source)
    return _coconut_tail_call_of(foldTestOutput(  #391 (line in Coconut source)
        lambda _, start, result, end: _Streaming(lambda headings: (bind)(result, (lambda r: (  #392 (line in Coconut source)
            IO.__pure__(headings) if resultSuccessful(r) else (  #393 (line in Coconut source)
                (fmap)(const(()), reduce(seqM, [*headings, start, end(r)]))))))),  #394 (line in Coconut source)
        lambda _, heading, body: _Streaming(lambda headings:  #397 (line in Coconut source)
            ((fmap)(lambda left: left[:len(headings)], body.run([*headings, heading])))),  #399 (line in Coconut source)
        _Streaming(IO.__pure__), output, statuses  #401 (line in Coconut source)
        ).run)(())  #402 (line in Coconut source)


# Statistics:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_hiding_successes)  #389 (line in Coconut source)


class Statistics(_coconut.typing.NamedTuple("Statistics", [("statTotal", 'int'), ("statFailures", 'int')])):  #408 (line in Coconut source)
    """
    data Statistics = Statistics {statTotal :: Int, statFailures :: Int}
    -- a Monoid
    """  #412 (line in Coconut source)

    __slots__ = ()  #408 (line in Coconut source)
    _coconut_is_data = True  #408 (line in Coconut source)
    __match_args__ = ('statTotal', 'statFailures')  #408 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #408 (line in Coconut source)
    def __eq__(self, other):  #408 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #408 (line in Coconut source)
    def __hash__(self):  #408 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #408 (line in Coconut source)
    if not TYPE_CHECKING:  #408 (line in Coconut source)
        statTotal: int  #408 (line in Coconut source)
        statFailures: int  #408 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #408 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #408 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #408 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #408 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #408 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (statTotal, statFailures,) = _coconut.data_field_getters(2)  #408 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #408 (line in Coconut source)

    def __mappend__(self, other: Statistics) -> Statistics:  #414 (line in Coconut source)
        return Statistics(self.statTotal + other.statTotal, self.statFailures + other.statFailures)  #415 (line in Coconut source)


    @staticmethod  #417 (line in Coconut source)
    def __mempty__() -> Statistics:  #418 (line in Coconut source)
        return Statistics(0, 0)  #418 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('statTotal', 'statFailures'))  #418 (line in Coconut source)

@_coconut_tco  #421 (line in Coconut source)
def computeStatistics(statuses: StatusMap) -> IO[Statistics]:  #421 (line in Coconut source)
    """
    computeStatistics :: StatusMap -> IO Statistics
    -- waits for all of the tests
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(foldM)(  #426 (line in Coconut source)
        lambda total, status: (fmap)(  #427 (line in Coconut source)
            lambda result: (mappend)(total, Statistics(1, int(not resultSuccessful(result)))),  #428 (line in Coconut source)
        _until_done(status, const(IO.__pure__(())))),  #427 (line in Coconut source)
        Statistics(0, 0),  #430 (line in Coconut source)
        statuses.values())  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeStatistics)  #421 (line in Coconut source)


@_coconut_tco  #435 (line in Coconut source)
def _statistics(colors: bool, stats: Statistics, ending: str) -> IO[Unit]:  #435 (line in Coconut source)
    if stats.statFailures:  #438 (line in Coconut source)
        return _coconut_tail_call_of(withConsoleFormat)(colors, failFormat, _write(  #436 (line in Coconut source)
            f"{stats.statFailures} out of {stats.statTotal} tests failed{ending}\n"))  #437 (line in Coconut source)
    return _coconut_tail_call_of(withConsoleFormat)(colors, okFormat, _write(f"All {stats.statTotal} tests passed{ending}\n"))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statistics)  #435 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def printStatistics(colors: bool, stats: Statistics, time: Time) -> IO[Unit]:  #443 (line in Coconut source)
    """
    printStatistics :: (?colors :: Bool) => Statistics -> Time -> IO ()
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_write("\n"), _statistics(colors, stats, f" ({time:.2f}s)"))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printStatistics)  #443 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def printStatisticsNoTime(colors: bool, stats: Statistics) -> IO[Unit]:  #450 (line in Coconut source)
    """
    printStatisticsNoTime :: (?colors :: Bool) => Statistics -> IO ()
    """  #453 (line in Coconut source)
    return _coconut_tail_call_of(_statistics)(colors, stats, "")  #454 (line in Coconut source)


# The reporter:


#: consoleTestReporterOptions :: [OptionDescription]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(printStatisticsNoTime)  #450 (line in Coconut source)


consoleTestReporterOptions = [  #461 (line in Coconut source)
    Option(Quiet), Option(HideSuccesses), Option(MinDurationToReport), Option(UseColor), Option(AnsiTricks)]  #462 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def consoleTestReporterWithHook(hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]]) -> Ingredient:  #466 (line in Coconut source)
    """
    consoleTestReporterWithHook :: ([TestName] -> Result -> IO Result) -> Ingredient
    -- consoleTestReporter, with something that can change the results before
    --  they're printed, given the test's name and those of its groups, from
    --  the inside out
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(TestReporter)(consoleTestReporterOptions, lambda options, tree: Just(_coconut_partial(_report, hook, options, tree)))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consoleTestReporterWithHook)  #466 (line in Coconut source)


@do  #476 (line in Coconut source)
async def _report(  #477 (line in Coconut source)
    hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]], options: OptionSet, tree: TestTree, statuses: StatusMap  #478 (line in Coconut source)
    ) -> IO[_coconut.typing.Callable[[Time], IO[bool]]]:  #479 (line in Coconut source)
    is_terminal = await IO(lambda: _sys.stdout.isatty() and _os.environ.get("TERM") != "dumb")  #480 (line in Coconut source)
    colors = useColor(lookupOption(UseColor, options), is_terminal and "NO_COLOR" not in _os.environ)  #481 (line in Coconut source)
    used = changeOption(AnsiTricks, lambda old: AnsiTricks(old.getAnsiTricks and is_terminal), options)  #482 (line in Coconut source)
    tricks = lookupOption(AnsiTricks, used).getAnsiTricks  #483 (line in Coconut source)

    @do  #485 (line in Coconut source)
    async def finish(time: Time) -> IO[bool]:  #486 (line in Coconut source)
        stats = await computeStatistics(statuses)  #487 (line in Coconut source)
        await when(not quiet, printStatistics(colors, stats, time))  #488 (line in Coconut source)
        return pure(stats.statFailures == 0)  #489 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(finish, None, lambda: {"Time": lambda: Time, "IO": lambda: IO, "bool": lambda: bool})  #485 (line in Coconut source)


    quiet = lookupOption(Quiet, options).isQuiet  #491 (line in Coconut source)
    if quiet:  #492 (line in Coconut source)
# (finish waits for the tests, but they'd be stopped before then)
        await computeStatistics(statuses)  #494 (line in Coconut source)
    else:  #495 (line in Coconut source)
        show_all = _printer(lookupOption(HideSuccesses, options).isHiding, tricks)  #496 (line in Coconut source)
        printing = show_all(applyHook(hook, buildTestOutput(colors, used, tree)), statuses)  #497 (line in Coconut source)
        await (  #498 (line in Coconut source)
            (finally_)((seqM)(_write("\x1b[?25l"), printing), ((seqM)(_write("\x1b[?25h"), _flush))) if tricks else printing)  #499 (line in Coconut source)
    return pure(finish)  #501 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #476 (line in Coconut source)


def _printer(hiding: bool, tricks: bool) -> _coconut.typing.Callable[[TestOutput, StatusMap], IO[T.Any]]:  #504 (line in Coconut source)
    return _console_output if not hiding else _output_hiding_successes if tricks else _stream_hiding_successes  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_printer)  #504 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def _with_pattern(tests: _coconut.typing.Sequence[TestName], pattern: Maybe[Expr], names: _coconut.typing.Sequence[TestName], result: Result) -> Result:  #508 (line in Coconut source)
    """A failure, with a pattern that selects only that test (if there are others)."""  #509 (line in Coconut source)
    _coconut_where_only_0 = _narrowed([test for test in tests if names[0] in test], names[0], names[1:])  #513 (line in Coconut source)
    _coconut_where_quoted_0 = printAwkExpr(reduce(And, [*pattern, _coconut_where_only_0])).replace("'", "'\\''")  #514 (line in Coconut source)


    if resultSuccessful(result) or len(tests) == 1:  #510 (line in Coconut source)
        return result  #510 (line in Coconut source)
    return _coconut_tail_call_of(result._replace)(  #510 (line in Coconut source)
        resultDescription=f"{result.resultDescription}\nUse -p '{_coconut_where_quoted_0}' to rerun this test only.".lstrip("\n"))  #511 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_pattern)  #508 (line in Coconut source)


if TYPE_CHECKING:  #517 (line in Coconut source)
    @_coconut_tco  #517 (line in Coconut source)
    def _narrowed(tests: _coconut.typing.Sequence[TestName], name: str, groups: _coconut.typing.Sequence[TestName]) -> Expr:  #517 (line in Coconut source)
        """What selects a test, adding the groups that it's in to its name for as long as there are others."""  #517 (line in Coconut source)

        if _coconut.isinstance(tests, _coconut.abc.Sequence) and not _coconut.isinstance(tests, (_coconut.str, _coconut.bytes)) and _coconut.len(tests) == 1:  #520 (line in Coconut source)
            return ERE(name)  #520 (line in Coconut source)
        if _coconut.isinstance(groups, _coconut.abc.Sequence) and not _coconut.isinstance(groups, (_coconut.str, _coconut.bytes)) and _coconut.len(groups) == 0:  #521 (line in Coconut source)
            return EQ(Field(IntLit(0)), StringLit(name))  #521 (line in Coconut source)
        _coconut_case_item_0 = groups  #522 (line in Coconut source)
        if _coconut.bool():  #522 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #522 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #522 (line in Coconut source)
            group = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #522 (line in Coconut source)
            _coconut_case_groups_0 = _coconut.list(_coconut_case_item_0)[1:]  #522 (line in Coconut source)
            longer = f"{group}.{name}"  #523 (line in Coconut source)
            return _narrowed([test for test in tests if longer in test], longer, _coconut_case_groups_0)  #524 (line in Coconut source)


#: consoleTestReporter :: Ingredient
#: -- prints the results in the terminal
        raise _coconut.NotImplementedError  #517 (line in Coconut source)
else:  #517 (line in Coconut source)
    @_coconut_tco  #517 (line in Coconut source)
    @_coconut_match_params('3 tests, name, groups', {"tests": '_coconut.typing.Sequence[TestName]', "name": 'str', "groups": '_coconut.typing.Sequence[TestName]', "return": 'Expr'})  #518 (line in Coconut source)
    def _narrowed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #517 (line in Coconut source)
        """What selects a test, adding the groups that it's in to its name for as long as there are others."""  #517 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #517 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #517 (line in Coconut source)
        while True:  #517 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #517 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #517 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #517 (line in Coconut source)
            if not _coconut_match_check_3:  #520 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs):  #520 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #520 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[1]  #520 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 1):  #520 (line in Coconut source)
                        if not _coconut_match_kwargs:  #520 (line in Coconut source)
                            _coconut_match_check_3 = True  #520 (line in Coconut source)
                if _coconut_match_check_3:  #520 (line in Coconut source)
                    name = _coconut_match_set_name_name  #520 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #520 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _narrowed:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #520 (line in Coconut source)

                    return _coconut_tail_call_of(ERE)(name)  #520 (line in Coconut source)

            if not _coconut_match_check_3:  #521 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs):  #521 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[1]  #521 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2]  #521 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 0):  #521 (line in Coconut source)
                        if not _coconut_match_kwargs:  #521 (line in Coconut source)
                            _coconut_match_check_3 = True  #521 (line in Coconut source)
                if _coconut_match_check_3:  #521 (line in Coconut source)
                    name = _coconut_match_set_name_name  #521 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #521 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _narrowed:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #521 (line in Coconut source)

                    return _coconut_tail_call_of(EQ)(Field(IntLit(0)), StringLit(name))  #521 (line in Coconut source)

            if not _coconut_match_check_3:  #522 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tests" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #522 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable)):  #522 (line in Coconut source)
                        _coconut_match_set_name_tests = _coconut_match_args[0]  #522 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_args[1]  #522 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut.list(_coconut_match_args[2])  #522 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_33) >= 1:  #522 (line in Coconut source)
                            _coconut_match_set_name_group = _coconut_match_temp_33[0]  #522 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_33[1:]  #522 (line in Coconut source)
                            _coconut_match_set_name_groups = _coconut_match_temp_34  #522 (line in Coconut source)
                            if not _coconut_match_kwargs:  #522 (line in Coconut source)
                                _coconut_match_check_3 = True  #522 (line in Coconut source)
                if _coconut_match_check_3:  #522 (line in Coconut source)
                    tests = _coconut_match_set_name_tests  #522 (line in Coconut source)
                    name = _coconut_match_set_name_name  #522 (line in Coconut source)
                    group = _coconut_match_set_name_group  #522 (line in Coconut source)
                    groups = _coconut_match_set_name_groups  #522 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types))):  #522 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _narrowed:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #522 (line in Coconut source)

                    longer = f"{group}.{name}"  #523 (line in Coconut source)
                    try:  #524 (line in Coconut source)
                        _coconut_tre_check_0 = _narrowed is _coconut_recursive_func_0  #524 (line in Coconut source)
                    except _coconut.NameError:  #524 (line in Coconut source)
                        _coconut_tre_check_0 = False  #524 (line in Coconut source)
                    if _coconut_tre_check_0:  #524 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0([test for test in tests if longer in test], longer, groups)  #524 (line in Coconut source)
                        continue  #524 (line in Coconut source)
                    else:  #524 (line in Coconut source)
                        return _coconut_tail_call_of(_narrowed)([test for test in tests if longer in test], longer, groups)  #524 (line in Coconut source)






            if _coconut_match_check_3 is False:  #517 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _narrowed:', _coconut_match_args, _coconut_match_kwargs)  #517 (line in Coconut source)
            return None  #517 (line in Coconut source)

    _coconut_recursive_func_0 = _narrowed  #517 (line in Coconut source)



consoleTestReporter = TestReporter(consoleTestReporterOptions, lambda options, tree: Just(_coconut_lambda_partial(_report,  #529 (line in Coconut source)
    lambda names, result: IO.__pure__(_with_pattern(  #530 (line in Coconut source)
        testsNames(options, tree), lookupOption(TestPattern, options).expr, names, result))  #531 (line in Coconut source)
    , options, tree)))  #532 (line in Coconut source)


__all__ = [  #536 (line in Coconut source)
    "Quiet",  #537 (line in Coconut source)
    "HideSuccesses",  #538 (line in Coconut source)
    "MinDurationToReport",  #539 (line in Coconut source)
    "UseColor",  #540 (line in Coconut source)
    "useColor",  #541 (line in Coconut source)
    "AnsiTricks",  #542 (line in Coconut source)
    "withConsoleFormat",  #543 (line in Coconut source)
    "TestOutput",  #544 (line in Coconut source)
    "applyHook",  #545 (line in Coconut source)
    "buildTestOutput",  #546 (line in Coconut source)
    "foldTestOutput",  #547 (line in Coconut source)
    "Statistics",  #548 (line in Coconut source)
    "computeStatistics",  #549 (line in Coconut source)
    "printStatistics",  #550 (line in Coconut source)
    "printStatisticsNoTime",  #551 (line in Coconut source)
    "consoleTestReporterOptions",  #552 (line in Coconut source)
    "consoleTestReporterWithHook",  #553 (line in Coconut source)
    "consoleTestReporter"]  #554 (line in Coconut source)
