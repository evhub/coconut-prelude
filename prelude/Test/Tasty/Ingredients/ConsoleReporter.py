#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc5e01706

# Compiled with Coconut version 3.4.0-post_dev20
# This file was compiled from ../../../../prelude-source/Test/Tasty/Ingredients/ConsoleReporter.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Ingredients.ConsoleReporter: showing the results of tests in the
terminal, as they come in.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev20', '39', True)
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
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Control.Exception import finally_  #15 (line in Coconut source)
from prelude.Control.Monad import foldM  #16 (line in Coconut source)
from prelude.Control.Monad import when  #16 (line in Coconut source)
from prelude.Control.Monad.Extra import loopM  #17 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #18 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #18 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #18 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #18 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #18 (line in Coconut source)
from prelude.Options.Applicative import Parser  #19 (line in Coconut source)
from prelude.Options.Applicative import metavar  #19 (line in Coconut source)
from prelude.Options.Applicative import short  #19 (line in Coconut source)
from prelude.Test.Tasty.Core import Failure  #20 (line in Coconut source)
from prelude.Test.Tasty.Core import Progress  #20 (line in Coconut source)
from prelude.Test.Tasty.Core import Result  #20 (line in Coconut source)
from prelude.Test.Tasty.Core import Success  #20 (line in Coconut source)
from prelude.Test.Tasty.Core import TestDepFailed  #20 (line in Coconut source)
from prelude.Test.Tasty.Core import TestName  #20 (line in Coconut source)
from prelude.Test.Tasty.Core import TestTree  #20 (line in Coconut source)
from prelude.Test.Tasty.Core import Time  #20 (line in Coconut source)
from prelude.Test.Tasty.Core import emptyProgress  #20 (line in Coconut source)
from prelude.Test.Tasty.Core import foldTestTree0  #20 (line in Coconut source)
from prelude.Test.Tasty.Core import resultSuccessful  #20 (line in Coconut source)
from prelude.Test.Tasty.Core import trivialFold  #20 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import Ingredient  #24 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import TestReporter  #24 (line in Coconut source)
from prelude.Test.Tasty.Ingredients.ListTests import testsNames  #25 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #26 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #26 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #26 (line in Coconut source)
from prelude.Test.Tasty.Options import changeOption  #26 (line in Coconut source)
from prelude.Test.Tasty.Options import idm  #26 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #26 (line in Coconut source)
from prelude.Test.Tasty.Options import mkFlagCLParser  #26 (line in Coconut source)
from prelude.Test.Tasty.Options import mkOptionCLParser  #26 (line in Coconut source)
from prelude.Test.Tasty.Options import safeReadBool  #26 (line in Coconut source)
from prelude.Test.Tasty.Options.Core import parseDuration  #29 (line in Coconut source)
from prelude.Test.Tasty.Patterns import TestPattern  #30 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Printer import printAwkExpr  #31 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import And  #32 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import EQ  #32 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import ERE  #32 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Expr  #32 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Field  #32 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import IntLit  #32 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import StringLit  #32 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import ConsoleFormat  #33 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import failFormat  #33 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import infoFailFormat  #33 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import infoOkFormat  #33 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import okFormat  #33 (line in Coconut source)
from prelude.Test.Tasty.Providers.ConsoleFormat import skippedFormat  #33 (line in Coconut source)
from prelude.Test.Tasty.Run import Done  #36 (line in Coconut source)
from prelude.Test.Tasty.Run import Executing  #36 (line in Coconut source)
from prelude.Test.Tasty.Run import Status  #36 (line in Coconut source)
from prelude.Test.Tasty.Run import StatusMap  #36 (line in Coconut source)
from prelude.Test.Tasty.Run import patiently  #36 (line in Coconut source)
from prelude.util import deriving  #37 (line in Coconut source)


# Options:


class Quiet(_coconut.typing.NamedTuple("Quiet", [("isQuiet", 'bool')]), IsOption):  #43 (line in Coconut source)
    """
    newtype Quiet = Quiet Bool
    """  #46 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('isQuiet',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        isQuiet: bool  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isQuiet,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    __optionName__ = "quiet"  #47 (line in Coconut source)
    __optionHelp__ = "Do not produce any output; indicate success only by the exit code"  #48 (line in Coconut source)

    @staticmethod  #50 (line in Coconut source)
    def __defaultValue__() -> Quiet:  #51 (line in Coconut source)
        return Quiet(False)  #51 (line in Coconut source)


    @staticmethod  #53 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[Quiet]:  #54 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Quiet, safeReadBool(text))  #54 (line in Coconut source)


    @classmethod  #56 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #57 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(short("q"), Quiet(True))  #57 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isQuiet',))  #57 (line in Coconut source)

class HideSuccesses(_coconut.typing.NamedTuple("HideSuccesses", [("isHiding", 'bool')]), IsOption):  #60 (line in Coconut source)
    """
    newtype HideSuccesses = HideSuccesses Bool
    """  #63 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('isHiding',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        isHiding: bool  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isHiding,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    __optionName__ = "hide-successes"  #64 (line in Coconut source)
    __optionHelp__ = "Do not print tests that passed successfully"  #65 (line in Coconut source)

    @staticmethod  #67 (line in Coconut source)
    def __defaultValue__() -> HideSuccesses:  #68 (line in Coconut source)
        return HideSuccesses(False)  #68 (line in Coconut source)


    @staticmethod  #70 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[HideSuccesses]:  #71 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(HideSuccesses, safeReadBool(text))  #71 (line in Coconut source)


    @classmethod  #73 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #74 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(idm, HideSuccesses(True))  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isHiding',))  #74 (line in Coconut source)

class MinDurationToReport(_coconut.typing.NamedTuple("MinDurationToReport", [("minDurationMicros", 'int')]), IsOption):  #77 (line in Coconut source)
    """
    newtype MinDurationToReport = MinDurationToReport {minDurationMicros :: Integer}
    """  #80 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('minDurationMicros',)  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        minDurationMicros: int  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (minDurationMicros,) = _coconut.data_field_getters(1)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    __optionName__ = "min-duration-to-report"  #81 (line in Coconut source)
    __optionHelp__ = (  #82 (line in Coconut source)
        "The minimum amount of time a test can take before tasty prints timing information"  #83 (line in Coconut source)
        + " (suffixes: ms,s,m,h; default: s)")  #84 (line in Coconut source)

    @staticmethod  #87 (line in Coconut source)
    def __defaultValue__() -> MinDurationToReport:  #88 (line in Coconut source)
        return MinDurationToReport(10000)  #88 (line in Coconut source)


    @staticmethod  #90 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[MinDurationToReport]:  #91 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(MinDurationToReport, parseDuration(text))  #91 (line in Coconut source)


    @classmethod  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #94 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("DURATION"))  #94 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('minDurationMicros',))  #94 (line in Coconut source)

class _coconut_union_UseColor(_coconut.union_base, IsOption):  #97 (line in Coconut source)
    """
    data UseColor = Never | Always | Auto
    -- Auto is for only in a terminal
    """  #101 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Never], _coconut.typing.Type[Always], _coconut.typing.Type[Auto]], ...]]'  #97 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UseColor]]'  #97 (line in Coconut source)
    else:  #97 (line in Coconut source)
        _coconut_union_variants = ('Never', 'Always', 'Auto')  #97 (line in Coconut source)
    __optionName__ = "color"  #106 (line in Coconut source)
    __optionHelp__ = "When to use colored output"  #107 (line in Coconut source)

    @staticmethod  #109 (line in Coconut source)
    def __defaultValue__() -> UseColor:  #110 (line in Coconut source)
        return Auto()  #110 (line in Coconut source)


    @staticmethod  #112 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[UseColor]:  #113 (line in Coconut source)
        return next((Just(x) for x in (Never(), Always(), Auto()) if _shown(x) == text.lower()), nothing)  #114 (line in Coconut source)


    @staticmethod  #116 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def __showDefaultValue__(x: UseColor) -> Maybe[str]:  #117 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_shown(x))  #117 (line in Coconut source)


    @classmethod  #119 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #120 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("never|always|auto"))  #120 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #97 (line in Coconut source)
_coconut.class_named(_coconut_py_str('UseColor'))(_coconut_union_UseColor)  #97 (line in Coconut source)
class Never(_coconut_union_UseColor, _coconut.collections.namedtuple("Never", ()), _coconut.union_variant, IsOption):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ()  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)

class Always(_coconut_union_UseColor, _coconut.collections.namedtuple("Always", ()), _coconut.union_variant, IsOption):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ()  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)

class Auto(_coconut_union_UseColor, _coconut.collections.namedtuple("Auto", ()), _coconut.union_variant, IsOption):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ()  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)

if TYPE_CHECKING:  #97 (line in Coconut source)
    UseColor = Never | Always | Auto  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    _coconut_union_UseColor.__union_variants__ = (Never, Always, Auto)  #97 (line in Coconut source)
    _coconut_union_UseColor.__union__ = _coconut_union_UseColor  #97 (line in Coconut source)
    UseColor = _coconut_union_UseColor  #97 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def _shown(x: UseColor) -> str:  #123 (line in Coconut source)
    return _coconut_tail_call_of(type(x).__name__.lower)()  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #123 (line in Coconut source)


def useColor(when_: UseColor, isTerm: bool) -> bool:  #126 (line in Coconut source)
    """
    useColor :: UseColor -> Bool -> Bool
    """  #129 (line in Coconut source)
    _coconut_case_match_to_0 = when_  #130 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #131 (line in Coconut source)
    if TYPE_CHECKING:  #131 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #131 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Never):  #131 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, Never, 'Never', 0)  #131 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #131 (line in Coconut source)
            _coconut_case_match_check_0 = True  #131 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
        return False  #131 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
        if TYPE_CHECKING:  #132 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #132 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Always):  #132 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, Always, 'Always', 0)  #132 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #132 (line in Coconut source)
                _coconut_case_match_check_0 = True  #132 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
            return True  #132 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #133 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Auto):  #133 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, Auto, 'Auto', 0)  #133 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #133 (line in Coconut source)
                _coconut_case_match_check_0 = True  #133 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #133 (line in Coconut source)
            return isTerm  #133 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #130 (line in Coconut source)
        if TYPE_CHECKING:  #130 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #130 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Never) or _coconut.isinstance(_coconut_case_match_to_0, Always) or _coconut.isinstance(_coconut_case_match_to_0, Auto):  #130 (line in Coconut source)
                _coconut.match_already_handled()  #130 (line in Coconut source)
            else:  #130 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #130 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #130 (line in Coconut source)

    raise _coconut_MatchError('match when_:', _coconut_case_match_to_0)  #130 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(useColor)  #126 (line in Coconut source)


class AnsiTricks(_coconut.typing.NamedTuple("AnsiTricks", [("getAnsiTricks", 'bool')]), IsOption):  #136 (line in Coconut source)
    """
    newtype AnsiTricks = AnsiTricks {getAnsiTricks :: Bool}
    """  #139 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ('getAnsiTricks',)  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        getAnsiTricks: bool  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAnsiTricks,) = _coconut.data_field_getters(1)  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)
    __optionName__ = "ansi-tricks"  #140 (line in Coconut source)
    __optionHelp__ = "Enable various ANSI terminal tricks. Can be set to 'true' or 'false'."  #141 (line in Coconut source)

    @staticmethod  #143 (line in Coconut source)
    def __defaultValue__() -> AnsiTricks:  #144 (line in Coconut source)
        return AnsiTricks(True)  #144 (line in Coconut source)


    @staticmethod  #146 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[AnsiTricks]:  #147 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(AnsiTricks, safeReadBool(text))  #147 (line in Coconut source)


    @staticmethod  #149 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    def __showDefaultValue__(x: AnsiTricks) -> Maybe[str]:  #150 (line in Coconut source)
        return _coconut_tail_call_of(Just)(str(x.getAnsiTricks).lower())  #150 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAnsiTricks',))  #150 (line in Coconut source)

deriving("Ord")(Quiet)  #153 (line in Coconut source)
deriving("Ord")(HideSuccesses)  #154 (line in Coconut source)
deriving("Ord")(MinDurationToReport)  #155 (line in Coconut source)
deriving("Ord")(UseColor)  #156 (line in Coconut source)


# Writing:


@_coconut_tco  #162 (line in Coconut source)
def _write(text: str) -> IO[Unit]:  #162 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: _sys.stdout.write(text)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #162 (line in Coconut source)


_flush: IO[Unit] = IO(lambda: ident((), side_effect=lambda _: _sys.stdout.flush()))  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def withConsoleFormat(colors: bool, style: ConsoleFormat, action: IO[T.Any]) -> IO[T.Any]:  #168 (line in Coconut source)
    """
    withConsoleFormat :: (?colors :: Bool) => ConsoleFormatPrinter
    -- runs an action whose output has a format, if there are colors
    """  #172 (line in Coconut source)
    if colors:  #173 (line in Coconut source)
        return _coconut_tail_call_of((finally_))(((seqM)(_write("\x1b[{_coconut_format_0}m".format(_coconut_format_0=(style.codes))), action)), _write("\x1b[0m"))  #173 (line in Coconut source)
    return action  #173 (line in Coconut source)


#: what goes to the start of the line, and clears it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConsoleFormat)  #168 (line in Coconut source)


_clear_line = "\r\x1b[2K"  #177 (line in Coconut source)


# What there is to print:


class _coconut_union_TestOutput(_coconut.union_base):  #183 (line in Coconut source)
    """
    data TestOutput
      = PrintTest String (IO ()) (Progress -> IO ()) (Result -> IO ())
      | PrintHeading String (IO ()) TestOutput
      | Skip
      | Seq TestOutput TestOutput
    -- a Monoid: how to print a test's name, its progress, and its result, or
    --  the name of a group and what's in it
    """  #192 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    if TYPE_CHECKING:  #183 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PrintTest], _coconut.typing.Type[PrintHeading], _coconut.typing.Type[Skip], _coconut.typing.Type[Seq]], ...]]'  #183 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TestOutput]]'  #183 (line in Coconut source)
    else:  #183 (line in Coconut source)
        _coconut_union_variants = ('PrintTest', 'PrintHeading', 'Skip', 'Seq')  #183 (line in Coconut source)

    def __mappend__(self: TestOutput, other: TestOutput) -> TestOutput:  # pyright: ignore[reportGeneralTypeIssues]  #200 (line in Coconut source)
        return Seq(self, other)  #200 (line in Coconut source)


    @staticmethod  #202 (line in Coconut source)
    def __mempty__() -> TestOutput:  #203 (line in Coconut source)
        return Skip()  #203 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #183 (line in Coconut source)
_coconut.class_named(_coconut_py_str('TestOutput'))(_coconut_union_TestOutput)  #183 (line in Coconut source)
class PrintTest(_coconut_union_TestOutput, _coconut.typing.NamedTuple("PrintTest", [("name", 'str'), ("printName", 'IO[T.Any]'), ("printProgress", '_coconut.typing.Callable[[Progress], IO[T.Any]]'), ("printResult", '_coconut.typing.Callable[[Result], IO[T.Any]]')]), _coconut.union_variant):  #193 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ('name', 'printName', 'printProgress', 'printResult')  #193 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        name: str  #193 (line in Coconut source)
        printName: IO[T.Any]  #193 (line in Coconut source)
        printProgress: _coconut.typing.Callable[[Progress], IO[T.Any]]  #193 (line in Coconut source)
        printResult: _coconut.typing.Callable[[Result], IO[T.Any]]  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, printName, printProgress, printResult,) = _coconut.data_field_getters(4)  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'printName', 'printProgress', 'printResult'))  #193 (line in Coconut source)
class PrintHeading(_coconut_union_TestOutput, _coconut.typing.NamedTuple("PrintHeading", [("name", 'str'), ("printHeading", 'IO[T.Any]'), ("body", 'TestOutput')]), _coconut.union_variant):  #196 (line in Coconut source)
    __slots__ = ()  #196 (line in Coconut source)
    _coconut_is_data = True  #196 (line in Coconut source)
    __match_args__ = ('name', 'printHeading', 'body')  #196 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #196 (line in Coconut source)
    def __eq__(self, other):  #196 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #196 (line in Coconut source)
    def __hash__(self):  #196 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #196 (line in Coconut source)
    if not TYPE_CHECKING:  #196 (line in Coconut source)
        name: str  #196 (line in Coconut source)
        printHeading: IO[T.Any]  #196 (line in Coconut source)
        body: TestOutput  #196 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #196 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #196 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #196 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #196 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #196 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, printHeading, body,) = _coconut.data_field_getters(3)  #196 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #196 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'printHeading', 'body'))  #196 (line in Coconut source)
class Skip(_coconut_union_TestOutput, _coconut.collections.namedtuple("Skip", ()), _coconut.union_variant):  #197 (line in Coconut source)
    __slots__ = ()  #197 (line in Coconut source)
    _coconut_is_data = True  #197 (line in Coconut source)
    __match_args__ = ()  #197 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #197 (line in Coconut source)
    def __eq__(self, other):  #197 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #197 (line in Coconut source)
    def __hash__(self):  #197 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #197 (line in Coconut source)
    if not TYPE_CHECKING:  #197 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #197 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #197 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #197 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #197 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #197 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #197 (line in Coconut source)

class Seq(_coconut_union_TestOutput, _coconut.typing.NamedTuple("Seq", [("first", 'TestOutput'), ("second", 'TestOutput')]), _coconut.union_variant):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ('first', 'second')  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        first: TestOutput  #198 (line in Coconut source)
        second: TestOutput  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #198 (line in Coconut source)
if TYPE_CHECKING:  #183 (line in Coconut source)
    TestOutput = PrintTest | PrintHeading | Skip | Seq  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    _coconut_union_TestOutput.__union_variants__ = (PrintTest, PrintHeading, Skip, Seq)  #183 (line in Coconut source)
    _coconut_union_TestOutput.__union__ = _coconut_union_TestOutput  #183 (line in Coconut source)
    TestOutput = _coconut_union_TestOutput  #183 (line in Coconut source)

if TYPE_CHECKING:  #206 (line in Coconut source)
    def applyHook(hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]], output: TestOutput, path: _coconut.typing.Sequence[TestName]=...) -> TestOutput:  #206 (line in Coconut source)
        """
    applyHook :: ([TestName] -> Result -> IO Result) -> TestOutput -> TestOutput
    -- changes each result before it's printed; the names are the test's, and
    --  those of the groups it's in, from the inside out
    """  #206 (line in Coconut source)

        ...  #206 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]], output: TestOutput, path: _coconut.typing.Sequence[TestName]=_coconut.typing.cast(_coconut.typing.Any, ...)) -> None:  #206 (line in Coconut source)
        if _coconut.isinstance(output, PrintTest) or _coconut.isinstance(output, PrintHeading) or _coconut.isinstance(output, Seq) or _coconut.isinstance(output, Skip):  #206 (line in Coconut source)
            pass  #206 (line in Coconut source)
        else:  #206 (line in Coconut source)
            _coconut.match_must_be_total(output)  #206 (line in Coconut source)

else:  #206 (line in Coconut source)
    @_coconut_match_params('2 hook, output, path=()', {"hook": '_coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]]', "output": 'TestOutput', "path": '_coconut.typing.Sequence[TestName]', "return": 'TestOutput'})  #206 (line in Coconut source)
    def applyHook(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)
        """
    applyHook :: ([TestName] -> Result -> IO Result) -> TestOutput -> TestOutput
    -- changes each result before it's printed; the names are the test's, and
    --  those of the groups it's in, from the inside out
    """  #206 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        if TYPE_CHECKING:  #206 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #206 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #206 (line in Coconut source)
        if not _coconut_match_check_0:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_progress = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #213 (line in Coconut source)
                hook = _coconut_sentinel  #213 (line in Coconut source)
                name = _coconut_sentinel  #213 (line in Coconut source)
                start = _coconut_sentinel  #213 (line in Coconut source)
                progress = _coconut_sentinel  #213 (line in Coconut source)
                end = _coconut_sentinel  #213 (line in Coconut source)
                path = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("hook" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #213 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, PrintTest):  #213 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is PrintTest and _coconut.len(_coconut_match_temp_3) == 4 else _coconut_match_data_fields(_coconut_match_temp_3, PrintTest, 'PrintTest', 4)  #213 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #213 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_5[1]  #213 (line in Coconut source)
                        _coconut_match_set_name_progress = _coconut_match_temp_5[2]  #213 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_5[3]  #213 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_sentinel:  #213 (line in Coconut source)
                            _coconut_match_temp_4 = ()  #213 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_4  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_0 = True  #213 (line in Coconut source)
            if _coconut_match_check_0:  #213 (line in Coconut source)
                hook = _coconut_match_set_name_hook  #213 (line in Coconut source)
                name = _coconut_match_set_name_name  #213 (line in Coconut source)
                start = _coconut_match_set_name_start  #213 (line in Coconut source)
                progress = _coconut_match_set_name_progress  #213 (line in Coconut source)
                end = _coconut_match_set_name_end  #213 (line in Coconut source)
                path = _coconut_match_set_name_path  #213 (line in Coconut source)

                return PrintTest(name, start, progress, lambda result: (bind)(hook([name, *path], result), end))  #214 (line in Coconut source)

        if not _coconut_match_check_0:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
            if TYPE_CHECKING:  #215 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #215 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_sentinel  #215 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #215 (line in Coconut source)
                _coconut_match_set_name_heading = _coconut_sentinel  #215 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #215 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #215 (line in Coconut source)
                hook = _coconut_sentinel  #215 (line in Coconut source)
                name = _coconut_sentinel  #215 (line in Coconut source)
                heading = _coconut_sentinel  #215 (line in Coconut source)
                body = _coconut_sentinel  #215 (line in Coconut source)
                path = _coconut_sentinel  #215 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("hook" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_match_args[0]  #215 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #215 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PrintHeading):  #215 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PrintHeading and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, PrintHeading, 'PrintHeading', 3)  #215 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #215 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_8[0]  #215 (line in Coconut source)
                        _coconut_match_set_name_heading = _coconut_match_temp_8[1]  #215 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_8[2]  #215 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_7 is _coconut_sentinel:  #215 (line in Coconut source)
                            _coconut_match_temp_7 = ()  #215 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_7  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_0 = True  #215 (line in Coconut source)
            if _coconut_match_check_0:  #215 (line in Coconut source)
                hook = _coconut_match_set_name_hook  #215 (line in Coconut source)
                name = _coconut_match_set_name_name  #215 (line in Coconut source)
                heading = _coconut_match_set_name_heading  #215 (line in Coconut source)
                body = _coconut_match_set_name_body  #215 (line in Coconut source)
                path = _coconut_match_set_name_path  #215 (line in Coconut source)

                return PrintHeading(name, heading, applyHook(hook, body, [name, *path]))  #216 (line in Coconut source)

        if not _coconut_match_check_0:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #217 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #217 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_sentinel  #217 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #217 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #217 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #217 (line in Coconut source)
                hook = _coconut_sentinel  #217 (line in Coconut source)
                a = _coconut_sentinel  #217 (line in Coconut source)
                b = _coconut_sentinel  #217 (line in Coconut source)
                path = _coconut_sentinel  #217 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("hook" not in _coconut_match_kwargs) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_set_name_hook = _coconut_match_args[0]  #217 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #217 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #217 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Seq):  #217 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Seq and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, Seq, 'Seq', 2)  #217 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #217 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_11[0]  #217 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_11[1]  #217 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_10 is _coconut_sentinel:  #217 (line in Coconut source)
                            _coconut_match_temp_10 = ()  #217 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_10  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_0 = True  #217 (line in Coconut source)
            if _coconut_match_check_0:  #217 (line in Coconut source)
                hook = _coconut_match_set_name_hook  #217 (line in Coconut source)
                a = _coconut_match_set_name_a  #217 (line in Coconut source)
                b = _coconut_match_set_name_b  #217 (line in Coconut source)
                path = _coconut_match_set_name_path  #217 (line in Coconut source)

                return Seq(applyHook(hook, a, path), applyHook(hook, b, path))  #217 (line in Coconut source)

        if not _coconut_match_check_0:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #218 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #218 (line in Coconut source)
                path = _coconut_sentinel  #218 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and (not (_coconut_match_args_len > 2 and "path" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #218 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #218 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Skip):  #218 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Skip and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, Skip, 'Skip', 0)  #218 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #218 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_13 is _coconut_sentinel:  #218 (line in Coconut source)
                            _coconut_match_temp_13 = ()  #218 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_13  #218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #218 (line in Coconut source)
                            _coconut_match_check_0 = True  #218 (line in Coconut source)
            if _coconut_match_check_0:  #218 (line in Coconut source)
                path = _coconut_match_set_name_path  #218 (line in Coconut source)

                return Skip()  #218 (line in Coconut source)



        if _coconut_match_check_0 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyHook:', _coconut_match_args)  #206 (line in Coconut source)




def _indent(level: int) -> str:  #221 (line in Coconut source)
    return "  " * level  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indent)  #221 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _alignment(options: OptionSet, tree: TestTree) -> int:  #224 (line in Coconut source)
    """How far to the right the results go: the width of the longest name, with its indentation."""  #225 (line in Coconut source)
    return _coconut_tail_call_of(foldTestTree0(lambda level: 0, trivialFold._replace(  #226 (line in Coconut source)
        foldSingle=lambda _options, name, _test: lambda level: len(name) + 2 * level,  #227 (line in Coconut source)
        foldGroup=lambda _options, _name, widths: lambda level: max((width(level + 1) for width in widths), default=0))  #228 (line in Coconut source)
        , options, tree))(0)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alignment)  #224 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def _format_description(level: int, text: str) -> str:  #232 (line in Coconut source)
    """Text at a level of indentation, after its first line."""  #233 (line in Coconut source)
    return _coconut_tail_call_of(text.rstrip("\n").replace)("\n", "\n" + _indent(level))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_description)  #232 (line in Coconut source)


def _progress_text(progress: Progress) -> str:  #237 (line in Coconut source)
    text = progress.progressText.splitlines()[0] if progress.progressText.strip() else ""  #238 (line in Coconut source)
    percent = "{_coconut_format_0:.0f}% ".format(_coconut_format_0=(100 * progress.progressPercent))  #239 (line in Coconut source)
    return percent if not text else text if progress.progressPercent == 0 else "{_coconut_format_0}: {_coconut_format_1}".format(_coconut_format_0=(text), _coconut_format_1=(percent))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_progress_text)  #237 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def buildTestOutput(colors: bool, options: OptionSet, tree: TestTree) -> TestOutput:  #243 (line in Coconut source)
    """
    buildTestOutput :: (?colors :: Bool) => OptionSet -> TestTree -> TestOutput
    """  #246 (line in Coconut source)
    _coconut_where_tricks_0 = lookupOption(AnsiTricks, options).getAnsiTricks  #255 (line in Coconut source)
# (leaving some room for the result)
    _coconut_where_room_0 = _shutil.get_terminal_size().columns - 20 if _coconut_where_tricks_0 else _sys.maxsize  #257 (line in Coconut source)
    _coconut_where_width_0 = min(_alignment(options, tree), _coconut_where_room_0)  #258 (line in Coconut source)


    return _coconut_tail_call_of(foldTestTree0(lambda level: Skip(), trivialFold._replace(  #247 (line in Coconut source)
        foldSingle=lambda _options, name, _test: _coconut_partial(_test_output,  #248 (line in Coconut source)
            colors, _coconut_where_tricks_0, lookupOption(MinDurationToReport, options).minDurationMicros, _coconut_where_width_0, name),  #249 (line in Coconut source)
        foldGroup=lambda _options, name, outputs: lambda level: PrintHeading(  #251 (line in Coconut source)
            name, _write("{_coconut_format_0}{_coconut_format_1}\n".format(_coconut_format_0=(_indent(level)), _coconut_format_1=(name))), reduce(mappend, [f(level + 1) for f in outputs], Skip()))),  #252 (line in Coconut source)
        options, tree))(0)  #254 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildTestOutput)  #243 (line in Coconut source)


def _test_output(colors: bool, tricks: bool, min_micros: int, width: int, name: str, level: int) -> TestOutput:  #261 (line in Coconut source)
    title = "{_coconut_format_0}{_coconut_format_1}: ".format(_coconut_format_0=(_indent(level)), _coconut_format_1=(name)).ljust(width + 2)  #262 (line in Coconut source)
    restart = _clear_line + title if tricks else ""  #263 (line in Coconut source)

    @_coconut_tco  #265 (line in Coconut source)
    def styled(style: ConsoleFormat, text: str) -> IO[Unit]:  #265 (line in Coconut source)
        return _coconut_tail_call_of(withConsoleFormat)(colors, style, _write(text))  #265 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(styled, None, {"ConsoleFormat": lambda: ConsoleFormat, "str": lambda: str, "IO": lambda: IO, "Unit": lambda: Unit})  #265 (line in Coconut source)


    @_coconut_tco  #267 (line in Coconut source)
    def print_progress(progress: Progress) -> IO[Unit]:  #267 (line in Coconut source)
        if (tricks and progress != emptyProgress):  #269 (line in Coconut source)
            return _coconut_tail_call_of((seqM))((seqM)(_write(restart), styled(infoOkFormat, _progress_text(progress))), _flush)  #268 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #270 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(print_progress, None, {"Progress": lambda: Progress, "IO": lambda: IO, "Unit": lambda: Unit})  #267 (line in Coconut source)


    @do  #272 (line in Coconut source)
    async def print_result(result: Result) -> IO[Unit]:  #273 (line in Coconut source)
        style, info_style = _styles(result)  #274 (line in Coconut source)
        time = " ({_coconut_format_0:.2f}s)".format(_coconut_format_0=(result.resultTime)) if result.resultTime * 10**6 >= min_micros else ""  #275 (line in Coconut source)
        await _write(restart)  #276 (line in Coconut source)
        await styled(style, result.resultShortDescription + time + "\n")  #277 (line in Coconut source)
        await when(result.resultDescription != "", styled(  #278 (line in Coconut source)
            info_style, "{_coconut_format_0}{_coconut_format_1}\n".format(_coconut_format_0=(_indent(level + 1)), _coconut_format_1=(_format_description(level + 1, result.resultDescription)))))  #279 (line in Coconut source)
        await result.resultDetailsPrinter.printDetails(level, _coconut_partial(withConsoleFormat, colors))  #281 (line in Coconut source)
        return _flush  #282 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(print_result, None, {"Result": lambda: Result, "IO": lambda: IO, "Unit": lambda: Unit})  #272 (line in Coconut source)


    return PrintTest(name, (seqM)(_write(title), _flush), print_progress, print_result)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_test_output)  #261 (line in Coconut source)


def _styles(result: Result) -> (_coconut.typing.Tuple[ConsoleFormat, ConsoleFormat]):  #287 (line in Coconut source)
    """The formats of a result's short description, and of its description."""  #288 (line in Coconut source)
    _coconut_case_match_to_1 = result.resultOutcome  #289 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #290 (line in Coconut source)
    if TYPE_CHECKING:  #290 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #290 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Success):  #290 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_1, Success, 'Success', 0)  #290 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #290 (line in Coconut source)
            _coconut_case_match_check_1 = True  #290 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #290 (line in Coconut source)
        return (okFormat, infoOkFormat)  #290 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #291 (line in Coconut source)
        if TYPE_CHECKING:  #291 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #291 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Failure):  #291 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_1, Failure, 'Failure', 1)  #291 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #291 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_temp_16[0]  #291 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, TestDepFailed):  #291 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, TestDepFailed, 'TestDepFailed', 0)  #291 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #291 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #291 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #291 (line in Coconut source)
            return (skippedFormat, infoFailFormat)  #291 (line in Coconut source)
    return (failFormat, infoFailFormat)  #292 (line in Coconut source)


# Printing it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_styles)  #287 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def _until_done(status: TVar[T.Any], printProgress: _coconut.typing.Callable[[Progress], IO[T.Any]]) -> IO[Result]:  #298 (line in Coconut source)
    """Waits for a test's result, printing its progress."""  #299 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda old: (bind)(patiently(atomically((bind)(readTVar(status), _coconut_partial(_news, old)))),  #300 (line in Coconut source)
        (_coconut_lambda_partial(either, lambda progress: (fmap)(const(Left(progress)), printProgress(progress)), _coconut_base_compose(Right, (pure, 0, False)))))  #301 (line in Coconut source)
        , emptyProgress)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_done)  #298 (line in Coconut source)


if TYPE_CHECKING:  #305 (line in Coconut source)
    @_coconut_tco  #305 (line in Coconut source)
    def _news(old: Progress, status: Status) -> STM[Either[Progress, Result]]:  #305 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #305 (line in Coconut source)
else:  #305 (line in Coconut source)
    @_coconut_tco  #305 (line in Coconut source)
    @_coconut_match_params('2 old, status', {"old": 'Progress', "status": 'Status', "return": 'STM[Either[Progress, Result]]'})  #306 (line in Coconut source)
    def _news(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #305 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #305 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #305 (line in Coconut source)

        if TYPE_CHECKING:  #305 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #305 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #305 (line in Coconut source)
        if not _coconut_match_check_1:  #307 (line in Coconut source)
            if TYPE_CHECKING:  #307 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #307 (line in Coconut source)
                _coconut_match_set_name_progress = _coconut_sentinel  #307 (line in Coconut source)
                old = _coconut_sentinel  #307 (line in Coconut source)
                progress = _coconut_sentinel  #307 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("old" not in _coconut_match_kwargs):  #307 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[0]  #307 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #307 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Executing):  #307 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Executing, 'Executing', 1)  #307 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #307 (line in Coconut source)
                        _coconut_match_set_name_progress = _coconut_match_temp_20[0]  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_1 = True  #307 (line in Coconut source)
            if _coconut_match_check_1:  #307 (line in Coconut source)
                old = _coconut_match_set_name_old  #307 (line in Coconut source)
                progress = _coconut_match_set_name_progress  #307 (line in Coconut source)
                if progress != old:  #307 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(Left(progress))  #307 (line in Coconut source)
                else:  #307 (line in Coconut source)
                    _coconut_match_check_1 = False  #307 (line in Coconut source)

        if not _coconut_match_check_1:  #308 (line in Coconut source)
            if TYPE_CHECKING:  #308 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #308 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #308 (line in Coconut source)
                result = _coconut_sentinel  #308 (line in Coconut source)
            if _coconut_match_args_len == 2:  #308 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Done):  #308 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Done, 'Done', 1)  #308 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #308 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_22[0]  #308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                            _coconut_match_check_1 = True  #308 (line in Coconut source)
            if _coconut_match_check_1:  #308 (line in Coconut source)
                result = _coconut_match_set_name_result  #308 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Right(result))  #308 (line in Coconut source)

        if not _coconut_match_check_1:  #309 (line in Coconut source)
            if TYPE_CHECKING:  #309 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #309 (line in Coconut source)
            if _coconut_match_args_len == 2:  #309 (line in Coconut source)
                if not _coconut_match_kwargs:  #309 (line in Coconut source)
                    _coconut_match_check_1 = True  #309 (line in Coconut source)
            if _coconut_match_check_1:  #309 (line in Coconut source)

                return retry  #309 (line in Coconut source)



        if _coconut_match_check_1 is False:  #305 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _news:', _coconut_match_args)  #305 (line in Coconut source)




if TYPE_CHECKING:  #312 (line in Coconut source)
    _FoldTest: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[str, IO[T.Any], IO[Result], _coconut.typing.Callable[[Result], IO[T.Any]]], T.Any]'  #312 (line in Coconut source)
else:  #312 (line in Coconut source)
    _FoldTest = _coconut_type_alias('_FoldTest', '_coconut.typing.Callable[[str, IO[T.Any], IO[Result], _coconut.typing.Callable[[Result], IO[T.Any]]], T.Any]', _coconut.globals())  #312 (line in Coconut source)



@_coconut_tco  #315 (line in Coconut source)
def foldTestOutput(  #315 (line in Coconut source)
    foldTest: _FoldTest,  #316 (line in Coconut source)
    foldHeading: _coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any],  #317 (line in Coconut source)
    empty: T.Any,  #318 (line in Coconut source)
    output: TestOutput,  #319 (line in Coconut source)
    statuses: StatusMap  #320 (line in Coconut source)
    ) -> T.Any:  #321 (line in Coconut source)
    """
    foldTestOutput :: Monoid b => (String -> IO () -> IO Result -> (Result -> IO ()) -> b) -> (String -> IO () -> b -> b) -> TestOutput -> StatusMap -> b
    -- what's to be done for each test and heading, given how to print it and
    --  how to wait for the result; empty is the monoid's mempty
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(_fold_output)(foldTest, foldHeading, empty, iter(statuses.values()), output)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldTestOutput)  #315 (line in Coconut source)


if TYPE_CHECKING:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    def _fold_output(test: _FoldTest, heading: _coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any], empty: T.Any, statuses: T.Iterator[TVar[T.Any]], output: TestOutput,) -> T.Any:  #330 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #330 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(test: _FoldTest, heading: _coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any], empty: T.Any, statuses: T.Iterator[TVar[T.Any]], output: TestOutput,) -> None:  #330 (line in Coconut source)
        if _coconut.isinstance(output, PrintTest) or _coconut.isinstance(output, PrintHeading) or _coconut.isinstance(output, Skip) or _coconut.isinstance(output, Seq):  #330 (line in Coconut source)
            pass  #330 (line in Coconut source)
        else:  #330 (line in Coconut source)
            _coconut.match_must_be_total(output)  #330 (line in Coconut source)

else:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    @_coconut_match_params('5 test, heading, empty, statuses, output', {"test": '_FoldTest', "heading": '_coconut.typing.Callable[[str, IO[T.Any], T.Any], T.Any]', "empty": 'T.Any', "statuses": 'T.Iterator[TVar[T.Any]]', "output": 'TestOutput', "return": 'T.Any'})  #331 (line in Coconut source)
    def _fold_output(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #330 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #330 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #330 (line in Coconut source)

        if TYPE_CHECKING:  #330 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #330 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #330 (line in Coconut source)
        if not _coconut_match_check_2:  #338 (line in Coconut source)
            if TYPE_CHECKING:  #338 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_sentinel  #338 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_sentinel  #338 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #338 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #338 (line in Coconut source)
                _coconut_match_set_name_progress = _coconut_sentinel  #338 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #338 (line in Coconut source)
                test = _coconut_sentinel  #338 (line in Coconut source)
                statuses = _coconut_sentinel  #338 (line in Coconut source)
                name = _coconut_sentinel  #338 (line in Coconut source)
                start = _coconut_sentinel  #338 (line in Coconut source)
                progress = _coconut_sentinel  #338 (line in Coconut source)
                end = _coconut_sentinel  #338 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("test" not in _coconut_match_kwargs) and ("statuses" not in _coconut_match_kwargs):  #338 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_args[0]  #338 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_match_args[3]  #338 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[4]  #338 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, PrintTest):  #338 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is PrintTest and _coconut.len(_coconut_match_temp_23) == 4 else _coconut_match_data_fields(_coconut_match_temp_23, PrintTest, 'PrintTest', 4)  #338 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #338 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[0]  #338 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_24[1]  #338 (line in Coconut source)
                        _coconut_match_set_name_progress = _coconut_match_temp_24[2]  #338 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_24[3]  #338 (line in Coconut source)
                        if not _coconut_match_kwargs:  #338 (line in Coconut source)
                            _coconut_match_check_2 = True  #338 (line in Coconut source)
            if _coconut_match_check_2:  #338 (line in Coconut source)
                test = _coconut_match_set_name_test  #338 (line in Coconut source)
                statuses = _coconut_match_set_name_statuses  #338 (line in Coconut source)
                name = _coconut_match_set_name_name  #338 (line in Coconut source)
                start = _coconut_match_set_name_start  #338 (line in Coconut source)
                progress = _coconut_match_set_name_progress  #338 (line in Coconut source)
                end = _coconut_match_set_name_end  #338 (line in Coconut source)

                return _coconut_tail_call_of(test)(name, start, _until_done(next(statuses), progress), end)  #339 (line in Coconut source)

        if not _coconut_match_check_2:  #340 (line in Coconut source)
            if TYPE_CHECKING:  #340 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #340 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_sentinel  #340 (line in Coconut source)
                _coconut_match_set_name_heading = _coconut_sentinel  #340 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_sentinel  #340 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_sentinel  #340 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #340 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #340 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #340 (line in Coconut source)
                test = _coconut_sentinel  #340 (line in Coconut source)
                heading = _coconut_sentinel  #340 (line in Coconut source)
                empty = _coconut_sentinel  #340 (line in Coconut source)
                statuses = _coconut_sentinel  #340 (line in Coconut source)
                name = _coconut_sentinel  #340 (line in Coconut source)
                start = _coconut_sentinel  #340 (line in Coconut source)
                body = _coconut_sentinel  #340 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("test" not in _coconut_match_kwargs) and ("heading" not in _coconut_match_kwargs) and ("empty" not in _coconut_match_kwargs) and ("statuses" not in _coconut_match_kwargs):  #340 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_args[0]  #340 (line in Coconut source)
                _coconut_match_set_name_heading = _coconut_match_args[1]  #340 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #340 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_match_args[3]  #340 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[4]  #340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, PrintHeading):  #340 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is PrintHeading and _coconut.len(_coconut_match_temp_25) == 3 else _coconut_match_data_fields(_coconut_match_temp_25, PrintHeading, 'PrintHeading', 3)  #340 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #340 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_26[0]  #340 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_26[1]  #340 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_26[2]  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_2 = True  #340 (line in Coconut source)
            if _coconut_match_check_2:  #340 (line in Coconut source)
                test = _coconut_match_set_name_test  #340 (line in Coconut source)
                heading = _coconut_match_set_name_heading  #340 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #340 (line in Coconut source)
                statuses = _coconut_match_set_name_statuses  #340 (line in Coconut source)
                name = _coconut_match_set_name_name  #340 (line in Coconut source)
                start = _coconut_match_set_name_start  #340 (line in Coconut source)
                body = _coconut_match_set_name_body  #340 (line in Coconut source)

                return _coconut_tail_call_of(heading)(name, start, _fold_output(test, heading, empty, statuses, body))  #341 (line in Coconut source)

        if not _coconut_match_check_2:  #342 (line in Coconut source)
            if TYPE_CHECKING:  #342 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #342 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_sentinel  #342 (line in Coconut source)
                empty = _coconut_sentinel  #342 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("empty" not in _coconut_match_kwargs):  #342 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #342 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[4]  #342 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Skip):  #342 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Skip and _coconut.len(_coconut_match_temp_27) == 0 else _coconut_match_data_fields(_coconut_match_temp_27, Skip, 'Skip', 0)  #342 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #342 (line in Coconut source)
                        if not _coconut_match_kwargs:  #342 (line in Coconut source)
                            _coconut_match_check_2 = True  #342 (line in Coconut source)
            if _coconut_match_check_2:  #342 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #342 (line in Coconut source)

                return empty  #342 (line in Coconut source)

        if not _coconut_match_check_2:  #343 (line in Coconut source)
            if TYPE_CHECKING:  #343 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #343 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_sentinel  #343 (line in Coconut source)
                _coconut_match_set_name_heading = _coconut_sentinel  #343 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_sentinel  #343 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_sentinel  #343 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #343 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #343 (line in Coconut source)
                test = _coconut_sentinel  #343 (line in Coconut source)
                heading = _coconut_sentinel  #343 (line in Coconut source)
                empty = _coconut_sentinel  #343 (line in Coconut source)
                statuses = _coconut_sentinel  #343 (line in Coconut source)
                a = _coconut_sentinel  #343 (line in Coconut source)
                b = _coconut_sentinel  #343 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("test" not in _coconut_match_kwargs) and ("heading" not in _coconut_match_kwargs) and ("empty" not in _coconut_match_kwargs) and ("statuses" not in _coconut_match_kwargs):  #343 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_args[0]  #343 (line in Coconut source)
                _coconut_match_set_name_heading = _coconut_match_args[1]  #343 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_args[2]  #343 (line in Coconut source)
                _coconut_match_set_name_statuses = _coconut_match_args[3]  #343 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[4]  #343 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Seq):  #343 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Seq and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, Seq, 'Seq', 2)  #343 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #343 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_30[0]  #343 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_30[1]  #343 (line in Coconut source)
                        if not _coconut_match_kwargs:  #343 (line in Coconut source)
                            _coconut_match_check_2 = True  #343 (line in Coconut source)
            if _coconut_match_check_2:  #343 (line in Coconut source)
                test = _coconut_match_set_name_test  #343 (line in Coconut source)
                heading = _coconut_match_set_name_heading  #343 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #343 (line in Coconut source)
                statuses = _coconut_match_set_name_statuses  #343 (line in Coconut source)
                a = _coconut_match_set_name_a  #343 (line in Coconut source)
                b = _coconut_match_set_name_b  #343 (line in Coconut source)

                first = _fold_output(test, heading, empty, statuses, a)  #344 (line in Coconut source)
                return _coconut_tail_call_of((mappend))(first, _fold_output(test, heading, empty, statuses, b))  #345 (line in Coconut source)



        if _coconut_match_check_2 is False:  #330 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fold_output:', _coconut_match_args)  #330 (line in Coconut source)




class _Printing(_coconut.typing.NamedTuple("_Printing", [("run", 'IO[T.Any]'), ("hasTests", 'bool')])):  #348 (line in Coconut source)
    """How to print part of a tree, and whether there are any tests in it."""  #349 (line in Coconut source)

    __slots__ = ()  #348 (line in Coconut source)
    _coconut_is_data = True  #348 (line in Coconut source)
    __match_args__ = ('run', 'hasTests')  #348 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #348 (line in Coconut source)
    def __eq__(self, other):  #348 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #348 (line in Coconut source)
    def __hash__(self):  #348 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #348 (line in Coconut source)
    if not TYPE_CHECKING:  #348 (line in Coconut source)
        run: IO[T.Any]  #348 (line in Coconut source)
        hasTests: bool  #348 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #348 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #348 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #348 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #348 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #348 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run, hasTests,) = _coconut.data_field_getters(2)  #348 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #348 (line in Coconut source)
    def __new__(cls, run: IO[T.Any], hasTests: bool=True):  #348 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (run, hasTests))  #348 (line in Coconut source)
    if not TYPE_CHECKING:  #348 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #348 (line in Coconut source)
        _field_defaults = {"hasTests": __new__.__defaults__[0]}  #348 (line in Coconut source)

    def __mappend__(self, other: _Printing) -> _Printing:  #351 (line in Coconut source)
        return _Printing((seqM)(self.run, other.run), self.hasTests or other.hasTests)  #352 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run', 'hasTests'))  #352 (line in Coconut source)

def _console_output(output: TestOutput, statuses: StatusMap) -> IO[T.Any]:  #355 (line in Coconut source)
    _coconut_where_nothing_printed_0 = _Printing(IO.__pure__(()), False)  #361 (line in Coconut source)


    return foldTestOutput(  #356 (line in Coconut source)
        lambda _, start, result, end: _Printing((bind)((seqM)(start, result), end)),  #357 (line in Coconut source)
        lambda _, heading, body: _Printing((seqM)(heading, body.run), True) if body.hasTests else  #358 (line in Coconut source)
        _coconut_where_nothing_printed_0, _coconut_where_nothing_printed_0, output, statuses  #359 (line in Coconut source)
        ).run  #360 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_console_output)  #355 (line in Coconut source)


class _Hiding(_coconut.typing.NamedTuple("_Hiding", [("run", 'IO[bool]')])):  #364 (line in Coconut source)
    """Prints part of a tree without its successes, saying whether there were any failures."""  #365 (line in Coconut source)

    __slots__ = ()  #364 (line in Coconut source)
    _coconut_is_data = True  #364 (line in Coconut source)
    __match_args__ = ('run',)  #364 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #364 (line in Coconut source)
    def __eq__(self, other):  #364 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #364 (line in Coconut source)
    def __hash__(self):  #364 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #364 (line in Coconut source)
    if not TYPE_CHECKING:  #364 (line in Coconut source)
        run: IO[bool]  #364 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #364 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #364 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #364 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #364 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #364 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #364 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #364 (line in Coconut source)

    def __mappend__(self, other: _Hiding) -> _Hiding:  #367 (line in Coconut source)
        return _Hiding((bind)(self.run, (lambda a: (fmap)(lambda b: a or b, other.run))))  #368 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #368 (line in Coconut source)

def _output_hiding_successes(output: TestOutput, statuses: StatusMap) -> IO[T.Any]:  #371 (line in Coconut source)
    """Prints everything, and then clears the successes."""  #372 (line in Coconut source)
    return foldTestOutput(  #373 (line in Coconut source)
        lambda _, start, result, end: _Hiding((bind)((seqM)(start, result), (lambda r:  #374 (line in Coconut source)
        (fmap)(const(not resultSuccessful(r)), (  #376 (line in Coconut source)
            _write(_clear_line) if resultSuccessful(r) else end(r)))))),  #375 (line in Coconut source)
        lambda _, heading, body: _Hiding((bind)((seqM)(heading, body.run), (lambda failed:  #377 (line in Coconut source)
        (fmap)(const(failed), (  #379 (line in Coconut source)
            pure(()) if failed else _write("\x1b[1F" + _clear_line)))))),  #378 (line in Coconut source)
        _Hiding(IO.__pure__(False)), output, statuses  #380 (line in Coconut source)
        ).run  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_output_hiding_successes)  #371 (line in Coconut source)


class _Streaming(_coconut.typing.NamedTuple("_Streaming", [("run", '_coconut.typing.Callable[[_coconut.typing.Sequence[IO[T.Any]]], IO[_coconut.typing.Sequence[IO[T.Any]]]]')])):  #384 (line in Coconut source)
    """Prints part of a tree, given the headings that haven't been printed yet, for those that still haven't been."""  #385 (line in Coconut source)

    __slots__ = ()  #384 (line in Coconut source)
    _coconut_is_data = True  #384 (line in Coconut source)
    __match_args__ = ('run',)  #384 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #384 (line in Coconut source)
    def __eq__(self, other):  #384 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #384 (line in Coconut source)
    def __hash__(self):  #384 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #384 (line in Coconut source)
    if not TYPE_CHECKING:  #384 (line in Coconut source)
        run: _coconut.typing.Callable[[_coconut.typing.Sequence[IO[T.Any]]], IO[_coconut.typing.Sequence[IO[T.Any]]]]  #384 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #384 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #384 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #384 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #384 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #384 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #384 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #384 (line in Coconut source)

    def __mappend__(self, other: _Streaming) -> _Streaming:  #387 (line in Coconut source)
        return _Streaming(lambda headings: (bind)(self.run(headings), other.run))  #388 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #388 (line in Coconut source)

@_coconut_tco  #391 (line in Coconut source)
def _stream_hiding_successes(output: TestOutput, statuses: StatusMap) -> IO[T.Any]:  #391 (line in Coconut source)
    """Prints each failure, after the headings above it that haven't been printed."""  #392 (line in Coconut source)
    return _coconut_tail_call_of(foldTestOutput(  #393 (line in Coconut source)
        lambda _, start, result, end: _Streaming(lambda headings: (bind)(result, (lambda r: (  #394 (line in Coconut source)
            IO.__pure__(headings) if resultSuccessful(r) else (  #395 (line in Coconut source)
                (fmap)(const(()), reduce(seqM, [*headings, start, end(r)]))))))),  #396 (line in Coconut source)
        lambda _, heading, body: _Streaming(lambda headings:  #399 (line in Coconut source)
            ((fmap)(lambda left: left[:len(headings)], body.run([*headings, heading])))),  #401 (line in Coconut source)
        _Streaming(IO.__pure__), output, statuses  #403 (line in Coconut source)
        ).run)(())  #404 (line in Coconut source)


# Statistics:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_hiding_successes)  #391 (line in Coconut source)


class Statistics(_coconut.typing.NamedTuple("Statistics", [("statTotal", 'int'), ("statFailures", 'int')])):  #410 (line in Coconut source)
    """
    data Statistics = Statistics {statTotal :: Int, statFailures :: Int}
    -- a Monoid
    """  #414 (line in Coconut source)

    __slots__ = ()  #410 (line in Coconut source)
    _coconut_is_data = True  #410 (line in Coconut source)
    __match_args__ = ('statTotal', 'statFailures')  #410 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #410 (line in Coconut source)
    def __eq__(self, other):  #410 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #410 (line in Coconut source)
    def __hash__(self):  #410 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #410 (line in Coconut source)
    if not TYPE_CHECKING:  #410 (line in Coconut source)
        statTotal: int  #410 (line in Coconut source)
        statFailures: int  #410 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #410 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #410 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #410 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #410 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #410 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (statTotal, statFailures,) = _coconut.data_field_getters(2)  #410 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #410 (line in Coconut source)

    def __mappend__(self, other: Statistics) -> Statistics:  #416 (line in Coconut source)
        return Statistics(self.statTotal + other.statTotal, self.statFailures + other.statFailures)  #417 (line in Coconut source)


    @staticmethod  #419 (line in Coconut source)
    def __mempty__() -> Statistics:  #420 (line in Coconut source)
        return Statistics(0, 0)  #420 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('statTotal', 'statFailures'))  #420 (line in Coconut source)

@_coconut_tco  #423 (line in Coconut source)
def computeStatistics(statuses: StatusMap) -> IO[Statistics]:  #423 (line in Coconut source)
    """
    computeStatistics :: StatusMap -> IO Statistics
    -- waits for all of the tests
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(foldM)(  #428 (line in Coconut source)
        lambda total, status: (fmap)(  #429 (line in Coconut source)
            lambda result: (mappend)(total, Statistics(1, int(not resultSuccessful(result)))),  #430 (line in Coconut source)
        _until_done(status, const(IO.__pure__(())))),  #429 (line in Coconut source)
        Statistics(0, 0),  #432 (line in Coconut source)
        statuses.values())  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeStatistics)  #423 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def _statistics(colors: bool, stats: Statistics, ending: str) -> IO[Unit]:  #437 (line in Coconut source)
    if stats.statFailures:  #440 (line in Coconut source)
        return _coconut_tail_call_of(withConsoleFormat)(colors, failFormat, _write(  #438 (line in Coconut source)
            "{_coconut_format_0} out of {_coconut_format_1} tests failed{_coconut_format_2}\n".format(_coconut_format_0=(stats.statFailures), _coconut_format_1=(stats.statTotal), _coconut_format_2=(ending))))  #439 (line in Coconut source)
    return _coconut_tail_call_of(withConsoleFormat)(colors, okFormat, _write("All {_coconut_format_0} tests passed{_coconut_format_1}\n".format(_coconut_format_0=(stats.statTotal), _coconut_format_1=(ending))))  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statistics)  #437 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def printStatistics(colors: bool, stats: Statistics, time: Time) -> IO[Unit]:  #445 (line in Coconut source)
    """
    printStatistics :: (?colors :: Bool) => Statistics -> Time -> IO ()
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_write("\n"), _statistics(colors, stats, " ({_coconut_format_0:.2f}s)".format(_coconut_format_0=(time))))  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printStatistics)  #445 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def printStatisticsNoTime(colors: bool, stats: Statistics) -> IO[Unit]:  #452 (line in Coconut source)
    """
    printStatisticsNoTime :: (?colors :: Bool) => Statistics -> IO ()
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(_statistics)(colors, stats, "")  #456 (line in Coconut source)


# The reporter:


#: consoleTestReporterOptions :: [OptionDescription]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(printStatisticsNoTime)  #452 (line in Coconut source)


consoleTestReporterOptions = [  #463 (line in Coconut source)
    Option(Quiet), Option(HideSuccesses), Option(MinDurationToReport), Option(UseColor), Option(AnsiTricks)]  #464 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def consoleTestReporterWithHook(hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]]) -> Ingredient:  #468 (line in Coconut source)
    """
    consoleTestReporterWithHook :: ([TestName] -> Result -> IO Result) -> Ingredient
    -- consoleTestReporter, with something that can change the results before
    --  they're printed, given the test's name and those of its groups, from
    --  the inside out
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of(TestReporter)(consoleTestReporterOptions, lambda options, tree: Just(_coconut_partial(_report, hook, options, tree)))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consoleTestReporterWithHook)  #468 (line in Coconut source)


@do  #478 (line in Coconut source)
async def _report(  #479 (line in Coconut source)
    hook: _coconut.typing.Callable[[_coconut.typing.Sequence[TestName], Result], IO[Result]], options: OptionSet, tree: TestTree, statuses: StatusMap  #480 (line in Coconut source)
    ) -> IO[_coconut.typing.Callable[[Time], IO[bool]]]:  #481 (line in Coconut source)
    is_terminal = await IO(lambda: _sys.stdout.isatty() and _os.environ.get("TERM") != "dumb")  #482 (line in Coconut source)
    colors = useColor(lookupOption(UseColor, options), is_terminal and "NO_COLOR" not in _os.environ)  #483 (line in Coconut source)
    used = changeOption(AnsiTricks, lambda old: AnsiTricks(old.getAnsiTricks and is_terminal), options)  #484 (line in Coconut source)
    tricks = lookupOption(AnsiTricks, used).getAnsiTricks  #485 (line in Coconut source)

    @do  #487 (line in Coconut source)
    async def finish(time: Time) -> IO[bool]:  #488 (line in Coconut source)
        stats = await computeStatistics(statuses)  #489 (line in Coconut source)
        await when(not quiet, printStatistics(colors, stats, time))  #490 (line in Coconut source)
        return pure(stats.statFailures == 0)  #491 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(finish, None, {"Time": lambda: Time, "IO": lambda: IO, "bool": lambda: bool})  #487 (line in Coconut source)


    quiet = lookupOption(Quiet, options).isQuiet  #493 (line in Coconut source)
    if quiet:  #494 (line in Coconut source)
# (finish waits for the tests, but they'd be stopped before then)
        await computeStatistics(statuses)  #496 (line in Coconut source)
    else:  #497 (line in Coconut source)
        show_all = _printer(lookupOption(HideSuccesses, options).isHiding, tricks)  #498 (line in Coconut source)
        printing = show_all(applyHook(hook, buildTestOutput(colors, used, tree)), statuses)  #499 (line in Coconut source)
        await (  #500 (line in Coconut source)
            (finally_)((seqM)(_write("\x1b[?25l"), printing), ((seqM)(_write("\x1b[?25h"), _flush))) if tricks else printing)  #501 (line in Coconut source)
    return pure(finish)  #503 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #478 (line in Coconut source)


def _printer(hiding: bool, tricks: bool) -> _coconut.typing.Callable[[TestOutput, StatusMap], IO[T.Any]]:  #506 (line in Coconut source)
    return _console_output if not hiding else _output_hiding_successes if tricks else _stream_hiding_successes  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_printer)  #506 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def _with_pattern(tests: _coconut.typing.Sequence[TestName], pattern: Maybe[Expr], names: _coconut.typing.Sequence[TestName], result: Result) -> Result:  #510 (line in Coconut source)
    """A failure, with a pattern that selects only that test (if there are others)."""  #511 (line in Coconut source)
    _coconut_where_only_0 = _narrowed([test for test in tests if names[0] in test], names[0], names[1:])  #515 (line in Coconut source)
    _coconut_where_quoted_0 = printAwkExpr(reduce(And, [*pattern, _coconut_where_only_0])).replace("'", "'\\''")  #516 (line in Coconut source)


    if resultSuccessful(result) or len(tests) == 1:  #512 (line in Coconut source)
        return result  #512 (line in Coconut source)
    return _coconut_tail_call_of(result._replace)(  #512 (line in Coconut source)
        resultDescription="{_coconut_format_0}\nUse -p '{_coconut_format_1}' to rerun this test only.".format(_coconut_format_0=(result.resultDescription), _coconut_format_1=(_coconut_where_quoted_0)).lstrip("\n"))  #513 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_pattern)  #510 (line in Coconut source)


if TYPE_CHECKING:  #519 (line in Coconut source)
    @_coconut_tco  #519 (line in Coconut source)
    def _narrowed(tests: _coconut.typing.Sequence[TestName], name: str, groups: _coconut.typing.Sequence[TestName]) -> Expr:  #519 (line in Coconut source)
        """What selects a test, adding the groups that it's in to its name for as long as there are others."""  #519 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #519 (line in Coconut source)
else:  #519 (line in Coconut source)
    @_coconut_tco  #519 (line in Coconut source)
    @_coconut_match_params('3 tests, name, groups', {"tests": '_coconut.typing.Sequence[TestName]', "name": 'str', "groups": '_coconut.typing.Sequence[TestName]', "return": 'Expr'})  #520 (line in Coconut source)
    def _narrowed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #519 (line in Coconut source)
        """What selects a test, adding the groups that it's in to its name for as long as there are others."""  #519 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #519 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #519 (line in Coconut source)
        while True:  #519 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #519 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #519 (line in Coconut source)

            if TYPE_CHECKING:  #519 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #519 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #519 (line in Coconut source)
            if not _coconut_match_check_3:  #522 (line in Coconut source)
                if TYPE_CHECKING:  #522 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #522 (line in Coconut source)
                    name = _coconut_sentinel  #522 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs):  #522 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #522 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[1]  #522 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 1):  #522 (line in Coconut source)
                        if not _coconut_match_kwargs:  #522 (line in Coconut source)
                            _coconut_match_check_3 = True  #522 (line in Coconut source)
                if _coconut_match_check_3:  #522 (line in Coconut source)
                    name = _coconut_match_set_name_name  #522 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #522 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _narrowed:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #522 (line in Coconut source)

                    return _coconut_tail_call_of(ERE)(name)  #522 (line in Coconut source)

            if not _coconut_match_check_3:  #523 (line in Coconut source)
                if TYPE_CHECKING:  #523 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #523 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #523 (line in Coconut source)
                    name = _coconut_sentinel  #523 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs):  #523 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[1]  #523 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2]  #523 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 0):  #523 (line in Coconut source)
                        if not _coconut_match_kwargs:  #523 (line in Coconut source)
                            _coconut_match_check_3 = True  #523 (line in Coconut source)
                if _coconut_match_check_3:  #523 (line in Coconut source)
                    name = _coconut_match_set_name_name  #523 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #523 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _narrowed:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #523 (line in Coconut source)

                    return _coconut_tail_call_of(EQ)(Field(IntLit(0)), StringLit(name))  #523 (line in Coconut source)

            if not _coconut_match_check_3:  #524 (line in Coconut source)
                if TYPE_CHECKING:  #524 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #524 (line in Coconut source)
                    _coconut_match_set_name_tests = _coconut_sentinel  #524 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #524 (line in Coconut source)
                    _coconut_match_set_name_group = _coconut_sentinel  #524 (line in Coconut source)
                    _coconut_match_set_name_groups = _coconut_sentinel  #524 (line in Coconut source)
                    tests = _coconut_sentinel  #524 (line in Coconut source)
                    name = _coconut_sentinel  #524 (line in Coconut source)
                    group = _coconut_sentinel  #524 (line in Coconut source)
                    groups = _coconut_sentinel  #524 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tests" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #524 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable)):  #524 (line in Coconut source)
                        _coconut_match_set_name_tests = _coconut_match_args[0]  #524 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_args[1]  #524 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut.list(_coconut_match_args[2])  #524 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_33) >= 1:  #524 (line in Coconut source)
                            _coconut_match_set_name_group = _coconut_match_temp_33[0]  #524 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_33[1:]  #524 (line in Coconut source)
                            _coconut_match_set_name_groups = _coconut_match_temp_34  #524 (line in Coconut source)
                            if not _coconut_match_kwargs:  #524 (line in Coconut source)
                                _coconut_match_check_3 = True  #524 (line in Coconut source)
                if _coconut_match_check_3:  #524 (line in Coconut source)
                    tests = _coconut_match_set_name_tests  #524 (line in Coconut source)
                    name = _coconut_match_set_name_name  #524 (line in Coconut source)
                    group = _coconut_match_set_name_group  #524 (line in Coconut source)
                    groups = _coconut_match_set_name_groups  #524 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types))):  #524 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _narrowed:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #524 (line in Coconut source)

                    longer = "{_coconut_format_0}.{_coconut_format_1}".format(_coconut_format_0=(group), _coconut_format_1=(name))  #525 (line in Coconut source)
                    try:  #526 (line in Coconut source)
                        _coconut_tre_check_0 = _narrowed is _coconut_recursive_func_0  #526 (line in Coconut source)
                    except _coconut.NameError:  #526 (line in Coconut source)
                        _coconut_tre_check_0 = False  #526 (line in Coconut source)
                    if _coconut_tre_check_0:  #526 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0([test for test in tests if longer in test], longer, groups)  #526 (line in Coconut source)
                        continue  #526 (line in Coconut source)
                    else:  #526 (line in Coconut source)
                        return _coconut_tail_call_of(_narrowed)([test for test in tests if longer in test], longer, groups)  #526 (line in Coconut source)



#: consoleTestReporter :: Ingredient
#: -- prints the results in the terminal

            if _coconut_match_check_3 is False:  #519 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _narrowed:', _coconut_match_args)  #519 (line in Coconut source)
            return None  #519 (line in Coconut source)

    _coconut_recursive_func_0 = _narrowed  #519 (line in Coconut source)



consoleTestReporter = TestReporter(consoleTestReporterOptions, lambda options, tree: Just(_coconut_lambda_partial(_report,  #531 (line in Coconut source)
    lambda names, result: IO.__pure__(_with_pattern(  #532 (line in Coconut source)
        testsNames(options, tree), lookupOption(TestPattern, options).expr, names, result))  #533 (line in Coconut source)
    , options, tree)))  #534 (line in Coconut source)


__all__ = [  #538 (line in Coconut source)
    "Quiet",  #539 (line in Coconut source)
    "HideSuccesses",  #540 (line in Coconut source)
    "MinDurationToReport",  #541 (line in Coconut source)
    "UseColor",  #542 (line in Coconut source)
    "useColor",  #543 (line in Coconut source)
    "AnsiTricks",  #544 (line in Coconut source)
    "withConsoleFormat",  #545 (line in Coconut source)
    "TestOutput",  #546 (line in Coconut source)
    "applyHook",  #547 (line in Coconut source)
    "buildTestOutput",  #548 (line in Coconut source)
    "foldTestOutput",  #549 (line in Coconut source)
    "Statistics",  #550 (line in Coconut source)
    "computeStatistics",  #551 (line in Coconut source)
    "printStatistics",  #552 (line in Coconut source)
    "printStatisticsNoTime",  #553 (line in Coconut source)
    "consoleTestReporterOptions",  #554 (line in Coconut source)
    "consoleTestReporterWithHook",  #555 (line in Coconut source)
    "consoleTestReporter"]  #556 (line in Coconut source)
