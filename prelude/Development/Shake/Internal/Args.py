#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc7a056e5

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/Args.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Args: build programs' command lines.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.classes import seqM  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.enum import fromEnum  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import either  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Exception import SomeException  #22 (line in Coconut source)
from prelude.Control.Exception import catch  #22 (line in Coconut source)
from prelude.Control.Exception import throwIO  #22 (line in Coconut source)
from prelude.Control.Exception import try_  #22 (line in Coconut source)
from prelude.Control.Monad import when  #23 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #24 (line in Coconut source)
from prelude.Development.Shake.Database import shake  #25 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #26 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import action  #26 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import withoutActions  #26 (line in Coconut source)
from prelude.Development.Shake.Internal.History import actionShareList  #27 (line in Coconut source)
from prelude.Development.Shake.Internal.History import actionShareRemove  #27 (line in Coconut source)
from prelude.Development.Shake.Internal.History import actionShareSanity  #27 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Change  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeDigest  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtime  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtimeAndDigest  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtimeAndDigestInput  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtimeOrDigest  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Diagnostic  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Error  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Info  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import LintBasic  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildLater  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildNormal  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildNow  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Silent  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbose  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbosity  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Warn  #32 (line in Coconut source)
from prelude.Development.Shake.Internal.Progress import progressDisplay  #52 (line in Coconut source)
from prelude.Development.Shake.Internal.Progress import progressTitlebar  #52 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import want  #53 (line in Coconut source)
from prelude.Development.Shake.Internal.Run import getHelpSuffix  #54 (line in Coconut source)
from prelude.Development.Shake.Internal.Run import getTargets  #54 (line in Coconut source)
from prelude.System.Console.ANSI import Blue  #55 (line in Coconut source)
from prelude.System.Console.ANSI import Color  #55 (line in Coconut source)
from prelude.System.Console.ANSI import Foreground  #55 (line in Coconut source)
from prelude.System.Console.ANSI import Green  #55 (line in Coconut source)
from prelude.System.Console.ANSI import Red  #55 (line in Coconut source)
from prelude.System.Console.ANSI import Reset  #55 (line in Coconut source)
from prelude.System.Console.ANSI import SetColor  #55 (line in Coconut source)
from prelude.System.Console.ANSI import Vivid  #55 (line in Coconut source)
from prelude.System.Console.ANSI import Yellow  #55 (line in Coconut source)
from prelude.System.Console.ANSI import setSGRCode  #55 (line in Coconut source)
from prelude.System.Console.GetOpt import ArgDescr  #67 (line in Coconut source)
from prelude.System.Console.GetOpt import NoArg  #67 (line in Coconut source)
from prelude.System.Console.GetOpt import OptArg  #67 (line in Coconut source)
from prelude.System.Console.GetOpt import Option  #67 (line in Coconut source)
from prelude.System.Console.GetOpt import Permute  #67 (line in Coconut source)
from prelude.System.Console.GetOpt import ReqArg  #67 (line in Coconut source)
from prelude.System.Console.GetOpt import getOpt  #67 (line in Coconut source)
from prelude.System.Directory import withCurrentDirectory  #76 (line in Coconut source)
from prelude.System.Environment import getArgs  #77 (line in Coconut source)
from prelude.System.Environment import getProgName  #77 (line in Coconut source)
from prelude.System.Exit import exitFailure  #78 (line in Coconut source)
from prelude.System.Time.Extra import duration  #79 (line in Coconut source)
from prelude.System.Time.Extra import showDuration  #79 (line in Coconut source)
from prelude.System.Time.Extra import sleep  #79 (line in Coconut source)


# What a flag does. Some change the options, and some are for shakeArgs itself:


if TYPE_CHECKING:  #85 (line in Coconut source)
    _Change = _coconut.TypeAliasType("_Change", '_coconut.typing.Callable[[ShakeOptions], ShakeOptions]')  # type: _coconut.typing.TypeAlias  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    _Change = _coconut_type_alias('_Change', '_coconut.typing.Callable[[ShakeOptions], ShakeOptions]', _coconut.globals())  #85 (line in Coconut source)



class _Extras(_coconut.typing.NamedTuple("_Extras", [("directory", 'Maybe[str]'), ("print_directory", 'bool'), ("help", 'bool'), ("version", 'bool'), ("sleep", 'bool'), ("time", 'bool'), ("exception", 'bool'), ("build", 'bool'), ("list", 'bool'), ("sanity", 'bool'), ("remove", 'T.Tuple[str, ...]')])):  #88 (line in Coconut source)
    """What to do that ShakeOptions doesn't say."""  #101 (line in Coconut source)


    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('directory', 'print_directory', 'help', 'version', 'sleep', 'time', 'exception', 'build', 'list', 'sanity', 'remove')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        directory: Maybe[str]  #88 (line in Coconut source)
        print_directory: bool  #88 (line in Coconut source)
        help: bool  #88 (line in Coconut source)
        version: bool  #88 (line in Coconut source)
        sleep: bool  #88 (line in Coconut source)
        time: bool  #88 (line in Coconut source)
        exception: bool  #88 (line in Coconut source)
        build: bool  #88 (line in Coconut source)
        list: bool  #88 (line in Coconut source)
        sanity: bool  #88 (line in Coconut source)
        remove: T.Tuple[str, ...]  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (directory, print_directory, help, version, sleep, time, exception, build, list, sanity, remove,) = _coconut.data_field_getters(11)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    def __new__(cls,  #88 (line in Coconut source)
        directory: Maybe[str]=nothing,  #89 (line in Coconut source)
        print_directory: bool=False,  #90 (line in Coconut source)
        help: bool=False,  #91 (line in Coconut source)
        version: bool=False,  #92 (line in Coconut source)
        sleep: bool=False,  #93 (line in Coconut source)
        time: bool=True,  #94 (line in Coconut source)
        exception: bool=False,  #95 (line in Coconut source)
        build: bool=True,  #96 (line in Coconut source)
        list: bool=False,  #97 (line in Coconut source)
        sanity: bool=False,  #98 (line in Coconut source)
        remove: T.Tuple[str, ...]=()):  #99 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (directory, print_directory, help, version, sleep, time, exception, build, list, sanity, remove))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #88 (line in Coconut source)
        _field_defaults = {"directory": __new__.__defaults__[0], "print_directory": __new__.__defaults__[1], "help": __new__.__defaults__[2], "version": __new__.__defaults__[3], "sleep": __new__.__defaults__[4], "time": __new__.__defaults__[5], "exception": __new__.__defaults__[6], "build": __new__.__defaults__[7], "list": __new__.__defaults__[8], "sanity": __new__.__defaults__[9], "remove": __new__.__defaults__[10]}  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('directory', 'print_directory', 'help', 'version', 'sleep', 'time', 'exception', 'build', 'list', 'sanity', 'remove'))  #88 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def _flag(  #104 (line in Coconut source)
    short: str,  #105 (line in Coconut source)
    long: _coconut.typing.Sequence[str],  #106 (line in Coconut source)
    value: _coconut_typevar_A_0,  #107 (line in Coconut source)
    description: str  #108 (line in Coconut source)
    ) -> Option[Either[str, _coconut_typevar_A_0]]:  #109 (line in Coconut source)
    return _coconut_tail_call_of(Option)(short, long, NoArg(Right(value)), description)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flag)  #104 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def _required(  #113 (line in Coconut source)
    short: str,  #114 (line in Coconut source)
    long: _coconut.typing.Sequence[str],  #115 (line in Coconut source)
    name: str,  #116 (line in Coconut source)
    func: _coconut.typing.Callable[[str], _coconut_typevar_A_1],  #117 (line in Coconut source)
    description: str  #118 (line in Coconut source)
    ) -> Option[Either[str, _coconut_typevar_A_1]]:  #119 (line in Coconut source)
    return _coconut_tail_call_of(Option)(short, long, ReqArg(_coconut_base_compose(func, (Right, 0, False)), name), description)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_required)  #113 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def _optional(  #123 (line in Coconut source)
    short: str,  #124 (line in Coconut source)
    long: _coconut.typing.Sequence[str],  #125 (line in Coconut source)
    name: str,  #126 (line in Coconut source)
    func: _coconut.typing.Callable[[Maybe[str]], _coconut_typevar_A_2],  #127 (line in Coconut source)
    description: str  #128 (line in Coconut source)
    ) -> Option[Either[str, _coconut_typevar_A_2]]:  #129 (line in Coconut source)
    return _coconut_tail_call_of(Option)(short, long, OptArg(_coconut_base_compose(func, (Right, 0, False)), name), description)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional)  #123 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def _number(least: int, flag: str, func: _coconut.typing.Callable[[int], _coconut_typevar_A_3], text: str) -> Either[str, _coconut_typevar_A_3]:  #133 (line in Coconut source)
    if text.isdecimal() and int(text) >= least:  #135 (line in Coconut source)
        return _coconut_tail_call_of(Right)(func(int(text)))  #135 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"the `--{flag}' option requires a number, {least} or above")  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #133 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def _optional_number(  #140 (line in Coconut source)
    short: str,  #141 (line in Coconut source)
    long: _coconut.typing.Sequence[str],  #142 (line in Coconut source)
    least: int,  #143 (line in Coconut source)
    default: int,  #144 (line in Coconut source)
    func: _coconut.typing.Callable[[int], _coconut_typevar_A_4],  #145 (line in Coconut source)
    description: str  #146 (line in Coconut source)
    ) -> Option[Either[str, _coconut_typevar_A_4]]:  #147 (line in Coconut source)
    return _coconut_tail_call_of(Option)(  #148 (line in Coconut source)
        short,  #149 (line in Coconut source)
        long,  #150 (line in Coconut source)
        OptArg(_coconut_partial(maybe, Right(func(default)), _coconut_partial(_number, least, long[0], func)), "N"),  #151 (line in Coconut source)
        description)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional_number)  #140 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def _abbreviate(text: str) -> Either[str, _Change]:  #156 (line in Coconut source)
    _coconut_where_full_0, _coconut_where_equals_0, _coconut_where_short_0 = text.partition("=")  #161 (line in Coconut source)


    if _coconut_where_equals_0:  #158 (line in Coconut source)
        return _coconut_tail_call_of(Right)(lambda opts: opts._replace(shakeAbbreviations=(*opts.shakeAbbreviations, (_coconut_where_full_0, _coconut_where_short_0))))  #158 (line in Coconut source)
    return _coconut_tail_call_of(Left)("the `--abbrev' option requires an = in the argument")  #159 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abbreviate)  #156 (line in Coconut source)


_verbosities: T.Tuple[Verbosity, ...] = (  #164 (line in Coconut source)
    Silent(), Error(), Warn(), Info(), Verbose(), Diagnostic())  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #164 (line in Coconut source)
    _coconut.globals())  #165 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _louder(by: int, opts: ShakeOptions) -> ShakeOptions:  #169 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(  #170 (line in Coconut source)
        shakeVerbosity=_verbosities[  #171 (line in Coconut source)
            max(0, min(len(_verbosities) - 1, fromEnum(opts.shakeVerbosity) + by))])  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_louder)  #169 (line in Coconut source)


def _debug(path: Maybe[str]) -> _Change:  #177 (line in Coconut source)
    return lambda opts: opts._replace(  #177 (line in Coconut source)
        shakeVerbosity=Diagnostic(),  #178 (line in Coconut source)
        shakeOutput=maybe(  #179 (line in Coconut source)
            opts.shakeOutput, lambda file: _coconut_partial(_debug_output, opts.shakeOutput, file), path))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_debug)  #177 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _debug_output(  #185 (line in Coconut source)
    output: _coconut.typing.Callable[[Verbosity, str], IO[Unit]],  #186 (line in Coconut source)
    path: str,  #187 (line in Coconut source)
    level: Verbosity,  #188 (line in Coconut source)
    msg: str  #189 (line in Coconut source)
    ) -> IO[Unit]:  #190 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(when(level != Diagnostic(), output(level, msg)), IO(  #191 (line in Coconut source)
        lambda: _append(path, msg + "\n")))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_debug_output)  #185 (line in Coconut source)


def _append(path: str, text: str) -> (_coconut.typing.Tuple[()]):  #196 (line in Coconut source)
    with open(path, "a") as file:  #197 (line in Coconut source)
        file.write(text)  #198 (line in Coconut source)
    return ()  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_append)  #196 (line in Coconut source)


def _rebuild(what: T.Any) -> (_coconut.typing.Callable[[Maybe[str]], _Change]):  #202 (line in Coconut source)
    return lambda pattern: lambda opts: opts._replace(  #203 (line in Coconut source)
        shakeRebuild=(*opts.shakeRebuild, (what, fromMaybe("**", pattern))))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuild)  #202 (line in Coconut source)


def _changes(by: Change) -> _Change:  #208 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", shakeChange=by)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changes)  #208 (line in Coconut source)


if TYPE_CHECKING:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def _hashed(by: Change) -> Change:  #211 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ChangeModtime, 'ChangeModtime', 0)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ChangeModtimeAndDigestInput, 'ChangeModtimeAndDigestInput', 0)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ChangeModtime, _coconut.typing.cast(ChangeModtime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #214 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(ChangeModtimeAndDigestInput, _coconut.typing.cast(ChangeModtimeAndDigestInput, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #214 (line in Coconut source)
        if (_coconut.is_instance(by, _coconut_case_instance_0) or _coconut.is_instance(by, _coconut_case_instance_1)):  #214 (line in Coconut source)
            return ChangeModtimeAndDigest()  #214 (line in Coconut source)
        return by  #215 (line in Coconut source)


else:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    @_coconut_match_params('0 by', {"by": 'Change', "return": 'Change'})  # (what's shared is found by what's in it)  #212 (line in Coconut source)
    def _hashed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        if not _coconut_match_check_0:  #214 (line in Coconut source)
            if _coconut_match_args_len == 1:  #214 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_0 = True  #214 (line in Coconut source)
            if _coconut_match_check_0:  #214 (line in Coconut source)
                _coconut_match_check_0 = False  #214 (line in Coconut source)
                if not _coconut_match_check_0:  #214 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ChangeModtime):  #214 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ChangeModtime, 'ChangeModtime', 0)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #214 (line in Coconut source)
                            _coconut_match_check_0 = True  #214 (line in Coconut source)

                if not _coconut_match_check_0:  #214 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0  #214 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, ChangeModtimeAndDigestInput):  #214 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ChangeModtimeAndDigestInput, 'ChangeModtimeAndDigestInput', 0)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #214 (line in Coconut source)
                            _coconut_match_check_0 = True  #214 (line in Coconut source)


            if _coconut_match_check_0:  #214 (line in Coconut source)

                return _coconut_tail_call_of(ChangeModtimeAndDigest)()  #214 (line in Coconut source)

        if not _coconut_match_check_0:  #215 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("by" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("by")  #215 (line in Coconut source)
                _coconut_match_set_name_by = _coconut_match_temp_4  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_0 = True  #215 (line in Coconut source)
            if _coconut_match_check_0:  #215 (line in Coconut source)
                by = _coconut_match_set_name_by  #215 (line in Coconut source)

                return by  #215 (line in Coconut source)



        if _coconut_match_check_0 is False:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hashed:', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)




@_coconut_tco  #218 (line in Coconut source)
def _share(path: Maybe[str], opts: ShakeOptions) -> ShakeOptions:  #218 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(  #219 (line in Coconut source)
        shakeShare=Just(fromMaybe("", path)), shakeChange=_hashed(opts.shakeChange))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_share)  #218 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _ensure_share(opts: ShakeOptions) -> ShakeOptions:  #224 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(shakeShare=Just(fromMaybe(".", opts.shakeShare)))  #225 (line in Coconut source)


#: shakeOptDescrs :: [OptDescr (Either String (ShakeOptions -> ShakeOptions))]
#: -- the flags that change options, for a program that parses its command line
#: --  by itself
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ensure_share)  #224 (line in Coconut source)


shakeOptDescrs: T.List[Option[Either[str, _Change]]] = [  #231 (line in Coconut source)
    Option(  #232 (line in Coconut source)
        "a",  #233 (line in Coconut source)
        ["abbrev",],  #234 (line in Coconut source)
        ReqArg(_abbreviate, "FULL=SHORT"),  #235 (line in Coconut source)
        "Use abbreviation in status messages."),  #236 (line in Coconut source)
    _flag(  #238 (line in Coconut source)
        "",  #239 (line in Coconut source)
        ["allow-redefine-rules",],  #240 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeAllowRedefineRules=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeAllowRedefineRules=True)),  #241 (line in Coconut source)
        "Allow redefining built-in rules"),  #242 (line in Coconut source)
    _flag(  #244 (line in Coconut source)
        "",  #245 (line in Coconut source)
        ["no-allow-redefine-rules",],  #246 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeAllowRedefineRules=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeAllowRedefineRules=False)),  #247 (line in Coconut source)
        "Forbid redefining built-in rules (default)"),  #248 (line in Coconut source)
    _flag("", ["color", "colour"], ((lambda _coconut_obj: _coconut_obj._replace(shakeColor=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeColor=True)), "Colorize the output."),  #250 (line in Coconut source)
    _flag(  #251 (line in Coconut source)
        "",  #252 (line in Coconut source)
        ["no-color", "no-colour"],  #253 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeColor=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeColor=False)),  #254 (line in Coconut source)
        "Don't colorize the output."),  #255 (line in Coconut source)
    _optional("d", ["debug",], "FILE", _debug, "Print lots of debugging information."),  #257 (line in Coconut source)
    _flag("", ["digest",], _changes(ChangeDigest()), "Files change when digest changes."),  #258 (line in Coconut source)
    _flag(  #259 (line in Coconut source)
        "",  #260 (line in Coconut source)
        ["digest-and",],  #261 (line in Coconut source)
        _changes(ChangeModtimeAndDigest()),  #262 (line in Coconut source)
        "Files change when modtime and digest change."),  #263 (line in Coconut source)
    _flag(  #265 (line in Coconut source)
        "",  #266 (line in Coconut source)
        ["digest-and-input",],  #267 (line in Coconut source)
        _changes(ChangeModtimeAndDigestInput()),  #268 (line in Coconut source)
        "Files change on modtime (and digest for inputs)."),  #269 (line in Coconut source)
    _flag(  #271 (line in Coconut source)
        "",  #272 (line in Coconut source)
        ["digest-or",],  #273 (line in Coconut source)
        _changes(ChangeModtimeOrDigest()),  #274 (line in Coconut source)
        "Files change when modtime or digest change."),  #275 (line in Coconut source)
    _flag(  #277 (line in Coconut source)
        "",  #278 (line in Coconut source)
        ["digest-not",],  #279 (line in Coconut source)
        _changes(ChangeModtime()),  #280 (line in Coconut source)
        "Files change when modtime changes."),  #281 (line in Coconut source)
    _optional_number(  #283 (line in Coconut source)
        "j",  #284 (line in Coconut source)
        ["jobs",],  #285 (line in Coconut source)
        0,  #286 (line in Coconut source)
        0,  #287 (line in Coconut source)
        lambda n: _coconut.operator.methodcaller("_replace", shakeThreads=n),  #288 (line in Coconut source)
        "Allow N jobs/threads at once [default CPUs]."),  #289 (line in Coconut source)
    _flag(  #291 (line in Coconut source)
        "k",  #292 (line in Coconut source)
        ["keep-going",],  #293 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeStaunch=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeStaunch=True)),  #294 (line in Coconut source)
        "Keep going when some targets can't be made."),  #295 (line in Coconut source)
    _flag(  #297 (line in Coconut source)
        "l",  #298 (line in Coconut source)
        ["lint",],  #299 (line in Coconut source)
        _coconut.operator.methodcaller("_replace", shakeLint=Just(LintBasic())),  #300 (line in Coconut source)
        "Perform limited validation after the run."),  #301 (line in Coconut source)
    _required(  #303 (line in Coconut source)
        "",  #304 (line in Coconut source)
        ["lint-watch",],  #305 (line in Coconut source)
        "PATTERN",  #306 (line in Coconut source)
        lambda x: lambda opts: opts._replace(shakeLintWatch=(*opts.shakeLintWatch, x)),  #307 (line in Coconut source)
        "Error if any of the patterns are created (expensive)."),  #308 (line in Coconut source)
    _required(  #310 (line in Coconut source)
        "",  #311 (line in Coconut source)
        ["lint-ignore",],  #312 (line in Coconut source)
        "PATTERN",  #313 (line in Coconut source)
        lambda x: lambda opts: opts._replace(shakeLintIgnore=(*opts.shakeLintIgnore, x)),  #314 (line in Coconut source)
        "Ignore any lint errors in these patterns."),  #315 (line in Coconut source)
    _flag("", ["no-lint",], _coconut.operator.methodcaller("_replace", shakeLint=nothing), "Turn off --lint."),  #317 (line in Coconut source)
    _optional(  #318 (line in Coconut source)
        "",  #319 (line in Coconut source)
        ["live",],  #320 (line in Coconut source)
        "FILE",  #321 (line in Coconut source)
        lambda x: lambda opts: opts._replace(  #322 (line in Coconut source)
            shakeLiveFiles=(*opts.shakeLiveFiles, fromMaybe("live.txt", x))),  #323 (line in Coconut source)
        "List the files that are live [to live.txt]."),  #325 (line in Coconut source)
    _required(  #327 (line in Coconut source)
        "m",  #328 (line in Coconut source)
        ["metadata",],  #329 (line in Coconut source)
        "PREFIX",  #330 (line in Coconut source)
        lambda x: _coconut.operator.methodcaller("_replace", shakeFiles=x),  #331 (line in Coconut source)
        "Prefix for storing metadata files."),  #332 (line in Coconut source)
    _flag(  #334 (line in Coconut source)
        "",  #335 (line in Coconut source)
        ["skip-commands",],  #336 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeRunCommands=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeRunCommands=False)),  #337 (line in Coconut source)
        "Try and avoid running external programs."),  #338 (line in Coconut source)
    _optional(  #340 (line in Coconut source)
        "B",  #341 (line in Coconut source)
        ["rebuild",],  #342 (line in Coconut source)
        "PATTERN",  #343 (line in Coconut source)
        _rebuild(RebuildNow()),  #344 (line in Coconut source)
        "If required, these files will rebuild even if nothing has changed."),  #345 (line in Coconut source)
    _optional(  #347 (line in Coconut source)
        "",  #348 (line in Coconut source)
        ["no-rebuild",],  #349 (line in Coconut source)
        "PATTERN",  #350 (line in Coconut source)
        _rebuild(RebuildNormal()),  #351 (line in Coconut source)
        "If required, these files will rebuild only if things have changed (default)."),  #352 (line in Coconut source)
    _optional(  #354 (line in Coconut source)
        "",  #355 (line in Coconut source)
        ["skip",],  #356 (line in Coconut source)
        "PATTERN",  #357 (line in Coconut source)
        _rebuild(RebuildLater()),  #358 (line in Coconut source)
        "Don't rebuild matching files this run."),  #359 (line in Coconut source)
    _optional(  #361 (line in Coconut source)
        "r",  #362 (line in Coconut source)
        ["report", "profile"],  #363 (line in Coconut source)
        "FILE",  #364 (line in Coconut source)
        lambda x: lambda opts: opts._replace(  #365 (line in Coconut source)
            shakeReport=(*opts.shakeReport, fromMaybe("report.json", x))),  #366 (line in Coconut source)
        "Write out profiling information [to report.json]."),  #368 (line in Coconut source)
    _flag("", ["no-reports",], _coconut.operator.methodcaller("_replace", shakeReport=()), "Turn off --report."),  #370 (line in Coconut source)
    _required(  #371 (line in Coconut source)
        "",  #372 (line in Coconut source)
        ["rule-version",],  #373 (line in Coconut source)
        "VERSION",  #374 (line in Coconut source)
        lambda x: _coconut.operator.methodcaller("_replace", shakeVersion=x),  #375 (line in Coconut source)
        "Version of the build rules."),  #376 (line in Coconut source)
    _flag(  #378 (line in Coconut source)
        "",  #379 (line in Coconut source)
        ["no-rule-version",],  #380 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeVersionIgnore=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeVersionIgnore=True)),  #381 (line in Coconut source)
        "Ignore the build rules version."),  #382 (line in Coconut source)
    _optional("", ["share",], "DIRECTORY", lambda x: _coconut_partial(_share, x), "Shared cache location."),  #384 (line in Coconut source)
    _flag(  #385 (line in Coconut source)
        "", ["share-copy",], ((lambda _coconut_obj: _coconut_obj._replace(shakeSymlink=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeSymlink=False)), "Copy files into the cache."),  #386 (line in Coconut source)
    _flag(  #388 (line in Coconut source)
        "",  #389 (line in Coconut source)
        ["share-symlink",],  #390 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeSymlink=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeSymlink=True)),  #391 (line in Coconut source)
        "Symlink files into the cache."),  #392 (line in Coconut source)
    _flag("s", ["silent",], _coconut.operator.methodcaller("_replace", shakeVerbosity=Silent()), "Don't print anything."),  #394 (line in Coconut source)
    _flag(  #395 (line in Coconut source)
        "S", ["no-keep-going", "stop"], ((lambda _coconut_obj: _coconut_obj._replace(shakeStaunch=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeStaunch=False)), "Turns off -k."),  #396 (line in Coconut source)
    _optional_number(  #398 (line in Coconut source)
        "p",  #399 (line in Coconut source)
        ["progress",],  #400 (line in Coconut source)
        1,  #401 (line in Coconut source)
        5,  #402 (line in Coconut source)
        lambda n: _coconut.operator.methodcaller("_replace", shakeProgress=_coconut_partial(progressDisplay, n, progressTitlebar)),  #403 (line in Coconut source)
        "Show progress messages [every N secs, default 5]."),  #404 (line in Coconut source)
    _flag(  #406 (line in Coconut source)
        "",  #407 (line in Coconut source)
        ["no-progress",],  #408 (line in Coconut source)
        _coconut.operator.methodcaller("_replace", shakeProgress=(lambda _: pure(()))),  #409 (line in Coconut source)
        "Don't show progress messages."),  #410 (line in Coconut source)
    _flag("q", ["quiet",], _coconut_partial(_louder, -1), "Print less (pass repeatedly for even less)."),  #412 (line in Coconut source)
    _flag("", ["timings",], ((lambda _coconut_obj: _coconut_obj._replace(shakeTimings=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeTimings=True)), "Print phase timings."),  #413 (line in Coconut source)
    _flag(  #414 (line in Coconut source)
        "V",  #415 (line in Coconut source)
        ["verbose", "trace"],  #416 (line in Coconut source)
        _coconut_partial(_louder, 1),  #417 (line in Coconut source)
        "Print more (pass repeatedly for even more).")]  #418 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #231 (line in Coconut source)


_extra_descrs: T.List[Option[Either[str, _coconut.typing.Callable[[_Extras], _Extras]]]] = [  #423 (line in Coconut source)
    _flag("", ["no-build",], ((lambda _coconut_obj: _coconut_obj._replace(build=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", build=False)), "Don't build anything."),  #424 (line in Coconut source)
    _required(  #425 (line in Coconut source)
        "C",  #426 (line in Coconut source)
        ["directory",],  #427 (line in Coconut source)
        "DIRECTORY",  #428 (line in Coconut source)
        lambda x: _coconut.operator.methodcaller("_replace", directory=Just(x)),  #429 (line in Coconut source)
        "Change to DIRECTORY before doing anything."),  #430 (line in Coconut source)
    _flag("", ["exception",], ((lambda _coconut_obj: _coconut_obj._replace(exception=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", exception=True)), "Throw exceptions directly."),  #432 (line in Coconut source)
    _flag("h", ["help",], ((lambda _coconut_obj: _coconut_obj._replace(help=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", help=True)), "Print this message and exit."),  #433 (line in Coconut source)
    _flag(  #434 (line in Coconut source)
        "v", ["version",], ((lambda _coconut_obj: _coconut_obj._replace(version=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", version=True)), "Print the version number and exit."),  #435 (line in Coconut source)
    _flag("", ["sleep",], ((lambda _coconut_obj: _coconut_obj._replace(sleep=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", sleep=True)), "Sleep for a second before building."),  #437 (line in Coconut source)
    _flag("", ["no-time",], ((lambda _coconut_obj: _coconut_obj._replace(time=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", time=False)), "Don't print build time."),  #438 (line in Coconut source)
    _flag(  #439 (line in Coconut source)
        "w",  #440 (line in Coconut source)
        ["print-directory",],  #441 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(print_directory=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", print_directory=True)),  #442 (line in Coconut source)
        "Print the current directory."),  #443 (line in Coconut source)
    _flag(  #445 (line in Coconut source)
        "",  #446 (line in Coconut source)
        ["no-print-directory",],  #447 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(print_directory=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", print_directory=False)),  #448 (line in Coconut source)
        "Turn off -w, even if it was turned on implicitly."),  #449 (line in Coconut source)
    _flag("", ["share-list",], ((lambda _coconut_obj: _coconut_obj._replace(list=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", list=True)), "List the shared cache files."),  #451 (line in Coconut source)
    _flag(  #452 (line in Coconut source)
        "",  #453 (line in Coconut source)
        ["share-sanity",],  #454 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(sanity=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", sanity=True)),  #455 (line in Coconut source)
        "Sanity check the shared cache files."),  #456 (line in Coconut source)
    _optional(  #458 (line in Coconut source)
        "",  #459 (line in Coconut source)
        ["share-remove",],  #460 (line in Coconut source)
        "SUBSTRING",  #461 (line in Coconut source)
        lambda x: lambda extras: extras._replace(remove=(*extras.remove, fromMaybe("", x))),  #462 (line in Coconut source)
        "Remove the shared cache keys.")]  #463 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #423 (line in Coconut source)


# Working with flags:


if TYPE_CHECKING:  #471 (line in Coconut source)
    @_coconut_tco  #471 (line in Coconut source)
    def _map_arg(func: _coconut.typing.Callable[[T.Any], T.Any], arg: ArgDescr[T.Any]) -> ArgDescr[T.Any]:  #471 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #471 (line in Coconut source)
            if _coconut.isinstance(arg, _coconut.unhandled_data_type(NoArg, 1)[0] or NoArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(ReqArg, 2)[0] or ReqArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(OptArg, 2)[0] or OptArg):  #471 (line in Coconut source)
                pass  #471 (line in Coconut source)
            else:  #471 (line in Coconut source)
                _coconut.match_must_be_total(arg)  #471 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, NoArg, 'NoArg', 1)  # type: _coconut_matched_fields  #473 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ReqArg, 'ReqArg', 2)  # type: _coconut_matched_fields  #474 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, OptArg, 'OptArg', 2)  # type: _coconut_matched_fields  #475 (line in Coconut source)
        if _coconut.isinstance(arg, NoArg):  #473 (line in Coconut source)
            value = _coconut.fields_of(NoArg)(arg)[0]  #473 (line in Coconut source)
            return NoArg(func(value))  #473 (line in Coconut source)
        if _coconut.isinstance(arg, ReqArg):  #474 (line in Coconut source)
            _coconut_case_get_0 = _coconut.fields_of(ReqArg)(arg)[0]  #474 (line in Coconut source)
            _coconut_case_name_0 = _coconut.fields_of(ReqArg)(arg)[1]  #474 (line in Coconut source)
            return ReqArg(_coconut_base_compose(_coconut_case_get_0, (func, 0, False)), _coconut_case_name_0)  #474 (line in Coconut source)
        if _coconut.isinstance(arg, OptArg):  #475 (line in Coconut source)
            _coconut_case_get_1 = _coconut.fields_of(OptArg)(arg)[0]  #475 (line in Coconut source)
            _coconut_case_name_1 = _coconut.fields_of(OptArg)(arg)[1]  #475 (line in Coconut source)
            return OptArg(_coconut_base_compose(_coconut_case_get_1, (func, 0, False)), _coconut_case_name_1)  #475 (line in Coconut source)


        raise _coconut.NotImplementedError  #471 (line in Coconut source)
else:  #471 (line in Coconut source)
    @_coconut_tco  #471 (line in Coconut source)
    @_coconut_match_params('2 func, arg', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "arg": 'ArgDescr[T.Any]', "return": 'ArgDescr[T.Any]'})  #472 (line in Coconut source)
    def _map_arg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #471 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #471 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #471 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #471 (line in Coconut source)
        if not _coconut_match_check_1:  #473 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #473 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #473 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #473 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, NoArg):  #473 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, NoArg, 'NoArg', 1)  # type: _coconut_matched_fields  #473 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #473 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_6[0]  #473 (line in Coconut source)
                        if not _coconut_match_kwargs:  #473 (line in Coconut source)
                            _coconut_match_check_1 = True  #473 (line in Coconut source)
            if _coconut_match_check_1:  #473 (line in Coconut source)
                func = _coconut_match_set_name_func  #473 (line in Coconut source)
                value = _coconut_match_set_name_value  #473 (line in Coconut source)

                return _coconut_tail_call_of(NoArg)(func(value))  #473 (line in Coconut source)

        if not _coconut_match_check_1:  #474 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #474 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #474 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #474 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, ReqArg):  #474 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, ReqArg, 'ReqArg', 2)  # type: _coconut_matched_fields  #474 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #474 (line in Coconut source)
                        _coconut_match_set_name_get = _coconut_match_temp_8[0]  #474 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_8[1]  #474 (line in Coconut source)
                        if not _coconut_match_kwargs:  #474 (line in Coconut source)
                            _coconut_match_check_1 = True  #474 (line in Coconut source)
            if _coconut_match_check_1:  #474 (line in Coconut source)
                func = _coconut_match_set_name_func  #474 (line in Coconut source)
                get = _coconut_match_set_name_get  #474 (line in Coconut source)
                name = _coconut_match_set_name_name  #474 (line in Coconut source)

                return _coconut_tail_call_of(ReqArg)(_coconut_base_compose(get, (func, 0, False)), name)  #474 (line in Coconut source)

        if not _coconut_match_check_1:  #475 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #475 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #475 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #475 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, OptArg):  #475 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, OptArg, 'OptArg', 2)  # type: _coconut_matched_fields  #475 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #475 (line in Coconut source)
                        _coconut_match_set_name_get = _coconut_match_temp_10[0]  #475 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_10[1]  #475 (line in Coconut source)
                        if not _coconut_match_kwargs:  #475 (line in Coconut source)
                            _coconut_match_check_1 = True  #475 (line in Coconut source)
            if _coconut_match_check_1:  #475 (line in Coconut source)
                func = _coconut_match_set_name_func  #475 (line in Coconut source)
                get = _coconut_match_set_name_get  #475 (line in Coconut source)
                name = _coconut_match_set_name_name  #475 (line in Coconut source)

                return _coconut_tail_call_of(OptArg)(_coconut_base_compose(get, (func, 0, False)), name)  #475 (line in Coconut source)



        if _coconut_match_check_1 is False:  #471 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_arg:', _coconut_match_args, _coconut_match_kwargs)  #471 (line in Coconut source)




def _tagged(tag: _coconut.typing.Callable[[T.Any], T.Any], descrs: _coconut.typing.Iterable[Option]) -> T.List[Option]:  #478 (line in Coconut source)
    """Flags whose results say where they're from."""  #479 (line in Coconut source)
    return [  #480 (line in Coconut source)
        descr._replace(  #481 (line in Coconut source)
            argDescr=_map_arg((lambda result: (fmap)(tag, result)), descr.argDescr))  #482 (line in Coconut source)
        for descr in descrs]  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tagged)  #478 (line in Coconut source)


def _without_overlap(users: _coconut.typing.Sequence[Option], descrs: _coconut.typing.Sequence[Option]) -> T.List[Option]:  #488 (line in Coconut source)
    """descrs, without the names that are in users."""  #489 (line in Coconut source)
    _coconut_where_shorts_0 = {c for descr in users for c in descr.short}  #497 (line in Coconut source)
    _coconut_where_longs_0 = {name for descr in users for name in descr.long}  #498 (line in Coconut source)


    return [  #490 (line in Coconut source)
        descr._replace(short=short, long=long) for descr in descrs  #491 (line in Coconut source)
        for short, long in [(  #492 (line in Coconut source)
            "".join((c for c in descr.short if c not in _coconut_where_shorts_0)), [name for name in descr.long if name not in _coconut_where_longs_0]),]  #493 (line in Coconut source)
        if short or long]  #495 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_overlap)  #488 (line in Coconut source)


if TYPE_CHECKING:  #501 (line in Coconut source)
    def _names(short: str, long: _coconut.typing.Sequence[str], arg: ArgDescr[T.Any]) -> T.List[str]:  #501 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #501 (line in Coconut source)
            if _coconut.isinstance(arg, _coconut.unhandled_data_type(NoArg, 1)[0] or NoArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(ReqArg, 2)[0] or ReqArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(OptArg, 2)[0] or OptArg):  #501 (line in Coconut source)
                pass  #501 (line in Coconut source)
            else:  #501 (line in Coconut source)
                _coconut.match_must_be_total(arg)  #501 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, NoArg, 'NoArg', 1)  # type: _coconut_matched_fields  #503 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ReqArg, 'ReqArg', 2)  # type: _coconut_matched_fields  #506 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, OptArg, 'OptArg', 2)  # type: _coconut_matched_fields  #509 (line in Coconut source)
        if _coconut.isinstance(arg, NoArg):  #503 (line in Coconut source)
            return [f"-{c}" for c in short] + [  #503 (line in Coconut source)
                f"--{name}" for name in long]  #504 (line in Coconut source)
        if _coconut.isinstance(arg, ReqArg):  #506 (line in Coconut source)
            _coconut_case_arg_0 = _coconut.fields_of(ReqArg)(arg)[1]  #506 (line in Coconut source)
            return [f"-{c} {_coconut_case_arg_0}" for c in short] + [  #506 (line in Coconut source)
                f"--{name}={_coconut_case_arg_0}" for name in long]  #507 (line in Coconut source)
        if _coconut.isinstance(arg, OptArg):  #509 (line in Coconut source)
            _coconut_case_arg_1 = _coconut.fields_of(OptArg)(arg)[1]  #509 (line in Coconut source)
            return [f"-{c}[{_coconut_case_arg_1}]" for c in short] + [  #509 (line in Coconut source)
                f"--{name}[={_coconut_case_arg_1}]" for name in long]  #510 (line in Coconut source)


        raise _coconut.NotImplementedError  #501 (line in Coconut source)
else:  #501 (line in Coconut source)
    @_coconut_match_params('3 short, long, arg', {"short": 'str', "long": '_coconut.typing.Sequence[str]', "arg": 'ArgDescr[T.Any]', "return": 'T.List[str]'})  #501 (line in Coconut source)
    def _names(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #501 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #501 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #501 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #501 (line in Coconut source)
        if not _coconut_match_check_2:  #503 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("short" not in _coconut_match_kwargs) and ("long" not in _coconut_match_kwargs):  #503 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_match_args[0]  #503 (line in Coconut source)
                _coconut_match_set_name_long = _coconut_match_args[1]  #503 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #503 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, NoArg):  #503 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, NoArg, 'NoArg', 1)  # type: _coconut_matched_fields  #503 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #503 (line in Coconut source)
                        if not _coconut_match_kwargs:  #503 (line in Coconut source)
                            _coconut_match_check_2 = True  #503 (line in Coconut source)
            if _coconut_match_check_2:  #503 (line in Coconut source)
                short = _coconut_match_set_name_short  #503 (line in Coconut source)
                long = _coconut_match_set_name_long  #503 (line in Coconut source)

                return [f"-{c}" for c in short] + [  #503 (line in Coconut source)
                    f"--{name}" for name in long]  #504 (line in Coconut source)

        if not _coconut_match_check_2:  #506 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("short" not in _coconut_match_kwargs) and ("long" not in _coconut_match_kwargs):  #506 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_match_args[0]  #506 (line in Coconut source)
                _coconut_match_set_name_long = _coconut_match_args[1]  #506 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #506 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, ReqArg):  #506 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, ReqArg, 'ReqArg', 2)  # type: _coconut_matched_fields  #506 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #506 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_14[1]  #506 (line in Coconut source)
                        if not _coconut_match_kwargs:  #506 (line in Coconut source)
                            _coconut_match_check_2 = True  #506 (line in Coconut source)
            if _coconut_match_check_2:  #506 (line in Coconut source)
                short = _coconut_match_set_name_short  #506 (line in Coconut source)
                long = _coconut_match_set_name_long  #506 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #506 (line in Coconut source)

                return [f"-{c} {arg}" for c in short] + [  #506 (line in Coconut source)
                    f"--{name}={arg}" for name in long]  #507 (line in Coconut source)

        if not _coconut_match_check_2:  #509 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("short" not in _coconut_match_kwargs) and ("long" not in _coconut_match_kwargs):  #509 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_match_args[0]  #509 (line in Coconut source)
                _coconut_match_set_name_long = _coconut_match_args[1]  #509 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #509 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, OptArg):  #509 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, OptArg, 'OptArg', 2)  # type: _coconut_matched_fields  #509 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #509 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_16[1]  #509 (line in Coconut source)
                        if not _coconut_match_kwargs:  #509 (line in Coconut source)
                            _coconut_match_check_2 = True  #509 (line in Coconut source)
            if _coconut_match_check_2:  #509 (line in Coconut source)
                short = _coconut_match_set_name_short  #509 (line in Coconut source)
                long = _coconut_match_set_name_long  #509 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #509 (line in Coconut source)

                return [f"-{c}[{arg}]" for c in short] + [  #509 (line in Coconut source)
                    f"--{name}[={arg}]" for name in long]  #510 (line in Coconut source)



        if _coconut_match_check_2 is False:  #501 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _names:', _coconut_match_args, _coconut_match_kwargs)  #501 (line in Coconut source)




def _shown_descr(descr: Option) -> T.List[str]:  #514 (line in Coconut source)
    _coconut_where_names_0 = ", ".join(_names(descr.short, descr.long, descr.argDescr))  #518 (line in Coconut source)


    return (  #515 (line in Coconut source)
        [f"  {_coconut_where_names_0:<28}{descr.description}",] if len(_coconut_where_names_0) <= 26 else [f"  {_coconut_where_names_0}", " " * 30 + descr.description])  #516 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_descr)  #514 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def _by_name(descr: Option) -> str:  #521 (line in Coconut source)
    return _coconut_tail_call_of((descr.long[0] if descr.long else descr.short  #522 (line in Coconut source)
        ).removeprefix)("no-")  #523 (line in Coconut source)


# Running:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_name)  #521 (line in Coconut source)


def _color(color: Color, text: str) -> str:  #529 (line in Coconut source)
    return setSGRCode([SetColor(Foreground(), Vivid(), color),]) + text + setSGRCode([Reset(),])  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_color)  #529 (line in Coconut source)


if TYPE_CHECKING:  #533 (line in Coconut source)
    def _message_color(level: Verbosity) -> _coconut.typing.Callable[[str], str]:  #533 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Silent, 'Silent', 0)  # type: _coconut_matched_fields  #535 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Error, 'Error', 0)  # type: _coconut_matched_fields  #536 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Warn, 'Warn', 0)  # type: _coconut_matched_fields  #537 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Silent, _coconut.typing.cast(Silent, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #535 (line in Coconut source)
        if _coconut.is_instance(level, _coconut_case_instance_2):  #535 (line in Coconut source)
            return ident  #535 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Error, _coconut.typing.cast(Error, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #536 (line in Coconut source)
        if _coconut.is_instance(level, _coconut_case_instance_3):  #536 (line in Coconut source)
            return _coconut_partial(_color, Red())  #536 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Warn, _coconut.typing.cast(Warn, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #537 (line in Coconut source)
        if _coconut.is_instance(level, _coconut_case_instance_4):  #537 (line in Coconut source)
            return _coconut_partial(_color, Yellow())  #537 (line in Coconut source)
        return _coconut_partial(_color, Blue())  #538 (line in Coconut source)


else:  #533 (line in Coconut source)
    @_coconut_match_params('1 level', {"level": 'Verbosity', "return": '_coconut.typing.Callable[[str], str]'})  #533 (line in Coconut source)
    def _message_color(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #533 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #533 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #533 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #533 (line in Coconut source)
        if not _coconut_match_check_3:  #535 (line in Coconut source)
            if _coconut_match_args_len == 1:  #535 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #535 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Silent):  #535 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Silent, 'Silent', 0)  # type: _coconut_matched_fields  #535 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #535 (line in Coconut source)
                        if not _coconut_match_kwargs:  #535 (line in Coconut source)
                            _coconut_match_check_3 = True  #535 (line in Coconut source)
            if _coconut_match_check_3:  #535 (line in Coconut source)

                return ident  #535 (line in Coconut source)

        if not _coconut_match_check_3:  #536 (line in Coconut source)
            if _coconut_match_args_len == 1:  #536 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #536 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Error):  #536 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Error, 'Error', 0)  # type: _coconut_matched_fields  #536 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #536 (line in Coconut source)
                        if not _coconut_match_kwargs:  #536 (line in Coconut source)
                            _coconut_match_check_3 = True  #536 (line in Coconut source)
            if _coconut_match_check_3:  #536 (line in Coconut source)

                return _coconut_partial(_color, Red())  #536 (line in Coconut source)

        if not _coconut_match_check_3:  #537 (line in Coconut source)
            if _coconut_match_args_len == 1:  #537 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #537 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Warn):  #537 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Warn, 'Warn', 0)  # type: _coconut_matched_fields  #537 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #537 (line in Coconut source)
                        if not _coconut_match_kwargs:  #537 (line in Coconut source)
                            _coconut_match_check_3 = True  #537 (line in Coconut source)
            if _coconut_match_check_3:  #537 (line in Coconut source)

                return _coconut_partial(_color, Yellow())  #537 (line in Coconut source)

        if not _coconut_match_check_3:  #538 (line in Coconut source)
            if _coconut_match_args_len == 1:  #538 (line in Coconut source)
                if not _coconut_match_kwargs:  #538 (line in Coconut source)
                    _coconut_match_check_3 = True  #538 (line in Coconut source)
            if _coconut_match_check_3:  #538 (line in Coconut source)

                return _coconut_partial(_color, Blue())  #538 (line in Coconut source)



        if _coconut_match_check_3 is False:  #533 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _message_color:', _coconut_match_args, _coconut_match_kwargs)  #533 (line in Coconut source)




@_coconut_tco  #541 (line in Coconut source)
def _in_color(opts: ShakeOptions) -> ShakeOptions:  #541 (line in Coconut source)
    _coconut_where_output_0 = opts.shakeOutput  #546 (line in Coconut source)


    if not opts.shakeColor:  #543 (line in Coconut source)
        return opts  #543 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(shakeOutput=(lambda level, msg: _coconut_where_output_0(level, _message_color(level)(msg))))  #544 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_color)  #541 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def shakeArgs(opts: ShakeOptions, rules: Rules[T.Any]) -> IO[Unit]:  #549 (line in Coconut source)
    """
    shakeArgs :: ShakeOptions -> Rules () -> IO ()
    -- a whole build program: its command line has what to build, if not what
    --  the rules want, and flags that change opts (--help says which)
    """  #554 (line in Coconut source)
    return _coconut_tail_call_of(shakeArgsWith)(opts, [], lambda _, targets: pure(Just(_rules_for(rules, targets))))  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeArgs)  #549 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def _rules_for(rules: Rules[T.Any], targets: _coconut.typing.Sequence[str]) -> Rules[T.Any]:  #558 (line in Coconut source)
    if targets:  #559 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(want(targets), withoutActions(rules))  #559 (line in Coconut source)
    return rules  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rules_for)  #558 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #562 (line in Coconut source)

@_coconut_tco  #562 (line in Coconut source)
def shakeArgsWith(  #562 (line in Coconut source)
    opts: ShakeOptions,  #563 (line in Coconut source)
    flags: _coconut.typing.Sequence[Option[Either[str, _coconut_typevar_A_5]]],  #564 (line in Coconut source)
    act: _coconut.typing.Callable[[T.List[_coconut_typevar_A_5], T.List[str]], IO[Maybe[Rules[T.Any]]]]  #565 (line in Coconut source)
    ) -> IO[Unit]:  #566 (line in Coconut source)
    """
    shakeArgsWith :: ShakeOptions -> [OptDescr (Either String a)] -> ([a] -> [String] -> IO (Maybe (Rules ()))) -> IO ()
    -- shakeArgs, with more flags: act gets the ones that were given (or a
    --  flag gives a Left, with an error) and the targets, and gives the rules,
    --  or Nothing if there's nothing to build
    """  #572 (line in Coconut source)
    return _coconut_tail_call_of(shakeArgsOptionsWith)(opts, flags, lambda changed, given, targets:  #573 (line in Coconut source)
        ((fmap)(_coconut_lambda_partial(fmap, lambda rules: (changed, rules)), act(given, targets))))  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeArgsWith)  #562 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #578 (line in Coconut source)

@_coconut_tco  #578 (line in Coconut source)
def shakeArgsOptionsWith(  #578 (line in Coconut source)
    opts: ShakeOptions,  #579 (line in Coconut source)
    flags: _coconut.typing.Sequence[Option[Either[str, _coconut_typevar_A_6]]],  #580 (line in Coconut source)
    act: _coconut.typing.Callable[[ShakeOptions, T.List[_coconut_typevar_A_6], T.List[str]], IO[Maybe[(_coconut.typing.Tuple[ShakeOptions, Rules[T.Any]])]]]  #581 (line in Coconut source)
    ) -> IO[Unit]:  #582 (line in Coconut source)
    """
    shakeArgsOptionsWith :: ShakeOptions -> [OptDescr (Either String a)] -> (ShakeOptions -> [a] -> [String] -> IO (Maybe (ShakeOptions, Rules ()))) -> IO ()
    -- shakeArgsWith, where act can also change the options
    """  #586 (line in Coconut source)
    return _coconut_tail_call_of(getArgs.__bind__)(lambda args: _with_args(opts, flags, act, args))  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeArgsOptionsWith)  #578 (line in Coconut source)


class _coconut_union__From(_coconut.union_base):  #590 (line in Coconut source)
    __slots__ = ()  #590 (line in Coconut source)
    if TYPE_CHECKING:  #590 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_User], _coconut.typing.Type[_Shake], _coconut.typing.Type[_Extra]], ...]]'  #590 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__From]]'  #590 (line in Coconut source)
    else:  #590 (line in Coconut source)
        _coconut_union_variants = ('_User', '_Shake', '_Extra')  #590 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_From'))(_coconut_union__From)  #590 (line in Coconut source)
class _User(_coconut_union__From, _coconut.typing.NamedTuple("_User", [("value", 'T.Any')]), _coconut.union_variant):  #591 (line in Coconut source)
    __slots__ = ()  #591 (line in Coconut source)
    _coconut_is_data = True  #591 (line in Coconut source)
    __match_args__ = ('value',)  #591 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #591 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #591 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #591 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #591 (line in Coconut source)
    def __eq__(self, other):  #591 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #591 (line in Coconut source)
    def __hash__(self):  #591 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #591 (line in Coconut source)
    if not TYPE_CHECKING:  #591 (line in Coconut source)
        value: T.Any  #591 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #591 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #591 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #591 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #591 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #591 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #591 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #591 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #591 (line in Coconut source)
class _Shake(_coconut_union__From, _coconut.typing.NamedTuple("_Shake", [("change", '_Change')]), _coconut.union_variant):  #592 (line in Coconut source)
    __slots__ = ()  #592 (line in Coconut source)
    _coconut_is_data = True  #592 (line in Coconut source)
    __match_args__ = ('change',)  #592 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #592 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #592 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #592 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #592 (line in Coconut source)
    def __eq__(self, other):  #592 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #592 (line in Coconut source)
    def __hash__(self):  #592 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #592 (line in Coconut source)
    if not TYPE_CHECKING:  #592 (line in Coconut source)
        change: _Change  #592 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #592 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #592 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #592 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #592 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #592 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (change,) = _coconut.data_field_getters(1)  #592 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #592 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('change',))  #592 (line in Coconut source)
class _Extra(_coconut_union__From, _coconut.typing.NamedTuple("_Extra", [("change", '_coconut.typing.Callable[[_Extras], _Extras]')]), _coconut.union_variant):  #593 (line in Coconut source)
    __slots__ = ()  #593 (line in Coconut source)
    _coconut_is_data = True  #593 (line in Coconut source)
    __match_args__ = ('change',)  #593 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #593 (line in Coconut source)
    def __eq__(self, other):  #593 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #593 (line in Coconut source)
    def __hash__(self):  #593 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #593 (line in Coconut source)
    if not TYPE_CHECKING:  #593 (line in Coconut source)
        change: _coconut.typing.Callable[[_Extras], _Extras]  #593 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #593 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #593 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #593 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #593 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #593 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (change,) = _coconut.data_field_getters(1)  #593 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #593 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('change',))  #593 (line in Coconut source)


if TYPE_CHECKING:  #590 (line in Coconut source)
    _From = _User | _Shake | _Extra  #590 (line in Coconut source)
else:  #590 (line in Coconut source)
    _coconut_union__From.__union_variants__ = (_User, _Shake, _Extra)  #590 (line in Coconut source)
    _coconut_union__From.__union__ = _coconut_union__From  #590 (line in Coconut source)
    _From = _coconut_union__From  #590 (line in Coconut source)

@_coconut_tco  #596 (line in Coconut source)
def _with_args(opts: ShakeOptions, users: _coconut.typing.Sequence[Option], act: T.Any, args: _coconut.typing.Sequence[str]) -> IO[Unit]:  #596 (line in Coconut source)
    ours = _without_overlap(  #597 (line in Coconut source)
        users,  #598 (line in Coconut source)
        sorted(  #599 (line in Coconut source)
            [*_tagged(_Shake, shakeOptDescrs), *_tagged(_Extra, _extra_descrs)],  #600 (line in Coconut source)
            key=_by_name))  #601 (line in Coconut source)
    found, targets, errors = getOpt(Permute(), [*ours, *_tagged(_User, users)], args)  #604 (line in Coconut source)
    flags = [flag.x for flag in found if (isinstance)(flag, Right)]  #605 (line in Coconut source)
    extras = reduce(  #606 (line in Coconut source)
        lambda x, flag: flag.change(x),  #607 (line in Coconut source)
        (flag for flag in flags if (isinstance)(flag, _Extra)),  #608 (line in Coconut source)
        _Extras())  #609 (line in Coconut source)
    changed = reduce(  #611 (line in Coconut source)
        lambda x, flag: flag.change(x),  #612 (line in Coconut source)
        (flag for flag in flags if (isinstance)(flag, _Shake)),  #613 (line in Coconut source)
        opts)  #614 (line in Coconut source)
    shared = (  #616 (line in Coconut source)
        _ensure_share(changed)  #617 (line in Coconut source)
        if extras.list or extras.sanity or extras.remove  #618 (line in Coconut source)
        else changed)  #619 (line in Coconut source)
    return _coconut_tail_call_of(_start)(  #621 (line in Coconut source)
        _Invocation(opts, _in_color(shared), shared, extras, ours, users, act),  #622 (line in Coconut source)
        [flag.value for flag in flags if (isinstance)(flag, _User)],  #623 (line in Coconut source)
        targets,  #624 (line in Coconut source)
        [flag.x for flag in found if (isinstance)(flag, Left)] + errors)  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_args)  #596 (line in Coconut source)


class _Invocation(_coconut.typing.NamedTuple("_Invocation", [("before", 'ShakeOptions'), ("opts", 'ShakeOptions'), ("plain", 'ShakeOptions'), ("extras", '_Extras'), ("ours", 'T.List[Option]'), ("users", '_coconut.typing.Sequence[Option]'), ("act", 'T.Any')])):  #629 (line in Coconut source)
    """The program and its flags."""  #639 (line in Coconut source)


    __slots__ = ()  #629 (line in Coconut source)
    _coconut_is_data = True  #629 (line in Coconut source)
    __match_args__ = ('before', 'opts', 'plain', 'extras', 'ours', 'users', 'act')  #629 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #629 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #629 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #629 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #629 (line in Coconut source)
    def __eq__(self, other):  #629 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #629 (line in Coconut source)
    def __hash__(self):  #629 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #629 (line in Coconut source)
    if not TYPE_CHECKING:  #629 (line in Coconut source)
        before: ShakeOptions  #629 (line in Coconut source)
        opts: ShakeOptions  #629 (line in Coconut source)
        plain: ShakeOptions  #629 (line in Coconut source)
        extras: _Extras  #629 (line in Coconut source)
        ours: T.List[Option]  #629 (line in Coconut source)
        users: _coconut.typing.Sequence[Option]  #629 (line in Coconut source)
        act: T.Any  #629 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #629 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #629 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #629 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #629 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #629 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, opts, plain, extras, ours, users, act,) = _coconut.data_field_getters(7)  #629 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #629 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'opts', 'plain', 'extras', 'ours', 'users', 'act'))  #629 (line in Coconut source)

@_coconut_tco  #642 (line in Coconut source)
def _say(opts: ShakeOptions, level: Verbosity, msg: str) -> IO[Unit]:  #642 (line in Coconut source)
    return _coconut_tail_call_of(when)(fromEnum(opts.shakeVerbosity) >= fromEnum(level), opts.shakeOutput(level, msg))  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_say)  #642 (line in Coconut source)


if TYPE_CHECKING:  #646 (line in Coconut source)
    @_coconut_tco  #646 (line in Coconut source)
    def _start(program: _Invocation, given: T.List[T.Any], targets: T.List[str], errors: T.List[str]) -> IO[Unit]:  #646 (line in Coconut source)

        if errors:  #653 (line in Coconut source)
            return (  #654 (line in Coconut source)
                (seqM)((seqM)(  #662 (line in Coconut source)
                _say(  #655 (line in Coconut source)
                    program.plain,  #656 (line in Coconut source)
                    Error(),  #657 (line in Coconut source)
                    "\n".join(  #658 (line in Coconut source)
                        (f"shake: {line}" for line in "\n".join(errors).splitlines() if line))),  #659 (line in Coconut source)
                _show_help(program, False)), exitFailure))  #662 (line in Coconut source)
        if program.extras.help:  #664 (line in Coconut source)
            return _show_help(program, True)  #664 (line in Coconut source)
        if program.extras.version:  #665 (line in Coconut source)
            return _say(program.plain, Info(), "Shake build system, version 0.19.9 (in Coconut)")  #666 (line in Coconut source)
        return _build(program, given, targets)  #667 (line in Coconut source)


else:  #646 (line in Coconut source)
    @_coconut_tco  #646 (line in Coconut source)
    @_coconut_match_params('0 program, given, targets, errors', {"program": '_Invocation', "given": 'T.List[T.Any]', "targets": 'T.List[str]', "errors": 'T.List[str]', "return": 'IO[Unit]'})  #647 (line in Coconut source)
    def _start(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #646 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #646 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #646 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #646 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #646 (line in Coconut source)
        if not _coconut_match_check_4:  #653 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #653 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("program" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("errors" in _coconut_match_kwargs)):  #653 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_args[0]  #653 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("errors")  #653 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_23  #653 (line in Coconut source)
                if not _coconut_match_kwargs:  #653 (line in Coconut source)
                    _coconut_match_check_4 = True  #653 (line in Coconut source)
            if _coconut_match_check_4:  #653 (line in Coconut source)
                program = _coconut_match_set_name_program  #653 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #653 (line in Coconut source)
                if errors:  #653 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))((seqM)(  #662 (line in Coconut source)
                        _say(  #655 (line in Coconut source)
                            program.plain,  #656 (line in Coconut source)
                            Error(),  #657 (line in Coconut source)
                            "\n".join(  #658 (line in Coconut source)
                                (f"shake: {line}" for line in "\n".join(errors).splitlines() if line))),  #659 (line in Coconut source)
                        _show_help(program, False)), exitFailure)  #662 (line in Coconut source)
                else:  #653 (line in Coconut source)
                    _coconut_match_check_4 = False  #653 (line in Coconut source)

        if not _coconut_match_check_4:  #664 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #664 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("program" not in _coconut_match_kwargs):  #664 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_args[0]  #664 (line in Coconut source)
                if not _coconut_match_kwargs:  #664 (line in Coconut source)
                    _coconut_match_check_4 = True  #664 (line in Coconut source)
            if _coconut_match_check_4:  #664 (line in Coconut source)
                program = _coconut_match_set_name_program  #664 (line in Coconut source)
                if program.extras.help:  #664 (line in Coconut source)

                    return _coconut_tail_call_of(_show_help)(program, True)  #664 (line in Coconut source)
                else:  #664 (line in Coconut source)
                    _coconut_match_check_4 = False  #664 (line in Coconut source)

        if not _coconut_match_check_4:  #665 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #665 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("program" not in _coconut_match_kwargs):  #665 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_args[0]  #665 (line in Coconut source)
                if not _coconut_match_kwargs:  #665 (line in Coconut source)
                    _coconut_match_check_4 = True  #665 (line in Coconut source)
            if _coconut_match_check_4:  #665 (line in Coconut source)
                program = _coconut_match_set_name_program  #665 (line in Coconut source)
                if program.extras.version:  #665 (line in Coconut source)

                    return _coconut_tail_call_of(_say)(program.plain, Info(), "Shake build system, version 0.19.9 (in Coconut)")  #666 (line in Coconut source)
                else:  #665 (line in Coconut source)
                    _coconut_match_check_4 = False  #665 (line in Coconut source)

        if not _coconut_match_check_4:  #667 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #667 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("program" not in _coconut_match_kwargs) and ("given" not in _coconut_match_kwargs) and ("targets" not in _coconut_match_kwargs):  #667 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_args[0]  #667 (line in Coconut source)
                _coconut_match_set_name_given = _coconut_match_args[1]  #667 (line in Coconut source)
                _coconut_match_set_name_targets = _coconut_match_args[2]  #667 (line in Coconut source)
                if not _coconut_match_kwargs:  #667 (line in Coconut source)
                    _coconut_match_check_4 = True  #667 (line in Coconut source)
            if _coconut_match_check_4:  #667 (line in Coconut source)
                program = _coconut_match_set_name_program  #667 (line in Coconut source)
                given = _coconut_match_set_name_given  #667 (line in Coconut source)
                targets = _coconut_match_set_name_targets  #667 (line in Coconut source)

                return _coconut_tail_call_of(_build)(program, given, targets)  #667 (line in Coconut source)



        if _coconut_match_check_4 is False:  #646 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _start:', _coconut_match_args, _coconut_match_kwargs)  #646 (line in Coconut source)




def _changed_fields(before: ShakeOptions, after: ShakeOptions) -> T.List[str]:  #670 (line in Coconut source)
    return [f"  - {name}: {old} => {new}"  #671 (line in Coconut source)
        for name, old, new in zip(ShakeOptions._fields, before, after)  #672 (line in Coconut source)
        if old != new and not callable(new)]  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed_fields)  #670 (line in Coconut source)


@do  #677 (line in Coconut source)
async def _show_help(program: _Invocation, long: bool) -> IO[Unit]:  #678 (line in Coconut source)
    name = await getProgName  #679 (line in Coconut source)
    targets, suffix = await (  #680 (line in Coconut source)
        catch(_help_targets(program), _coconut_partial(_no_targets, program)) if long else pure(([], [])))  #681 (line in Coconut source)
    changes = _changed_fields(program.before, program.opts) if long else []  #683 (line in Coconut source)

    def section(title: str, lines: T.List[str]) -> T.List[str]:  #685 (line in Coconut source)
        return (["", *([title,] if title else []), *lines] if lines else [])  #686 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(section, None, lambda: {"str": lambda: str, "T": lambda: T})  #685 (line in Coconut source)


    return program.plain.shakeOutput(Error(), "\n".join([  #689 (line in Coconut source)
        f"Usage: {name} [options] [target] ...",  #690 (line in Coconut source)
        *section(  #691 (line in Coconut source)
            "Standard options:" if program.users else "Options:",  #692 (line in Coconut source)
            list(flatten(map(_shown_descr, program.ours)))),  #693 (line in Coconut source)
        *section("Extra options:", list(flatten(map(_shown_descr, program.users)))),  #695 (line in Coconut source)
        *section("Changed ShakeOptions:", changes),  #696 (line in Coconut source)
        *section("Targets:", targets),  #697 (line in Coconut source)
        *section("", suffix)]))  #698 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_help)  #677 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def _no_targets(program: _Invocation, exc: SomeException) -> IO[(_coconut.typing.Tuple[T.List[str], T.List[str]])]:  #702 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #703 (line in Coconut source)
        lambda _: ([], []),  #704 (line in Coconut source)
        _say(program.plain, Info(), f"Failure to collect targets: {exc}"))  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_targets)  #702 (line in Coconut source)


@do  #708 (line in Coconut source)
async def _help_targets(program: _Invocation) -> IO[(_coconut.typing.Tuple[T.List[str], T.List[str]])]:  #709 (line in Coconut source)
    found = await program.act(program.opts, [], [])  #710 (line in Coconut source)
    _coconut_match_to_0 = found  #711 (line in Coconut source)
    _coconut_match_check_5 = False  #711 (line in Coconut source)
    if TYPE_CHECKING:  #711 (line in Coconut source)
        _coconut_match_set_name_rules = _coconut_sentinel  #711 (line in Coconut source)
        rules = _coconut_sentinel  #711 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just):  #711 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #711 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #711 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_temp_24[0]  #711 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2):  #711 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_25[1]  #711 (line in Coconut source)
                _coconut_match_check_5 = True  #711 (line in Coconut source)
    if _coconut_match_check_5:  #711 (line in Coconut source)
        rules = _coconut_match_set_name_rules  #711 (line in Coconut source)
    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #711 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Just((_, rules)) in found:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #711 (line in Coconut source)
    if _coconut_match_check_5:  #711 (line in Coconut source)
        targets = await getTargets(program.opts, rules)  #712 (line in Coconut source)
        suffix = await getHelpSuffix(program.opts, rules)  #713 (line in Coconut source)
        return pure(([  #714 (line in Coconut source)
                    f"  - {name}{maybe('', lambda doc: f' - {doc}', doc)}"  #717 (line in Coconut source)
                    for name, doc in targets],  #718 (line in Coconut source)
                suffix))  #720 (line in Coconut source)
    return pure(([], []))  #723 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_help_targets)  #708 (line in Coconut source)


if TYPE_CHECKING:  #726 (line in Coconut source)
    @_coconut_tco  #726 (line in Coconut source)
    def _rules_of(extras: _Extras, rules: Rules[T.Any]) -> Rules[T.Any]:  #726 (line in Coconut source)

        if not extras.build:  #728 (line in Coconut source)
            return withoutActions(rules)  #728 (line in Coconut source)
        if extras.list or extras.sanity or extras.remove:  #729 (line in Coconut source)
            return (seqM)(  #733 (line in Coconut source)
                action((  #729 (line in Coconut source)
                seqM)(  #732 (line in Coconut source)
                (seqM)(  #731 (line in Coconut source)
                (actionShareRemove(extras.remove) if extras.remove else pure(())),  #730 (line in Coconut source)
                (actionShareList if extras.list else pure(()))),  #731 (line in Coconut source)
                (actionShareSanity if extras.sanity else pure(())))),  #732 (line in Coconut source)
                withoutActions(rules))  #733 (line in Coconut source)
        return rules  #734 (line in Coconut source)


else:  #726 (line in Coconut source)
    @_coconut_tco  #726 (line in Coconut source)
    @_coconut_match_params('0 extras, rules', {"extras": '_Extras', "rules": 'Rules[T.Any]', "return": 'Rules[T.Any]'})  #727 (line in Coconut source)
    def _rules_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #726 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #726 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #726 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #726 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #726 (line in Coconut source)
        if not _coconut_match_check_6:  #728 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #728 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("extras" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rules" in _coconut_match_kwargs)):  #728 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("extras")  #728 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rules")  #728 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_match_temp_26  #728 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_27  #728 (line in Coconut source)
                if not _coconut_match_kwargs:  #728 (line in Coconut source)
                    _coconut_match_check_6 = True  #728 (line in Coconut source)
            if _coconut_match_check_6:  #728 (line in Coconut source)
                extras = _coconut_match_set_name_extras  #728 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #728 (line in Coconut source)
                if not extras.build:  #728 (line in Coconut source)

                    return _coconut_tail_call_of(withoutActions)(rules)  #728 (line in Coconut source)
                else:  #728 (line in Coconut source)
                    _coconut_match_check_6 = False  #728 (line in Coconut source)

        if not _coconut_match_check_6:  #729 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #729 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("extras" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rules" in _coconut_match_kwargs)):  #729 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("extras")  #729 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rules")  #729 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_match_temp_28  #729 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_29  #729 (line in Coconut source)
                if not _coconut_match_kwargs:  #729 (line in Coconut source)
                    _coconut_match_check_6 = True  #729 (line in Coconut source)
            if _coconut_match_check_6:  #729 (line in Coconut source)
                extras = _coconut_match_set_name_extras  #729 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #729 (line in Coconut source)
                if extras.list or extras.sanity or extras.remove:  #729 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(  #733 (line in Coconut source)
                        action((  #729 (line in Coconut source)
                        seqM)(  #732 (line in Coconut source)
                        (seqM)(  #731 (line in Coconut source)
                        (actionShareRemove(extras.remove) if extras.remove else pure(())),  #730 (line in Coconut source)
                        (actionShareList if extras.list else pure(()))),  #731 (line in Coconut source)
                        (actionShareSanity if extras.sanity else pure(())))),  #732 (line in Coconut source)
                        withoutActions(rules))  #733 (line in Coconut source)
                else:  #729 (line in Coconut source)
                    _coconut_match_check_6 = False  #729 (line in Coconut source)

        if not _coconut_match_check_6:  #734 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #734 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rules" in _coconut_match_kwargs)):  #734 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rules")  #734 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_30  #734 (line in Coconut source)
                if not _coconut_match_kwargs:  #734 (line in Coconut source)
                    _coconut_match_check_6 = True  #734 (line in Coconut source)
            if _coconut_match_check_6:  #734 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #734 (line in Coconut source)

                return rules  #734 (line in Coconut source)



        if _coconut_match_check_6 is False:  #726 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rules_of:', _coconut_match_args, _coconut_match_kwargs)  #726 (line in Coconut source)




@_coconut_tco  #737 (line in Coconut source)
def _build(  #737 (line in Coconut source)
    program: _Invocation,  #738 (line in Coconut source)
    given: T.List[T.Any],  #739 (line in Coconut source)
    targets: T.List[str]  #740 (line in Coconut source)
    ) -> IO[Unit]:  #741 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(when(program.extras.sleep, sleep(1)), maybe(  #742 (line in Coconut source)
        ident, _coconut_partial(_coconut_partial, withCurrentDirectory), program.extras.directory  #743 (line in Coconut source)
        )(_build_here(program, given, targets)))  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build)  #737 (line in Coconut source)


@do  #747 (line in Coconut source)
async def _build_here(  #748 (line in Coconut source)
    program: _Invocation,  #749 (line in Coconut source)
    given: T.List[T.Any],  #750 (line in Coconut source)
    targets: T.List[str]  #751 (line in Coconut source)
    ) -> IO[Unit]:  #752 (line in Coconut source)
    if program.extras.print_directory:  #753 (line in Coconut source)
        await IO(_working_directory).__bind__(  #754 (line in Coconut source)
            lambda path: _say(program.plain, Info(), f"shake: In directory `{path}'"))  #755 (line in Coconut source)
    found = await program.act(program.opts, given, targets)  #757 (line in Coconut source)
    _coconut_match_to_1 = found  #758 (line in Coconut source)
    _coconut_match_check_7 = False  #758 (line in Coconut source)
    if TYPE_CHECKING:  #758 (line in Coconut source)
        _coconut_match_set_name_opts = _coconut_sentinel  #758 (line in Coconut source)
        _coconut_match_set_name_rules = _coconut_sentinel  #758 (line in Coconut source)
        opts = _coconut_sentinel  #758 (line in Coconut source)
        rules = _coconut_sentinel  #758 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, Just):  #758 (line in Coconut source)
        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #758 (line in Coconut source)
        if _coconut_match_temp_31 is not None:  #758 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_temp_31[0]  #758 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 2):  #758 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_32[0]  #758 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_32[1]  #758 (line in Coconut source)
                _coconut_match_check_7 = True  #758 (line in Coconut source)
    if _coconut_match_check_7:  #758 (line in Coconut source)
        opts = _coconut_match_set_name_opts  #758 (line in Coconut source)
        rules = _coconut_match_set_name_rules  #758 (line in Coconut source)
    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #758 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Just((opts, rules)) in found:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #758 (line in Coconut source)
    if _coconut_match_check_7:  #758 (line in Coconut source)
        seconds, result = await duration(  #760 (line in Coconut source)
            try_(shake(opts, _rules_of(program.extras, rules))))  #761 (line in Coconut source)
        return _finish(  #763 (line in Coconut source)
            opts._replace(shakeOutput=program.plain.shakeOutput),  #764 (line in Coconut source)
            program.extras,  #765 (line in Coconut source)
            seconds,  #766 (line in Coconut source)
            result)  #767 (line in Coconut source)
    return pure(())  #769 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build_here)  #747 (line in Coconut source)


@_coconut_tco  #772 (line in Coconut source)
def _working_directory() -> str:  #772 (line in Coconut source)
    import os  #773 (line in Coconut source)
    return _coconut_tail_call_of(os.getcwd)()  #774 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_working_directory)  #772 (line in Coconut source)


if TYPE_CHECKING:  #777 (line in Coconut source)
    @_coconut_tco  #777 (line in Coconut source)
    def _finish(opts: ShakeOptions, extras: _Extras, seconds: float, result: Either[BaseException, Unit]) -> IO[Unit]:  #777 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #791 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #792 (line in Coconut source)
        if fromEnum(opts.shakeVerbosity) < fromEnum(Info()) or not extras.time:  #788 (line in Coconut source)
            return either(throwIO, pure, result)  #790 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #791 (line in Coconut source)
            _coconut_case_exc_0 = _coconut.fields_of(Left)(result)[0]  #791 (line in Coconut source)
            if extras.exception:  #791 (line in Coconut source)
                return throwIO(_coconut_case_exc_0)  #791 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #792 (line in Coconut source)
            _coconut_case_exc_1 = _coconut.fields_of(Left)(result)[0]  #792 (line in Coconut source)
            return (  #793 (line in Coconut source)
                (seqM)(  #795 (line in Coconut source)
                _say(opts, Error(), _color(Red(), str(_coconut_case_exc_1)) if opts.shakeColor else str(_coconut_case_exc_1)),  #794 (line in Coconut source)
                exitFailure))  #795 (line in Coconut source)
        _coconut_where_text_0 = f"Build completed in {showDuration(seconds)}"  #798 (line in Coconut source)


        return _say(opts, Info(), _color(Green(), _coconut_where_text_0) if opts.shakeColor else _coconut_where_text_0)  #797 (line in Coconut source)

else:  #777 (line in Coconut source)
    @_coconut_tco  #777 (line in Coconut source)
    @_coconut_match_params('0 opts, extras, seconds, result', {"opts": 'ShakeOptions', "extras": '_Extras', "seconds": 'float', "result": 'Either[BaseException, Unit]', "return": 'IO[Unit]'})  #778 (line in Coconut source)
    def _finish(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #777 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #777 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #777 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #777 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #777 (line in Coconut source)
        if not _coconut_match_check_8:  #784 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #784 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("opts" not in _coconut_match_kwargs) and ("extras" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("result" in _coconut_match_kwargs)):  #784 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #784 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_match_args[1]  #784 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("result")  #784 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_33  #784 (line in Coconut source)
                if not _coconut_match_kwargs:  #784 (line in Coconut source)
                    _coconut_match_check_8 = True  #784 (line in Coconut source)
            if _coconut_match_check_8:  #784 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #784 (line in Coconut source)
                extras = _coconut_match_set_name_extras  #784 (line in Coconut source)
                result = _coconut_match_set_name_result  #784 (line in Coconut source)
                if fromEnum(opts.shakeVerbosity) < fromEnum(Info()) or not extras.time:  #788 (line in Coconut source)

                    return _coconut_tail_call_of(either)(throwIO, pure, result)  #790 (line in Coconut source)
                else:  #788 (line in Coconut source)
                    _coconut_match_check_8 = False  #784 (line in Coconut source)

        if not _coconut_match_check_8:  #791 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #791 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("extras" not in _coconut_match_kwargs):  #791 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_match_args[1]  #791 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[3]  #791 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Left):  #791 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Left, 'Left', 1)  # type: _coconut_matched_fields  #791 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #791 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_35[0]  #791 (line in Coconut source)
                        if not _coconut_match_kwargs:  #791 (line in Coconut source)
                            _coconut_match_check_8 = True  #791 (line in Coconut source)
            if _coconut_match_check_8:  #791 (line in Coconut source)
                extras = _coconut_match_set_name_extras  #791 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #791 (line in Coconut source)
                if extras.exception:  #791 (line in Coconut source)

                    return _coconut_tail_call_of(throwIO)(exc)  #791 (line in Coconut source)
                else:  #791 (line in Coconut source)
                    _coconut_match_check_8 = False  #791 (line in Coconut source)

        if not _coconut_match_check_8:  #792 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #792 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("opts" not in _coconut_match_kwargs):  #792 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #792 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[3]  #792 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Left):  #792 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Left, 'Left', 1)  # type: _coconut_matched_fields  #792 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #792 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_37[0]  #792 (line in Coconut source)
                        if not _coconut_match_kwargs:  #792 (line in Coconut source)
                            _coconut_match_check_8 = True  #792 (line in Coconut source)
            if _coconut_match_check_8:  #792 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #792 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #792 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(  #795 (line in Coconut source)
                    _say(opts, Error(), _color(Red(), str(exc)) if opts.shakeColor else str(exc)),  #794 (line in Coconut source)
                    exitFailure)  #795 (line in Coconut source)

        if not _coconut_match_check_8:  #797 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #797 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("opts" not in _coconut_match_kwargs) and ("seconds" not in _coconut_match_kwargs):  #797 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #797 (line in Coconut source)
                _coconut_match_set_name_seconds = _coconut_match_args[2]  #797 (line in Coconut source)
                if not _coconut_match_kwargs:  #797 (line in Coconut source)
                    _coconut_match_check_8 = True  #797 (line in Coconut source)
            if _coconut_match_check_8:  #797 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #797 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #797 (line in Coconut source)

                _coconut_where_text_0 = f"Build completed in {showDuration(seconds)}"  #798 (line in Coconut source)


                return _coconut_tail_call_of(_say)(opts, Info(), _color(Green(), _coconut_where_text_0) if opts.shakeColor else _coconut_where_text_0)  #797 (line in Coconut source)


        if _coconut_match_check_8 is False:  #777 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finish:', _coconut_match_args, _coconut_match_kwargs)  #777 (line in Coconut source)




__all__ = [  #801 (line in Coconut source)
    "shakeOptDescrs",  #802 (line in Coconut source)
    "shakeArgs",  #803 (line in Coconut source)
    "shakeArgsWith",  #804 (line in Coconut source)
    "shakeArgsOptionsWith"]  #805 (line in Coconut source)
