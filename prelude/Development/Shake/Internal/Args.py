#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3ed7234a

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/Args.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Args: build programs' command lines.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from prelude.Control.Exception import SomeException  #12 (line in Coconut source)
from prelude.Control.Exception import catch  #12 (line in Coconut source)
from prelude.Control.Exception import throwIO  #12 (line in Coconut source)
from prelude.Control.Exception import try_  #12 (line in Coconut source)
from prelude.Control.Monad import when  #13 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #14 (line in Coconut source)
from prelude.Development.Shake.Database import shake  #15 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #16 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import action  #16 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import withoutActions  #16 (line in Coconut source)
from prelude.Development.Shake.Internal.History import actionShareList  #17 (line in Coconut source)
from prelude.Development.Shake.Internal.History import actionShareRemove  #17 (line in Coconut source)
from prelude.Development.Shake.Internal.History import actionShareSanity  #17 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Change  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeDigest  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtime  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtimeAndDigest  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtimeAndDigestInput  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtimeOrDigest  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Diagnostic  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Error  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Info  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import LintBasic  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildLater  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildNormal  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildNow  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Silent  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbose  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbosity  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Warn  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Progress import progressDisplay  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.Progress import progressTitlebar  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import want  #39 (line in Coconut source)
from prelude.Development.Shake.Internal.Run import getHelpSuffix  #40 (line in Coconut source)
from prelude.Development.Shake.Internal.Run import getTargets  #40 (line in Coconut source)
from prelude.System.Console.ANSI import Blue  #41 (line in Coconut source)
from prelude.System.Console.ANSI import Color  #41 (line in Coconut source)
from prelude.System.Console.ANSI import Foreground  #41 (line in Coconut source)
from prelude.System.Console.ANSI import Green  #41 (line in Coconut source)
from prelude.System.Console.ANSI import Red  #41 (line in Coconut source)
from prelude.System.Console.ANSI import Reset  #41 (line in Coconut source)
from prelude.System.Console.ANSI import SetColor  #41 (line in Coconut source)
from prelude.System.Console.ANSI import Vivid  #41 (line in Coconut source)
from prelude.System.Console.ANSI import Yellow  #41 (line in Coconut source)
from prelude.System.Console.ANSI import setSGRCode  #41 (line in Coconut source)
from prelude.System.Console.GetOpt import ArgDescr  #53 (line in Coconut source)
from prelude.System.Console.GetOpt import NoArg  #53 (line in Coconut source)
from prelude.System.Console.GetOpt import OptArg  #53 (line in Coconut source)
from prelude.System.Console.GetOpt import Option  #53 (line in Coconut source)
from prelude.System.Console.GetOpt import Permute  #53 (line in Coconut source)
from prelude.System.Console.GetOpt import ReqArg  #53 (line in Coconut source)
from prelude.System.Console.GetOpt import getOpt  #53 (line in Coconut source)
from prelude.System.Directory import withCurrentDirectory  #54 (line in Coconut source)
from prelude.System.Environment import getArgs  #55 (line in Coconut source)
from prelude.System.Environment import getProgName  #55 (line in Coconut source)
from prelude.System.Exit import exitFailure  #56 (line in Coconut source)
from prelude.System.Time.Extra import duration  #57 (line in Coconut source)
from prelude.System.Time.Extra import showDuration  #57 (line in Coconut source)
from prelude.System.Time.Extra import sleep  #57 (line in Coconut source)


# What a flag does. Some change the options, and some are for shakeArgs itself:


if TYPE_CHECKING:  #63 (line in Coconut source)
    _Change = _coconut.TypeAliasType("_Change", '_coconut.typing.Callable[[ShakeOptions], ShakeOptions]')  # type: _coconut.typing.TypeAlias  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    _Change = _coconut_type_alias('_Change', '_coconut.typing.Callable[[ShakeOptions], ShakeOptions]', _coconut.globals())  #63 (line in Coconut source)



class _Extras(_coconut.typing.NamedTuple("_Extras", [("directory", 'Maybe[str]'), ("print_directory", 'bool'), ("help", 'bool'), ("version", 'bool'), ("sleep", 'bool'), ("time", 'bool'), ("exception", 'bool'), ("build", 'bool'), ("list", 'bool'), ("sanity", 'bool'), ("remove", 'T.Tuple[str, ...]')])):  #66 (line in Coconut source)
    """What to do that ShakeOptions doesn't say."""  #79 (line in Coconut source)


    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('directory', 'print_directory', 'help', 'version', 'sleep', 'time', 'exception', 'build', 'list', 'sanity', 'remove')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        directory: Maybe[str]  #66 (line in Coconut source)
        print_directory: bool  #66 (line in Coconut source)
        help: bool  #66 (line in Coconut source)
        version: bool  #66 (line in Coconut source)
        sleep: bool  #66 (line in Coconut source)
        time: bool  #66 (line in Coconut source)
        exception: bool  #66 (line in Coconut source)
        build: bool  #66 (line in Coconut source)
        list: bool  #66 (line in Coconut source)
        sanity: bool  #66 (line in Coconut source)
        remove: T.Tuple[str, ...]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (directory, print_directory, help, version, sleep, time, exception, build, list, sanity, remove,) = _coconut.data_field_getters(11)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    def __new__(cls,  #66 (line in Coconut source)
        directory: Maybe[str]=nothing,  #67 (line in Coconut source)
        print_directory: bool=False,  #68 (line in Coconut source)
        help: bool=False,  #69 (line in Coconut source)
        version: bool=False,  #70 (line in Coconut source)
        sleep: bool=False,  #71 (line in Coconut source)
        time: bool=True,  #72 (line in Coconut source)
        exception: bool=False,  #73 (line in Coconut source)
        build: bool=True,  #74 (line in Coconut source)
        list: bool=False,  #75 (line in Coconut source)
        sanity: bool=False,  #76 (line in Coconut source)
        remove: T.Tuple[str, ...]=()):  #77 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (directory, print_directory, help, version, sleep, time, exception, build, list, sanity, remove))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #66 (line in Coconut source)
        _field_defaults = {"directory": __new__.__defaults__[0], "print_directory": __new__.__defaults__[1], "help": __new__.__defaults__[2], "version": __new__.__defaults__[3], "sleep": __new__.__defaults__[4], "time": __new__.__defaults__[5], "exception": __new__.__defaults__[6], "build": __new__.__defaults__[7], "list": __new__.__defaults__[8], "sanity": __new__.__defaults__[9], "remove": __new__.__defaults__[10]}  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('directory', 'print_directory', 'help', 'version', 'sleep', 'time', 'exception', 'build', 'list', 'sanity', 'remove'))  #66 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def _flag(short: str, long: _coconut.typing.Sequence[str], value: _coconut_typevar_A_0, description: str) -> Option[Either[str, _coconut_typevar_A_0]]:  #82 (line in Coconut source)
    return _coconut_tail_call_of(Option)(short, long, NoArg(Right(value)), description)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flag)  #82 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def _required(short: str, long: _coconut.typing.Sequence[str], name: str, func: _coconut.typing.Callable[[str], _coconut_typevar_A_1], description: str) -> Option[Either[str, _coconut_typevar_A_1]]:  #86 (line in Coconut source)
    return _coconut_tail_call_of(Option)(short, long, ReqArg(_coconut_base_compose(func, (Right, 0, False)), name), description)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_required)  #86 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def _optional(  #90 (line in Coconut source)
    short: str, long: _coconut.typing.Sequence[str], name: str, func: _coconut.typing.Callable[[Maybe[str]], _coconut_typevar_A_2], description: str  #91 (line in Coconut source)
    ) -> Option[Either[str, _coconut_typevar_A_2]]:  #92 (line in Coconut source)
    return _coconut_tail_call_of(Option)(short, long, OptArg(_coconut_base_compose(func, (Right, 0, False)), name), description)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional)  #90 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def _number(least: int, flag: str, func: _coconut.typing.Callable[[int], _coconut_typevar_A_3], text: str) -> Either[str, _coconut_typevar_A_3]:  #96 (line in Coconut source)
    if text.isdecimal() and int(text) >= least:  #98 (line in Coconut source)
        return _coconut_tail_call_of(Right)(func(int(text)))  #98 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"the `--{flag}' option requires a number, {least} or above")  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #96 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def _optional_number(  #103 (line in Coconut source)
    short: str, long: _coconut.typing.Sequence[str], least: int, default: int, func: _coconut.typing.Callable[[int], _coconut_typevar_A_4], description: str  #104 (line in Coconut source)
    ) -> Option[Either[str, _coconut_typevar_A_4]]:  #105 (line in Coconut source)
    return _coconut_tail_call_of(Option)(short, long, OptArg(_coconut_partial(maybe, Right(func(default)), _coconut_partial(_number, least, long[0], func)), "N"), description)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional_number)  #103 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def _abbreviate(text: str) -> Either[str, _Change]:  #109 (line in Coconut source)
    _coconut_where_full_0, _coconut_where_equals_0, _coconut_where_short_0 = text.partition("=")  #114 (line in Coconut source)


    if _coconut_where_equals_0:  #111 (line in Coconut source)
        return _coconut_tail_call_of(Right)(lambda opts: opts._replace(shakeAbbreviations=(*opts.shakeAbbreviations, (_coconut_where_full_0, _coconut_where_short_0))))  #111 (line in Coconut source)
    return _coconut_tail_call_of(Left)("the `--abbrev' option requires an = in the argument")  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abbreviate)  #109 (line in Coconut source)


_verbosities: T.Tuple[Verbosity, ...] = (Silent(), Error(), Warn(), Info(), Verbose(), Diagnostic())  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _louder(by: int, opts: ShakeOptions) -> ShakeOptions:  #120 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(shakeVerbosity=_verbosities[max(0, min(len(_verbosities) - 1, fromEnum(opts.shakeVerbosity) + by))])  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_louder)  #120 (line in Coconut source)


def _debug(path: Maybe[str]) -> _Change:  #124 (line in Coconut source)
    return lambda opts: opts._replace(  #124 (line in Coconut source)
        shakeVerbosity=Diagnostic(),  #125 (line in Coconut source)
        shakeOutput=maybe(opts.shakeOutput, lambda file: _coconut_partial(_debug_output, opts.shakeOutput, file), path))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_debug)  #124 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _debug_output(output: _coconut.typing.Callable[[Verbosity, str], IO[Unit]], path: str, level: Verbosity, msg: str) -> IO[Unit]:  #130 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(when(level != Diagnostic(), output(level, msg)), IO(lambda: _append(path, msg + "\n")))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_debug_output)  #130 (line in Coconut source)


def _append(path: str, text: str) -> (_coconut.typing.Tuple[()]):  #134 (line in Coconut source)
    with open(path, "a") as file:  #135 (line in Coconut source)
        file.write(text)  #136 (line in Coconut source)
    return ()  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_append)  #134 (line in Coconut source)


def _rebuild(what: T.Any) -> (_coconut.typing.Callable[[Maybe[str]], _Change]):  #140 (line in Coconut source)
    return lambda pattern: lambda opts: opts._replace(shakeRebuild=(*opts.shakeRebuild, (what, fromMaybe("**", pattern))))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuild)  #140 (line in Coconut source)


def _changes(by: Change) -> _Change:  #144 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", shakeChange=by)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changes)  #144 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def _hashed(by: Change) -> Change:  #147 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    @_coconut_match_params('0 by', {"by": 'Change', "return": 'Change'})  # (what's shared is found by what's in it)  #148 (line in Coconut source)
    def _hashed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        if TYPE_CHECKING:  #147 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #147 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        if not _coconut_match_check_0:  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #150 (line in Coconut source)
            if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                _coconut_match_check_0 = False  #150 (line in Coconut source)
                if not _coconut_match_check_0:  #150 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ChangeModtime):  #150 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ChangeModtime, 'ChangeModtime', 0)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #150 (line in Coconut source)
                            _coconut_match_check_0 = True  #150 (line in Coconut source)

                if not _coconut_match_check_0:  #150 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0  #150 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, ChangeModtimeAndDigestInput):  #150 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ChangeModtimeAndDigestInput, 'ChangeModtimeAndDigestInput', 0)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #150 (line in Coconut source)
                            _coconut_match_check_0 = True  #150 (line in Coconut source)


            if _coconut_match_check_0:  #150 (line in Coconut source)

                return _coconut_tail_call_of(ChangeModtimeAndDigest)()  #150 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #151 (line in Coconut source)
                _coconut_match_set_name_by = _coconut_sentinel  #151 (line in Coconut source)
                by = _coconut_sentinel  #151 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("by" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("by")  #151 (line in Coconut source)
                _coconut_match_set_name_by = _coconut_match_temp_4  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                by = _coconut_match_set_name_by  #151 (line in Coconut source)

                return by  #151 (line in Coconut source)



        if _coconut_match_check_0 is False:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hashed:', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)




@_coconut_tco  #154 (line in Coconut source)
def _share(path: Maybe[str], opts: ShakeOptions) -> ShakeOptions:  #154 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(shakeShare=Just(fromMaybe("", path)), shakeChange=_hashed(opts.shakeChange))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_share)  #154 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _ensure_share(opts: ShakeOptions) -> ShakeOptions:  #158 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(shakeShare=Just(fromMaybe(".", opts.shakeShare)))  #159 (line in Coconut source)


#: shakeOptDescrs :: [OptDescr (Either String (ShakeOptions -> ShakeOptions))]
#: -- the flags that change options, for a program that parses its command line
#: --  by itself
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ensure_share)  #158 (line in Coconut source)


shakeOptDescrs: T.List[Option[Either[str, _Change]]] = [  #165 (line in Coconut source)
    Option("a", ["abbrev",], ReqArg(_abbreviate, "FULL=SHORT"), "Use abbreviation in status messages."),  #166 (line in Coconut source)
    _flag("", ["allow-redefine-rules",], ((lambda _coconut_obj: _coconut_obj._replace(shakeAllowRedefineRules=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeAllowRedefineRules=True)), "Allow redefining built-in rules"),  #167 (line in Coconut source)
    _flag(  #168 (line in Coconut source)
        "",  #169 (line in Coconut source)
        ["no-allow-redefine-rules",],  #170 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeAllowRedefineRules=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeAllowRedefineRules=False)),  #171 (line in Coconut source)
        "Forbid redefining built-in rules (default)"),  #172 (line in Coconut source)
    _flag("", ["color", "colour"], ((lambda _coconut_obj: _coconut_obj._replace(shakeColor=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeColor=True)), "Colorize the output."),  #174 (line in Coconut source)
    _flag("", ["no-color", "no-colour"], ((lambda _coconut_obj: _coconut_obj._replace(shakeColor=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeColor=False)), "Don't colorize the output."),  #175 (line in Coconut source)
    _optional("d", ["debug",], "FILE", _debug, "Print lots of debugging information."),  #176 (line in Coconut source)
    _flag("", ["digest",], _changes(ChangeDigest()), "Files change when digest changes."),  #177 (line in Coconut source)
    _flag("", ["digest-and",], _changes(ChangeModtimeAndDigest()), "Files change when modtime and digest change."),  #178 (line in Coconut source)
    _flag(  #179 (line in Coconut source)
        "",  #180 (line in Coconut source)
        ["digest-and-input",],  #181 (line in Coconut source)
        _changes(ChangeModtimeAndDigestInput()),  #182 (line in Coconut source)
        "Files change on modtime (and digest for inputs)."),  #183 (line in Coconut source)
    _flag("", ["digest-or",], _changes(ChangeModtimeOrDigest()), "Files change when modtime or digest change."),  #185 (line in Coconut source)
    _flag("", ["digest-not",], _changes(ChangeModtime()), "Files change when modtime changes."),  #186 (line in Coconut source)
    _optional_number(  #187 (line in Coconut source)
        "j", ["jobs",], 0, 0, lambda n: _coconut.operator.methodcaller("_replace", shakeThreads=n), "Allow N jobs/threads at once [default CPUs]."),  #188 (line in Coconut source)
    _flag("k", ["keep-going",], ((lambda _coconut_obj: _coconut_obj._replace(shakeStaunch=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeStaunch=True)), "Keep going when some targets can't be made."),  #190 (line in Coconut source)
    _flag("l", ["lint",], _coconut.operator.methodcaller("_replace", shakeLint=Just(LintBasic())), "Perform limited validation after the run."),  #191 (line in Coconut source)
    _required(  #192 (line in Coconut source)
        "",  #193 (line in Coconut source)
        ["lint-watch",],  #194 (line in Coconut source)
        "PATTERN",  #195 (line in Coconut source)
        lambda x: lambda opts: opts._replace(shakeLintWatch=(*opts.shakeLintWatch, x)),  #196 (line in Coconut source)
        "Error if any of the patterns are created (expensive)."),  #197 (line in Coconut source)
    _required(  #199 (line in Coconut source)
        "",  #200 (line in Coconut source)
        ["lint-ignore",],  #201 (line in Coconut source)
        "PATTERN",  #202 (line in Coconut source)
        lambda x: lambda opts: opts._replace(shakeLintIgnore=(*opts.shakeLintIgnore, x)),  #203 (line in Coconut source)
        "Ignore any lint errors in these patterns."),  #204 (line in Coconut source)
    _flag("", ["no-lint",], _coconut.operator.methodcaller("_replace", shakeLint=nothing), "Turn off --lint."),  #206 (line in Coconut source)
    _optional(  #207 (line in Coconut source)
        "",  #208 (line in Coconut source)
        ["live",],  #209 (line in Coconut source)
        "FILE",  #210 (line in Coconut source)
        lambda x: lambda opts: opts._replace(shakeLiveFiles=(*opts.shakeLiveFiles, fromMaybe("live.txt", x))),  #211 (line in Coconut source)
        "List the files that are live [to live.txt]."),  #212 (line in Coconut source)
    _required("m", ["metadata",], "PREFIX", lambda x: _coconut.operator.methodcaller("_replace", shakeFiles=x), "Prefix for storing metadata files."),  #214 (line in Coconut source)
    _flag("", ["skip-commands",], ((lambda _coconut_obj: _coconut_obj._replace(shakeRunCommands=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeRunCommands=False)), "Try and avoid running external programs."),  #215 (line in Coconut source)
    _optional(  #216 (line in Coconut source)
        "B",  #217 (line in Coconut source)
        ["rebuild",],  #218 (line in Coconut source)
        "PATTERN",  #219 (line in Coconut source)
        _rebuild(RebuildNow()),  #220 (line in Coconut source)
        "If required, these files will rebuild even if nothing has changed."),  #221 (line in Coconut source)
    _optional(  #223 (line in Coconut source)
        "",  #224 (line in Coconut source)
        ["no-rebuild",],  #225 (line in Coconut source)
        "PATTERN",  #226 (line in Coconut source)
        _rebuild(RebuildNormal()),  #227 (line in Coconut source)
        "If required, these files will rebuild only if things have changed (default)."),  #228 (line in Coconut source)
    _optional("", ["skip",], "PATTERN", _rebuild(RebuildLater()), "Don't rebuild matching files this run."),  #230 (line in Coconut source)
    _optional(  #231 (line in Coconut source)
        "r",  #232 (line in Coconut source)
        ["report", "profile"],  #233 (line in Coconut source)
        "FILE",  #234 (line in Coconut source)
        lambda x: lambda opts: opts._replace(shakeReport=(*opts.shakeReport, fromMaybe("report.json", x))),  #235 (line in Coconut source)
        "Write out profiling information [to report.json]."),  #236 (line in Coconut source)
    _flag("", ["no-reports",], _coconut.operator.methodcaller("_replace", shakeReport=()), "Turn off --report."),  #238 (line in Coconut source)
    _required("", ["rule-version",], "VERSION", lambda x: _coconut.operator.methodcaller("_replace", shakeVersion=x), "Version of the build rules."),  #239 (line in Coconut source)
    _flag("", ["no-rule-version",], ((lambda _coconut_obj: _coconut_obj._replace(shakeVersionIgnore=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeVersionIgnore=True)), "Ignore the build rules version."),  #240 (line in Coconut source)
    _optional("", ["share",], "DIRECTORY", lambda x: _coconut_partial(_share, x), "Shared cache location."),  #241 (line in Coconut source)
    _flag("", ["share-copy",], ((lambda _coconut_obj: _coconut_obj._replace(shakeSymlink=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeSymlink=False)), "Copy files into the cache."),  #242 (line in Coconut source)
    _flag("", ["share-symlink",], ((lambda _coconut_obj: _coconut_obj._replace(shakeSymlink=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeSymlink=True)), "Symlink files into the cache."),  #243 (line in Coconut source)
    _flag("s", ["silent",], _coconut.operator.methodcaller("_replace", shakeVerbosity=Silent()), "Don't print anything."),  #244 (line in Coconut source)
    _flag("S", ["no-keep-going", "stop"], ((lambda _coconut_obj: _coconut_obj._replace(shakeStaunch=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeStaunch=False)), "Turns off -k."),  #245 (line in Coconut source)
    _optional_number(  #246 (line in Coconut source)
        "p",  #247 (line in Coconut source)
        ["progress",],  #248 (line in Coconut source)
        1,  #249 (line in Coconut source)
        5,  #250 (line in Coconut source)
        lambda n: _coconut.operator.methodcaller("_replace", shakeProgress=_coconut_partial(progressDisplay, n, progressTitlebar)),  #251 (line in Coconut source)
        "Show progress messages [every N secs, default 5]."),  #252 (line in Coconut source)
    _flag("", ["no-progress",], _coconut.operator.methodcaller("_replace", shakeProgress=(lambda _: pure(()))), "Don't show progress messages."),  #254 (line in Coconut source)
    _flag("q", ["quiet",], _coconut_partial(_louder, -1), "Print less (pass repeatedly for even less)."),  #255 (line in Coconut source)
    _flag("", ["timings",], ((lambda _coconut_obj: _coconut_obj._replace(shakeTimings=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeTimings=True)), "Print phase timings."),  #256 (line in Coconut source)
    _flag("V", ["verbose", "trace"], _coconut_partial(_louder, 1), "Print more (pass repeatedly for even more).")]  #257 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)


_extra_descrs: T.List[Option[Either[str, _coconut.typing.Callable[[_Extras], _Extras]]]] = [  #261 (line in Coconut source)
    _flag("", ["no-build",], ((lambda _coconut_obj: _coconut_obj._replace(build=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", build=False)), "Don't build anything."),  #262 (line in Coconut source)
    _required(  #263 (line in Coconut source)
        "C",  #264 (line in Coconut source)
        ["directory",],  #265 (line in Coconut source)
        "DIRECTORY",  #266 (line in Coconut source)
        lambda x: _coconut.operator.methodcaller("_replace", directory=Just(x)),  #267 (line in Coconut source)
        "Change to DIRECTORY before doing anything."),  #268 (line in Coconut source)
    _flag("", ["exception",], ((lambda _coconut_obj: _coconut_obj._replace(exception=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", exception=True)), "Throw exceptions directly."),  #270 (line in Coconut source)
    _flag("h", ["help",], ((lambda _coconut_obj: _coconut_obj._replace(help=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", help=True)), "Print this message and exit."),  #271 (line in Coconut source)
    _flag("v", ["version",], ((lambda _coconut_obj: _coconut_obj._replace(version=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", version=True)), "Print the version number and exit."),  #272 (line in Coconut source)
    _flag("", ["sleep",], ((lambda _coconut_obj: _coconut_obj._replace(sleep=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", sleep=True)), "Sleep for a second before building."),  #273 (line in Coconut source)
    _flag("", ["no-time",], ((lambda _coconut_obj: _coconut_obj._replace(time=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", time=False)), "Don't print build time."),  #274 (line in Coconut source)
    _flag("w", ["print-directory",], ((lambda _coconut_obj: _coconut_obj._replace(print_directory=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", print_directory=True)), "Print the current directory."),  #275 (line in Coconut source)
    _flag(  #276 (line in Coconut source)
        "",  #277 (line in Coconut source)
        ["no-print-directory",],  #278 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(print_directory=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", print_directory=False)),  #279 (line in Coconut source)
        "Turn off -w, even if it was turned on implicitly."),  #280 (line in Coconut source)
    _flag("", ["share-list",], ((lambda _coconut_obj: _coconut_obj._replace(list=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", list=True)), "List the shared cache files."),  #282 (line in Coconut source)
    _flag("", ["share-sanity",], ((lambda _coconut_obj: _coconut_obj._replace(sanity=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", sanity=True)), "Sanity check the shared cache files."),  #283 (line in Coconut source)
    _optional(  #284 (line in Coconut source)
        "",  #285 (line in Coconut source)
        ["share-remove",],  #286 (line in Coconut source)
        "SUBSTRING",  #287 (line in Coconut source)
        lambda x: lambda extras: extras._replace(remove=(*extras.remove, fromMaybe("", x))),  #288 (line in Coconut source)
        "Remove the shared cache keys.")]  #289 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #261 (line in Coconut source)


# Working with flags:


if TYPE_CHECKING:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    def _map_arg(func: _coconut.typing.Callable[[T.Any], T.Any], arg: ArgDescr[T.Any]) -> ArgDescr[T.Any]:  #297 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #297 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(func: _coconut.typing.Callable[[T.Any], T.Any], arg: ArgDescr[T.Any]) -> None:  #297 (line in Coconut source)
        if _coconut.isinstance(arg, _coconut.unhandled_data_type(NoArg, 1)[0] or NoArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(ReqArg, 2)[0] or ReqArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(OptArg, 2)[0] or OptArg):  #297 (line in Coconut source)
            pass  #297 (line in Coconut source)
        else:  #297 (line in Coconut source)
            _coconut.match_must_be_total(arg)  #297 (line in Coconut source)

else:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    @_coconut_match_params('2 func, arg', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "arg": 'ArgDescr[T.Any]', "return": 'ArgDescr[T.Any]'})  #298 (line in Coconut source)
    def _map_arg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #297 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #297 (line in Coconut source)

        if TYPE_CHECKING:  #297 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #297 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #297 (line in Coconut source)
        if not _coconut_match_check_1:  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #299 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #299 (line in Coconut source)
                func = _coconut_sentinel  #299 (line in Coconut source)
                value = _coconut_sentinel  #299 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #299 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #299 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #299 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, NoArg):  #299 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, NoArg, 'NoArg', 1)  # type: _coconut_matched_fields  #299 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #299 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_6[0]  #299 (line in Coconut source)
                        if not _coconut_match_kwargs:  #299 (line in Coconut source)
                            _coconut_match_check_1 = True  #299 (line in Coconut source)
            if _coconut_match_check_1:  #299 (line in Coconut source)
                func = _coconut_match_set_name_func  #299 (line in Coconut source)
                value = _coconut_match_set_name_value  #299 (line in Coconut source)

                return _coconut_tail_call_of(NoArg)(func(value))  #299 (line in Coconut source)

        if not _coconut_match_check_1:  #300 (line in Coconut source)
            if TYPE_CHECKING:  #300 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #300 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #300 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_sentinel  #300 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #300 (line in Coconut source)
                func = _coconut_sentinel  #300 (line in Coconut source)
                get = _coconut_sentinel  #300 (line in Coconut source)
                name = _coconut_sentinel  #300 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #300 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #300 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #300 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, ReqArg):  #300 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, ReqArg, 'ReqArg', 2)  # type: _coconut_matched_fields  #300 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #300 (line in Coconut source)
                        _coconut_match_set_name_get = _coconut_match_temp_8[0]  #300 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_8[1]  #300 (line in Coconut source)
                        if not _coconut_match_kwargs:  #300 (line in Coconut source)
                            _coconut_match_check_1 = True  #300 (line in Coconut source)
            if _coconut_match_check_1:  #300 (line in Coconut source)
                func = _coconut_match_set_name_func  #300 (line in Coconut source)
                get = _coconut_match_set_name_get  #300 (line in Coconut source)
                name = _coconut_match_set_name_name  #300 (line in Coconut source)

                return _coconut_tail_call_of(ReqArg)(_coconut_base_compose(get, (func, 0, False)), name)  #300 (line in Coconut source)

        if not _coconut_match_check_1:  #301 (line in Coconut source)
            if TYPE_CHECKING:  #301 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #301 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #301 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_sentinel  #301 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #301 (line in Coconut source)
                func = _coconut_sentinel  #301 (line in Coconut source)
                get = _coconut_sentinel  #301 (line in Coconut source)
                name = _coconut_sentinel  #301 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #301 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #301 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #301 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, OptArg):  #301 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, OptArg, 'OptArg', 2)  # type: _coconut_matched_fields  #301 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #301 (line in Coconut source)
                        _coconut_match_set_name_get = _coconut_match_temp_10[0]  #301 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_10[1]  #301 (line in Coconut source)
                        if not _coconut_match_kwargs:  #301 (line in Coconut source)
                            _coconut_match_check_1 = True  #301 (line in Coconut source)
            if _coconut_match_check_1:  #301 (line in Coconut source)
                func = _coconut_match_set_name_func  #301 (line in Coconut source)
                get = _coconut_match_set_name_get  #301 (line in Coconut source)
                name = _coconut_match_set_name_name  #301 (line in Coconut source)

                return _coconut_tail_call_of(OptArg)(_coconut_base_compose(get, (func, 0, False)), name)  #301 (line in Coconut source)



        if _coconut_match_check_1 is False:  #297 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_arg:', _coconut_match_args, _coconut_match_kwargs)  #297 (line in Coconut source)




def _tagged(tag: _coconut.typing.Callable[[T.Any], T.Any], descrs: _coconut.typing.Iterable[Option]) -> T.List[Option]:  #304 (line in Coconut source)
    """Flags whose results say where they're from."""  #305 (line in Coconut source)
    return [descr._replace(argDescr=_map_arg((lambda result: (fmap)(tag, result)), descr.argDescr)) for descr in descrs]  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tagged)  #304 (line in Coconut source)


def _without_overlap(users: _coconut.typing.Sequence[Option], descrs: _coconut.typing.Sequence[Option]) -> T.List[Option]:  #309 (line in Coconut source)
    """descrs, without the names that are in users."""  #310 (line in Coconut source)
    _coconut_where_shorts_0 = {c for descr in users for c in descr.short}  #318 (line in Coconut source)
    _coconut_where_longs_0 = {name for descr in users for name in descr.long}  #319 (line in Coconut source)


    return [  #311 (line in Coconut source)
        descr._replace(short=short, long=long) for descr in descrs  #312 (line in Coconut source)
        for short, long in [(  #313 (line in Coconut source)
            "".join((c for c in descr.short if c not in _coconut_where_shorts_0)), [name for name in descr.long if name not in _coconut_where_longs_0]),]  #314 (line in Coconut source)
        if short or long]  #316 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_overlap)  #309 (line in Coconut source)


if TYPE_CHECKING:  #322 (line in Coconut source)
    def _names(short: str, long: _coconut.typing.Sequence[str], arg: ArgDescr[T.Any]) -> T.List[str]:  #322 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #322 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(short: str, long: _coconut.typing.Sequence[str], arg: ArgDescr[T.Any]) -> None:  #322 (line in Coconut source)
        if _coconut.isinstance(arg, _coconut.unhandled_data_type(NoArg, 1)[0] or NoArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(ReqArg, 2)[0] or ReqArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(OptArg, 2)[0] or OptArg):  #322 (line in Coconut source)
            pass  #322 (line in Coconut source)
        else:  #322 (line in Coconut source)
            _coconut.match_must_be_total(arg)  #322 (line in Coconut source)

else:  #322 (line in Coconut source)
    @_coconut_match_params('3 short, long, arg', {"short": 'str', "long": '_coconut.typing.Sequence[str]', "arg": 'ArgDescr[T.Any]', "return": 'T.List[str]'})  #322 (line in Coconut source)
    def _names(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #322 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #322 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #322 (line in Coconut source)

        if TYPE_CHECKING:  #322 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #322 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #322 (line in Coconut source)
        if not _coconut_match_check_2:  #324 (line in Coconut source)
            if TYPE_CHECKING:  #324 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_sentinel  #324 (line in Coconut source)
                _coconut_match_set_name_long = _coconut_sentinel  #324 (line in Coconut source)
                short = _coconut_sentinel  #324 (line in Coconut source)
                long = _coconut_sentinel  #324 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("short" not in _coconut_match_kwargs) and ("long" not in _coconut_match_kwargs):  #324 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_match_args[0]  #324 (line in Coconut source)
                _coconut_match_set_name_long = _coconut_match_args[1]  #324 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, NoArg):  #324 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, NoArg, 'NoArg', 1)  # type: _coconut_matched_fields  #324 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #324 (line in Coconut source)
                        if not _coconut_match_kwargs:  #324 (line in Coconut source)
                            _coconut_match_check_2 = True  #324 (line in Coconut source)
            if _coconut_match_check_2:  #324 (line in Coconut source)
                short = _coconut_match_set_name_short  #324 (line in Coconut source)
                long = _coconut_match_set_name_long  #324 (line in Coconut source)

                return [f"-{c}" for c in short] + [f"--{name}" for name in long]  #324 (line in Coconut source)

        if not _coconut_match_check_2:  #325 (line in Coconut source)
            if TYPE_CHECKING:  #325 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #325 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_sentinel  #325 (line in Coconut source)
                _coconut_match_set_name_long = _coconut_sentinel  #325 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #325 (line in Coconut source)
                short = _coconut_sentinel  #325 (line in Coconut source)
                long = _coconut_sentinel  #325 (line in Coconut source)
                arg = _coconut_sentinel  #325 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("short" not in _coconut_match_kwargs) and ("long" not in _coconut_match_kwargs):  #325 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_match_args[0]  #325 (line in Coconut source)
                _coconut_match_set_name_long = _coconut_match_args[1]  #325 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #325 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, ReqArg):  #325 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, ReqArg, 'ReqArg', 2)  # type: _coconut_matched_fields  #325 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #325 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_14[1]  #325 (line in Coconut source)
                        if not _coconut_match_kwargs:  #325 (line in Coconut source)
                            _coconut_match_check_2 = True  #325 (line in Coconut source)
            if _coconut_match_check_2:  #325 (line in Coconut source)
                short = _coconut_match_set_name_short  #325 (line in Coconut source)
                long = _coconut_match_set_name_long  #325 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #325 (line in Coconut source)

                return [f"-{c} {arg}" for c in short] + [f"--{name}={arg}" for name in long]  #325 (line in Coconut source)

        if not _coconut_match_check_2:  #326 (line in Coconut source)
            if TYPE_CHECKING:  #326 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #326 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_sentinel  #326 (line in Coconut source)
                _coconut_match_set_name_long = _coconut_sentinel  #326 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #326 (line in Coconut source)
                short = _coconut_sentinel  #326 (line in Coconut source)
                long = _coconut_sentinel  #326 (line in Coconut source)
                arg = _coconut_sentinel  #326 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("short" not in _coconut_match_kwargs) and ("long" not in _coconut_match_kwargs):  #326 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_match_args[0]  #326 (line in Coconut source)
                _coconut_match_set_name_long = _coconut_match_args[1]  #326 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #326 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, OptArg):  #326 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, OptArg, 'OptArg', 2)  # type: _coconut_matched_fields  #326 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #326 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_16[1]  #326 (line in Coconut source)
                        if not _coconut_match_kwargs:  #326 (line in Coconut source)
                            _coconut_match_check_2 = True  #326 (line in Coconut source)
            if _coconut_match_check_2:  #326 (line in Coconut source)
                short = _coconut_match_set_name_short  #326 (line in Coconut source)
                long = _coconut_match_set_name_long  #326 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #326 (line in Coconut source)

                return [f"-{c}[{arg}]" for c in short] + [f"--{name}[={arg}]" for name in long]  #326 (line in Coconut source)



        if _coconut_match_check_2 is False:  #322 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _names:', _coconut_match_args, _coconut_match_kwargs)  #322 (line in Coconut source)




def _shown_descr(descr: Option) -> T.List[str]:  #329 (line in Coconut source)
    _coconut_where_names_0 = ", ".join(_names(descr.short, descr.long, descr.argDescr))  #333 (line in Coconut source)


    return (  #330 (line in Coconut source)
        [f"  {_coconut_where_names_0:<28}{descr.description}",] if len(_coconut_where_names_0) <= 26 else [f"  {_coconut_where_names_0}", " " * 30 + descr.description])  #331 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_descr)  #329 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def _by_name(descr: Option) -> str:  #336 (line in Coconut source)
    return _coconut_tail_call_of((descr.long[0] if descr.long else descr.short).removeprefix)("no-")  #336 (line in Coconut source)


# Running:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_name)  #336 (line in Coconut source)


def _color(color: Color, text: str) -> str:  #342 (line in Coconut source)
    return setSGRCode([SetColor(Foreground(), Vivid(), color),]) + text + setSGRCode([Reset(),])  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_color)  #342 (line in Coconut source)


if TYPE_CHECKING:  #346 (line in Coconut source)
    def _message_color(level: Verbosity) -> _coconut.typing.Callable[[str], str]:  #346 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #346 (line in Coconut source)
else:  #346 (line in Coconut source)
    @_coconut_match_params('1 level', {"level": 'Verbosity', "return": '_coconut.typing.Callable[[str], str]'})  #346 (line in Coconut source)
    def _message_color(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #346 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #346 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #346 (line in Coconut source)

        if TYPE_CHECKING:  #346 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #346 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #346 (line in Coconut source)
        if not _coconut_match_check_3:  #348 (line in Coconut source)
            if _coconut_match_args_len == 1:  #348 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #348 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Silent):  #348 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Silent, 'Silent', 0)  # type: _coconut_matched_fields  #348 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #348 (line in Coconut source)
                        if not _coconut_match_kwargs:  #348 (line in Coconut source)
                            _coconut_match_check_3 = True  #348 (line in Coconut source)
            if _coconut_match_check_3:  #348 (line in Coconut source)

                return ident  #348 (line in Coconut source)

        if not _coconut_match_check_3:  #349 (line in Coconut source)
            if TYPE_CHECKING:  #349 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #349 (line in Coconut source)
            if _coconut_match_args_len == 1:  #349 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #349 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Error):  #349 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Error, 'Error', 0)  # type: _coconut_matched_fields  #349 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #349 (line in Coconut source)
                        if not _coconut_match_kwargs:  #349 (line in Coconut source)
                            _coconut_match_check_3 = True  #349 (line in Coconut source)
            if _coconut_match_check_3:  #349 (line in Coconut source)

                return _coconut_partial(_color, Red())  #349 (line in Coconut source)

        if not _coconut_match_check_3:  #350 (line in Coconut source)
            if TYPE_CHECKING:  #350 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #350 (line in Coconut source)
            if _coconut_match_args_len == 1:  #350 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #350 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Warn):  #350 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Warn, 'Warn', 0)  # type: _coconut_matched_fields  #350 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #350 (line in Coconut source)
                        if not _coconut_match_kwargs:  #350 (line in Coconut source)
                            _coconut_match_check_3 = True  #350 (line in Coconut source)
            if _coconut_match_check_3:  #350 (line in Coconut source)

                return _coconut_partial(_color, Yellow())  #350 (line in Coconut source)

        if not _coconut_match_check_3:  #351 (line in Coconut source)
            if TYPE_CHECKING:  #351 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #351 (line in Coconut source)
            if _coconut_match_args_len == 1:  #351 (line in Coconut source)
                if not _coconut_match_kwargs:  #351 (line in Coconut source)
                    _coconut_match_check_3 = True  #351 (line in Coconut source)
            if _coconut_match_check_3:  #351 (line in Coconut source)

                return _coconut_partial(_color, Blue())  #351 (line in Coconut source)



        if _coconut_match_check_3 is False:  #346 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _message_color:', _coconut_match_args, _coconut_match_kwargs)  #346 (line in Coconut source)




@_coconut_tco  #354 (line in Coconut source)
def _in_color(opts: ShakeOptions) -> ShakeOptions:  #354 (line in Coconut source)
    _coconut_where_output_0 = opts.shakeOutput  #359 (line in Coconut source)


    if not opts.shakeColor:  #356 (line in Coconut source)
        return opts  #356 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(shakeOutput=(lambda level, msg: _coconut_where_output_0(level, _message_color(level)(msg))))  #357 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_color)  #354 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def shakeArgs(opts: ShakeOptions, rules: Rules[T.Any]) -> IO[Unit]:  #362 (line in Coconut source)
    """
    shakeArgs :: ShakeOptions -> Rules () -> IO ()
    -- a whole build program: its command line has what to build, if not what
    --  the rules want, and flags that change opts (--help says which)
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(shakeArgsWith)(opts, [], lambda _, targets: pure(Just(_rules_for(rules, targets))))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeArgs)  #362 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def _rules_for(rules: Rules[T.Any], targets: _coconut.typing.Sequence[str]) -> Rules[T.Any]:  #371 (line in Coconut source)
    if targets:  #372 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(want(targets), withoutActions(rules))  #372 (line in Coconut source)
    return rules  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rules_for)  #371 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #375 (line in Coconut source)

@_coconut_tco  #375 (line in Coconut source)
def shakeArgsWith(  #375 (line in Coconut source)
    opts: ShakeOptions, flags: _coconut.typing.Sequence[Option[Either[str, _coconut_typevar_A_5]]], act: _coconut.typing.Callable[[T.List[_coconut_typevar_A_5], T.List[str]], IO[Maybe[Rules[T.Any]]]]  #376 (line in Coconut source)
    ) -> IO[Unit]:  #377 (line in Coconut source)
    """
    shakeArgsWith :: ShakeOptions -> [OptDescr (Either String a)] -> ([a] -> [String] -> IO (Maybe (Rules ()))) -> IO ()
    -- shakeArgs, with more flags: act gets the ones that were given (or a
    --  flag gives a Left, with an error) and the targets, and gives the rules,
    --  or Nothing if there's nothing to build
    """  #383 (line in Coconut source)
    return _coconut_tail_call_of(shakeArgsOptionsWith)(opts, flags, lambda changed, given, targets:  #384 (line in Coconut source)
        ((fmap)(_coconut_lambda_partial(fmap, lambda rules: (changed, rules)), act(given, targets))))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeArgsWith)  #375 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #389 (line in Coconut source)

@_coconut_tco  #389 (line in Coconut source)
def shakeArgsOptionsWith(  #389 (line in Coconut source)
    opts: ShakeOptions,  #390 (line in Coconut source)
    flags: _coconut.typing.Sequence[Option[Either[str, _coconut_typevar_A_6]]],  #391 (line in Coconut source)
    act: _coconut.typing.Callable[[ShakeOptions, T.List[_coconut_typevar_A_6], T.List[str]], IO[Maybe[(_coconut.typing.Tuple[ShakeOptions, Rules[T.Any]])]]],  #392 (line in Coconut source)
    ) -> IO[Unit]:  #393 (line in Coconut source)
    """
    shakeArgsOptionsWith :: ShakeOptions -> [OptDescr (Either String a)] -> (ShakeOptions -> [a] -> [String] -> IO (Maybe (ShakeOptions, Rules ()))) -> IO ()
    -- shakeArgsWith, where act can also change the options
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(getArgs.__bind__)(lambda args: _with_args(opts, flags, act, args))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeArgsOptionsWith)  #389 (line in Coconut source)


class _coconut_union__From(_coconut.union_base):  #401 (line in Coconut source)
    __slots__ = ()  #401 (line in Coconut source)
    if TYPE_CHECKING:  #401 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_User], _coconut.typing.Type[_Shake], _coconut.typing.Type[_Extra]], ...]]'  #401 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__From]]'  #401 (line in Coconut source)
    else:  #401 (line in Coconut source)
        _coconut_union_variants = ('_User', '_Shake', '_Extra')  #401 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_From'))(_coconut_union__From)  #401 (line in Coconut source)
class _User(_coconut_union__From, _coconut.typing.NamedTuple("_User", [("value", 'T.Any')]), _coconut.union_variant):  #402 (line in Coconut source)
    __slots__ = ()  #402 (line in Coconut source)
    _coconut_is_data = True  #402 (line in Coconut source)
    __match_args__ = ('value',)  #402 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #402 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #402 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #402 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #402 (line in Coconut source)
    def __eq__(self, other):  #402 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #402 (line in Coconut source)
    def __hash__(self):  #402 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #402 (line in Coconut source)
    if not TYPE_CHECKING:  #402 (line in Coconut source)
        value: T.Any  #402 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #402 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #402 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #402 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #402 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #402 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #402 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #402 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #402 (line in Coconut source)
class _Shake(_coconut_union__From, _coconut.typing.NamedTuple("_Shake", [("change", '_Change')]), _coconut.union_variant):  #403 (line in Coconut source)
    __slots__ = ()  #403 (line in Coconut source)
    _coconut_is_data = True  #403 (line in Coconut source)
    __match_args__ = ('change',)  #403 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #403 (line in Coconut source)
    def __eq__(self, other):  #403 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #403 (line in Coconut source)
    def __hash__(self):  #403 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #403 (line in Coconut source)
    if not TYPE_CHECKING:  #403 (line in Coconut source)
        change: _Change  #403 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #403 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #403 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #403 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #403 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #403 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (change,) = _coconut.data_field_getters(1)  #403 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #403 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('change',))  #403 (line in Coconut source)
class _Extra(_coconut_union__From, _coconut.typing.NamedTuple("_Extra", [("change", '_coconut.typing.Callable[[_Extras], _Extras]')]), _coconut.union_variant):  #404 (line in Coconut source)
    __slots__ = ()  #404 (line in Coconut source)
    _coconut_is_data = True  #404 (line in Coconut source)
    __match_args__ = ('change',)  #404 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #404 (line in Coconut source)
    def __eq__(self, other):  #404 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #404 (line in Coconut source)
    def __hash__(self):  #404 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #404 (line in Coconut source)
    if not TYPE_CHECKING:  #404 (line in Coconut source)
        change: _coconut.typing.Callable[[_Extras], _Extras]  #404 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #404 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #404 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #404 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #404 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #404 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (change,) = _coconut.data_field_getters(1)  #404 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #404 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('change',))  #404 (line in Coconut source)


if TYPE_CHECKING:  #401 (line in Coconut source)
    _From = _User | _Shake | _Extra  #401 (line in Coconut source)
else:  #401 (line in Coconut source)
    _coconut_union__From.__union_variants__ = (_User, _Shake, _Extra)  #401 (line in Coconut source)
    _coconut_union__From.__union__ = _coconut_union__From  #401 (line in Coconut source)
    _From = _coconut_union__From  #401 (line in Coconut source)

@_coconut_tco  #407 (line in Coconut source)
def _with_args(opts: ShakeOptions, users: _coconut.typing.Sequence[Option], act: T.Any, args: _coconut.typing.Sequence[str]) -> IO[Unit]:  #407 (line in Coconut source)
    ours = _without_overlap(  #408 (line in Coconut source)
        users, sorted([*_tagged(_Shake, shakeOptDescrs), *_tagged(_Extra, _extra_descrs)], key=_by_name))  #409 (line in Coconut source)
    found, targets, errors = getOpt(Permute(), [*ours, *_tagged(_User, users)], args)  #411 (line in Coconut source)
    flags = [flag.x for flag in found if (isinstance)(flag, Right)]  #412 (line in Coconut source)
    extras = reduce(lambda x, flag: flag.change(x), (flag for flag in flags if (isinstance)(flag, _Extra)), _Extras())  #413 (line in Coconut source)
    changed = reduce(lambda x, flag: flag.change(x), (flag for flag in flags if (isinstance)(flag, _Shake)), opts)  #414 (line in Coconut source)
    shared = _ensure_share(changed) if extras.list or extras.sanity or extras.remove else changed  #415 (line in Coconut source)
    return _coconut_tail_call_of(_start)(  #416 (line in Coconut source)
        _Invocation(opts, _in_color(shared), shared, extras, ours, users, act),  #417 (line in Coconut source)
        [flag.value for flag in flags if (isinstance)(flag, _User)],  #418 (line in Coconut source)
        targets,  #419 (line in Coconut source)
        [flag.x for flag in found if (isinstance)(flag, Left)] + errors)  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_args)  #407 (line in Coconut source)


class _Invocation(_coconut.typing.NamedTuple("_Invocation", [("before", 'ShakeOptions'), ("opts", 'ShakeOptions'), ("plain", 'ShakeOptions'), ("extras", '_Extras'), ("ours", 'T.List[Option]'), ("users", '_coconut.typing.Sequence[Option]'), ("act", 'T.Any')])):  #424 (line in Coconut source)
    """The program and its flags."""  #434 (line in Coconut source)


    __slots__ = ()  #424 (line in Coconut source)
    _coconut_is_data = True  #424 (line in Coconut source)
    __match_args__ = ('before', 'opts', 'plain', 'extras', 'ours', 'users', 'act')  #424 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #424 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #424 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #424 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #424 (line in Coconut source)
    def __eq__(self, other):  #424 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #424 (line in Coconut source)
    def __hash__(self):  #424 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #424 (line in Coconut source)
    if not TYPE_CHECKING:  #424 (line in Coconut source)
        before: ShakeOptions  #424 (line in Coconut source)
        opts: ShakeOptions  #424 (line in Coconut source)
        plain: ShakeOptions  #424 (line in Coconut source)
        extras: _Extras  #424 (line in Coconut source)
        ours: T.List[Option]  #424 (line in Coconut source)
        users: _coconut.typing.Sequence[Option]  #424 (line in Coconut source)
        act: T.Any  #424 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #424 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #424 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #424 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #424 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #424 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, opts, plain, extras, ours, users, act,) = _coconut.data_field_getters(7)  #424 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #424 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'opts', 'plain', 'extras', 'ours', 'users', 'act'))  #424 (line in Coconut source)

@_coconut_tco  #437 (line in Coconut source)
def _say(opts: ShakeOptions, level: Verbosity, msg: str) -> IO[Unit]:  #437 (line in Coconut source)
    return _coconut_tail_call_of(when)(fromEnum(opts.shakeVerbosity) >= fromEnum(level), opts.shakeOutput(level, msg))  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_say)  #437 (line in Coconut source)


if TYPE_CHECKING:  #441 (line in Coconut source)
    @_coconut_tco  #441 (line in Coconut source)
    def _start(program: _Invocation, given: T.List[T.Any], targets: T.List[str], errors: T.List[str]) -> IO[Unit]:  #441 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #441 (line in Coconut source)
else:  #441 (line in Coconut source)
    @_coconut_tco  #441 (line in Coconut source)
    @_coconut_match_params('0 program, given, targets, errors', {"program": '_Invocation', "given": 'T.List[T.Any]', "targets": 'T.List[str]', "errors": 'T.List[str]', "return": 'IO[Unit]'})  #442 (line in Coconut source)
    def _start(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #441 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #441 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #441 (line in Coconut source)

        if TYPE_CHECKING:  #441 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #441 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #441 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #441 (line in Coconut source)
        if not _coconut_match_check_4:  #443 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #443 (line in Coconut source)
            if TYPE_CHECKING:  #443 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_sentinel  #443 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_sentinel  #443 (line in Coconut source)
                program = _coconut_sentinel  #443 (line in Coconut source)
                errors = _coconut_sentinel  #443 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("program" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("errors" in _coconut_match_kwargs)):  #443 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_args[0]  #443 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("errors")  #443 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_23  #443 (line in Coconut source)
                if not _coconut_match_kwargs:  #443 (line in Coconut source)
                    _coconut_match_check_4 = True  #443 (line in Coconut source)
            if _coconut_match_check_4:  #443 (line in Coconut source)
                program = _coconut_match_set_name_program  #443 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #443 (line in Coconut source)
                if errors:  #443 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))((seqM)(  #444 (line in Coconut source)
                        _say(  #445 (line in Coconut source)
                            program.plain, Error(), "\n".join((f"shake: {line}" for line in "\n".join(errors).splitlines() if line))),  #446 (line in Coconut source)
                        _show_help(program, False)), exitFailure)  #448 (line in Coconut source)
                else:  #443 (line in Coconut source)
                    _coconut_match_check_4 = False  #443 (line in Coconut source)

        if not _coconut_match_check_4:  #450 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #450 (line in Coconut source)
            if TYPE_CHECKING:  #450 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #450 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_sentinel  #450 (line in Coconut source)
                program = _coconut_sentinel  #450 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("program" not in _coconut_match_kwargs):  #450 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_args[0]  #450 (line in Coconut source)
                if not _coconut_match_kwargs:  #450 (line in Coconut source)
                    _coconut_match_check_4 = True  #450 (line in Coconut source)
            if _coconut_match_check_4:  #450 (line in Coconut source)
                program = _coconut_match_set_name_program  #450 (line in Coconut source)
                if program.extras.help:  #450 (line in Coconut source)

                    return _coconut_tail_call_of(_show_help)(program, True)  #450 (line in Coconut source)
                else:  #450 (line in Coconut source)
                    _coconut_match_check_4 = False  #450 (line in Coconut source)

        if not _coconut_match_check_4:  #451 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #451 (line in Coconut source)
            if TYPE_CHECKING:  #451 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #451 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_sentinel  #451 (line in Coconut source)
                program = _coconut_sentinel  #451 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("program" not in _coconut_match_kwargs):  #451 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_args[0]  #451 (line in Coconut source)
                if not _coconut_match_kwargs:  #451 (line in Coconut source)
                    _coconut_match_check_4 = True  #451 (line in Coconut source)
            if _coconut_match_check_4:  #451 (line in Coconut source)
                program = _coconut_match_set_name_program  #451 (line in Coconut source)
                if program.extras.version:  #451 (line in Coconut source)

                    return _coconut_tail_call_of(_say)(program.plain, Info(), "Shake build system, version 0.19.9 (in Coconut)")  #452 (line in Coconut source)
                else:  #451 (line in Coconut source)
                    _coconut_match_check_4 = False  #451 (line in Coconut source)

        if not _coconut_match_check_4:  #453 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #453 (line in Coconut source)
            if TYPE_CHECKING:  #453 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #453 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_sentinel  #453 (line in Coconut source)
                _coconut_match_set_name_given = _coconut_sentinel  #453 (line in Coconut source)
                _coconut_match_set_name_targets = _coconut_sentinel  #453 (line in Coconut source)
                program = _coconut_sentinel  #453 (line in Coconut source)
                given = _coconut_sentinel  #453 (line in Coconut source)
                targets = _coconut_sentinel  #453 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("program" not in _coconut_match_kwargs) and ("given" not in _coconut_match_kwargs) and ("targets" not in _coconut_match_kwargs):  #453 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_args[0]  #453 (line in Coconut source)
                _coconut_match_set_name_given = _coconut_match_args[1]  #453 (line in Coconut source)
                _coconut_match_set_name_targets = _coconut_match_args[2]  #453 (line in Coconut source)
                if not _coconut_match_kwargs:  #453 (line in Coconut source)
                    _coconut_match_check_4 = True  #453 (line in Coconut source)
            if _coconut_match_check_4:  #453 (line in Coconut source)
                program = _coconut_match_set_name_program  #453 (line in Coconut source)
                given = _coconut_match_set_name_given  #453 (line in Coconut source)
                targets = _coconut_match_set_name_targets  #453 (line in Coconut source)

                return _coconut_tail_call_of(_build)(program, given, targets)  #453 (line in Coconut source)



        if _coconut_match_check_4 is False:  #441 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _start:', _coconut_match_args, _coconut_match_kwargs)  #441 (line in Coconut source)




def _changed_fields(before: ShakeOptions, after: ShakeOptions) -> T.List[str]:  #456 (line in Coconut source)
    return [f"  - {name}: {old} => {new}"  #457 (line in Coconut source)
        for name, old, new in zip(ShakeOptions._fields, before, after)  #458 (line in Coconut source)
        if old != new and not callable(new)]  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed_fields)  #456 (line in Coconut source)


@do  #463 (line in Coconut source)
async def _show_help(program: _Invocation, long: bool) -> IO[Unit]:  #464 (line in Coconut source)
    name = await getProgName  #465 (line in Coconut source)
    targets, suffix = await (  #466 (line in Coconut source)
        catch(_help_targets(program), _coconut_partial(_no_targets, program)) if long else pure(([], [])))  #467 (line in Coconut source)
    changes = _changed_fields(program.before, program.opts) if long else []  #469 (line in Coconut source)

    def section(title: str, lines: T.List[str]) -> T.List[str]:  #471 (line in Coconut source)
        return (["", *([title,] if title else []), *lines] if lines else [])  #472 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(section, None, lambda: {"str": lambda: str, "T": lambda: T})  #471 (line in Coconut source)


    return program.plain.shakeOutput(Error(), "\n".join([  #475 (line in Coconut source)
        f"Usage: {name} [options] [target] ...",  #476 (line in Coconut source)
        *section("Standard options:" if program.users else "Options:", list(flatten(map(_shown_descr, program.ours)))),  #477 (line in Coconut source)
        *section("Extra options:", list(flatten(map(_shown_descr, program.users)))),  #478 (line in Coconut source)
        *section("Changed ShakeOptions:", changes),  #479 (line in Coconut source)
        *section("Targets:", targets),  #480 (line in Coconut source)
        *section("", suffix)]))  #481 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_help)  #463 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def _no_targets(program: _Invocation, exc: SomeException) -> IO[(_coconut.typing.Tuple[T.List[str], T.List[str]])]:  #485 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: ([], []), _say(program.plain, Info(), f"Failure to collect targets: {exc}"))  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_targets)  #485 (line in Coconut source)


@do  #489 (line in Coconut source)
async def _help_targets(program: _Invocation) -> IO[(_coconut.typing.Tuple[T.List[str], T.List[str]])]:  #490 (line in Coconut source)
    found = await program.act(program.opts, [], [])  #491 (line in Coconut source)
    _coconut_match_to_0 = found  #492 (line in Coconut source)
    _coconut_match_check_5 = False  #492 (line in Coconut source)
    if TYPE_CHECKING:  #492 (line in Coconut source)
        _coconut_match_set_name_rules = _coconut_sentinel  #492 (line in Coconut source)
        rules = _coconut_sentinel  #492 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just):  #492 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #492 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #492 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_temp_24[0]  #492 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2):  #492 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_25[1]  #492 (line in Coconut source)
                _coconut_match_check_5 = True  #492 (line in Coconut source)
    if _coconut_match_check_5:  #492 (line in Coconut source)
        rules = _coconut_match_set_name_rules  #492 (line in Coconut source)
    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #492 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Just((_, rules)) in found:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #492 (line in Coconut source)
    if _coconut_match_check_5:  #492 (line in Coconut source)
        targets = await getTargets(program.opts, rules)  #493 (line in Coconut source)
        suffix = await getHelpSuffix(program.opts, rules)  #494 (line in Coconut source)
        return pure(([f"  - {name}{maybe('', lambda doc: f' - {doc}', doc)}" for name, doc in targets], suffix))  #495 (line in Coconut source)
    return pure(([], []))  #496 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_help_targets)  #489 (line in Coconut source)


if TYPE_CHECKING:  #499 (line in Coconut source)
    @_coconut_tco  #499 (line in Coconut source)
    def _rules_of(extras: _Extras, rules: Rules[T.Any]) -> Rules[T.Any]:  #499 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #499 (line in Coconut source)
else:  #499 (line in Coconut source)
    @_coconut_tco  #499 (line in Coconut source)
    @_coconut_match_params('0 extras, rules', {"extras": '_Extras', "rules": 'Rules[T.Any]', "return": 'Rules[T.Any]'})  #500 (line in Coconut source)
    def _rules_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #499 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #499 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #499 (line in Coconut source)

        if TYPE_CHECKING:  #499 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #499 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #499 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #499 (line in Coconut source)
        if not _coconut_match_check_6:  #501 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #501 (line in Coconut source)
            if TYPE_CHECKING:  #501 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_sentinel  #501 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_sentinel  #501 (line in Coconut source)
                extras = _coconut_sentinel  #501 (line in Coconut source)
                rules = _coconut_sentinel  #501 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("extras" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rules" in _coconut_match_kwargs)):  #501 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("extras")  #501 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rules")  #501 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_match_temp_26  #501 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_27  #501 (line in Coconut source)
                if not _coconut_match_kwargs:  #501 (line in Coconut source)
                    _coconut_match_check_6 = True  #501 (line in Coconut source)
            if _coconut_match_check_6:  #501 (line in Coconut source)
                extras = _coconut_match_set_name_extras  #501 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #501 (line in Coconut source)
                if not extras.build:  #501 (line in Coconut source)

                    return _coconut_tail_call_of(withoutActions)(rules)  #501 (line in Coconut source)
                else:  #501 (line in Coconut source)
                    _coconut_match_check_6 = False  #501 (line in Coconut source)

        if not _coconut_match_check_6:  #502 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #502 (line in Coconut source)
            if TYPE_CHECKING:  #502 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #502 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_sentinel  #502 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_sentinel  #502 (line in Coconut source)
                extras = _coconut_sentinel  #502 (line in Coconut source)
                rules = _coconut_sentinel  #502 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("extras" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rules" in _coconut_match_kwargs)):  #502 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("extras")  #502 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rules")  #502 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_match_temp_28  #502 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_29  #502 (line in Coconut source)
                if not _coconut_match_kwargs:  #502 (line in Coconut source)
                    _coconut_match_check_6 = True  #502 (line in Coconut source)
            if _coconut_match_check_6:  #502 (line in Coconut source)
                extras = _coconut_match_set_name_extras  #502 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #502 (line in Coconut source)
                if extras.list or extras.sanity or extras.remove:  #502 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(  #506 (line in Coconut source)
                        action((  #502 (line in Coconut source)
                        seqM)(  #505 (line in Coconut source)
                        (seqM)(  #504 (line in Coconut source)
                        (actionShareRemove(extras.remove) if extras.remove else pure(())),  #503 (line in Coconut source)
                        (actionShareList if extras.list else pure(()))),  #504 (line in Coconut source)
                        (actionShareSanity if extras.sanity else pure(())))),  #505 (line in Coconut source)
                        withoutActions(rules))  #506 (line in Coconut source)
                else:  #502 (line in Coconut source)
                    _coconut_match_check_6 = False  #502 (line in Coconut source)

        if not _coconut_match_check_6:  #507 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #507 (line in Coconut source)
            if TYPE_CHECKING:  #507 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #507 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_sentinel  #507 (line in Coconut source)
                rules = _coconut_sentinel  #507 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rules" in _coconut_match_kwargs)):  #507 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rules")  #507 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_30  #507 (line in Coconut source)
                if not _coconut_match_kwargs:  #507 (line in Coconut source)
                    _coconut_match_check_6 = True  #507 (line in Coconut source)
            if _coconut_match_check_6:  #507 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #507 (line in Coconut source)

                return rules  #507 (line in Coconut source)



        if _coconut_match_check_6 is False:  #499 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rules_of:', _coconut_match_args, _coconut_match_kwargs)  #499 (line in Coconut source)




@_coconut_tco  #510 (line in Coconut source)
def _build(program: _Invocation, given: T.List[T.Any], targets: T.List[str]) -> IO[Unit]:  #510 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(when(program.extras.sleep, sleep(1)), maybe(  #511 (line in Coconut source)
        ident, _coconut_partial(_coconut_partial, withCurrentDirectory), program.extras.directory  #512 (line in Coconut source)
        )(_build_here(program, given, targets)))  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build)  #510 (line in Coconut source)


@do  #516 (line in Coconut source)
async def _build_here(program: _Invocation, given: T.List[T.Any], targets: T.List[str]) -> IO[Unit]:  #517 (line in Coconut source)
    if program.extras.print_directory:  #518 (line in Coconut source)
        await IO(_working_directory).__bind__(  #519 (line in Coconut source)
            lambda path: _say(program.plain, Info(), f"shake: In directory `{path}'"))  #520 (line in Coconut source)
    found = await program.act(program.opts, given, targets)  #522 (line in Coconut source)
    _coconut_match_to_1 = found  #523 (line in Coconut source)
    _coconut_match_check_7 = False  #523 (line in Coconut source)
    if TYPE_CHECKING:  #523 (line in Coconut source)
        _coconut_match_set_name_opts = _coconut_sentinel  #523 (line in Coconut source)
        _coconut_match_set_name_rules = _coconut_sentinel  #523 (line in Coconut source)
        opts = _coconut_sentinel  #523 (line in Coconut source)
        rules = _coconut_sentinel  #523 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, Just):  #523 (line in Coconut source)
        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #523 (line in Coconut source)
        if _coconut_match_temp_31 is not None:  #523 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_temp_31[0]  #523 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 2):  #523 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_32[0]  #523 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_32[1]  #523 (line in Coconut source)
                _coconut_match_check_7 = True  #523 (line in Coconut source)
    if _coconut_match_check_7:  #523 (line in Coconut source)
        opts = _coconut_match_set_name_opts  #523 (line in Coconut source)
        rules = _coconut_match_set_name_rules  #523 (line in Coconut source)
    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #523 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Just((opts, rules)) in found:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #523 (line in Coconut source)
    if _coconut_match_check_7:  #523 (line in Coconut source)
        seconds, result = await duration(try_(shake(opts, _rules_of(program.extras, rules))))  #525 (line in Coconut source)
        return _finish(opts._replace(shakeOutput=program.plain.shakeOutput), program.extras, seconds, result)  #526 (line in Coconut source)
    return pure(())  #527 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build_here)  #516 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def _working_directory() -> str:  #530 (line in Coconut source)
    import os  #531 (line in Coconut source)
    return _coconut_tail_call_of(os.getcwd)()  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_working_directory)  #530 (line in Coconut source)


if TYPE_CHECKING:  #535 (line in Coconut source)
    @_coconut_tco  #535 (line in Coconut source)
    def _finish(opts: ShakeOptions, extras: _Extras, seconds: float, result: Either[BaseException, Unit]) -> IO[Unit]:  #535 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #535 (line in Coconut source)
else:  #535 (line in Coconut source)
    @_coconut_tco  #535 (line in Coconut source)
    @_coconut_match_params('0 opts, extras, seconds, result', {"opts": 'ShakeOptions', "extras": '_Extras', "seconds": 'float', "result": 'Either[BaseException, Unit]', "return": 'IO[Unit]'})  #536 (line in Coconut source)
    def _finish(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #535 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #535 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #535 (line in Coconut source)

        if TYPE_CHECKING:  #535 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #535 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #535 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #535 (line in Coconut source)
        if not _coconut_match_check_8:  #537 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #537 (line in Coconut source)
            if TYPE_CHECKING:  #537 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #537 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_sentinel  #537 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #537 (line in Coconut source)
                opts = _coconut_sentinel  #537 (line in Coconut source)
                extras = _coconut_sentinel  #537 (line in Coconut source)
                result = _coconut_sentinel  #537 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("opts" not in _coconut_match_kwargs) and ("extras" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("result" in _coconut_match_kwargs)):  #537 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #537 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_match_args[1]  #537 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("result")  #537 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_33  #537 (line in Coconut source)
                if not _coconut_match_kwargs:  #537 (line in Coconut source)
                    _coconut_match_check_8 = True  #537 (line in Coconut source)
            if _coconut_match_check_8:  #537 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #537 (line in Coconut source)
                extras = _coconut_match_set_name_extras  #537 (line in Coconut source)
                result = _coconut_match_set_name_result  #537 (line in Coconut source)
                if fromEnum(opts.shakeVerbosity) < fromEnum(Info()) or not extras.time:  #537 (line in Coconut source)

                    return _coconut_tail_call_of(either)(throwIO, pure, result)  #538 (line in Coconut source)
                else:  #537 (line in Coconut source)
                    _coconut_match_check_8 = False  #537 (line in Coconut source)

        if not _coconut_match_check_8:  #539 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #539 (line in Coconut source)
            if TYPE_CHECKING:  #539 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #539 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_sentinel  #539 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #539 (line in Coconut source)
                extras = _coconut_sentinel  #539 (line in Coconut source)
                exc = _coconut_sentinel  #539 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("extras" not in _coconut_match_kwargs):  #539 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_match_args[1]  #539 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[3]  #539 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Left):  #539 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Left, 'Left', 1)  # type: _coconut_matched_fields  #539 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #539 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_35[0]  #539 (line in Coconut source)
                        if not _coconut_match_kwargs:  #539 (line in Coconut source)
                            _coconut_match_check_8 = True  #539 (line in Coconut source)
            if _coconut_match_check_8:  #539 (line in Coconut source)
                extras = _coconut_match_set_name_extras  #539 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #539 (line in Coconut source)
                if extras.exception:  #539 (line in Coconut source)

                    return _coconut_tail_call_of(throwIO)(exc)  #539 (line in Coconut source)
                else:  #539 (line in Coconut source)
                    _coconut_match_check_8 = False  #539 (line in Coconut source)

        if not _coconut_match_check_8:  #540 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #540 (line in Coconut source)
            if TYPE_CHECKING:  #540 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #540 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #540 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #540 (line in Coconut source)
                opts = _coconut_sentinel  #540 (line in Coconut source)
                exc = _coconut_sentinel  #540 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("opts" not in _coconut_match_kwargs):  #540 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #540 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[3]  #540 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Left):  #540 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Left, 'Left', 1)  # type: _coconut_matched_fields  #540 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #540 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_37[0]  #540 (line in Coconut source)
                        if not _coconut_match_kwargs:  #540 (line in Coconut source)
                            _coconut_match_check_8 = True  #540 (line in Coconut source)
            if _coconut_match_check_8:  #540 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #540 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #540 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(_say(opts, Error(), _color(Red(), str(exc)) if opts.shakeColor else str(exc)), exitFailure)  #541 (line in Coconut source)

        if not _coconut_match_check_8:  #542 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #542 (line in Coconut source)
            if TYPE_CHECKING:  #542 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #542 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_sentinel  #542 (line in Coconut source)
                _coconut_match_set_name_seconds = _coconut_sentinel  #542 (line in Coconut source)
                opts = _coconut_sentinel  #542 (line in Coconut source)
                seconds = _coconut_sentinel  #542 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("opts" not in _coconut_match_kwargs) and ("seconds" not in _coconut_match_kwargs):  #542 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #542 (line in Coconut source)
                _coconut_match_set_name_seconds = _coconut_match_args[2]  #542 (line in Coconut source)
                if not _coconut_match_kwargs:  #542 (line in Coconut source)
                    _coconut_match_check_8 = True  #542 (line in Coconut source)
            if _coconut_match_check_8:  #542 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #542 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #542 (line in Coconut source)

                _coconut_where_text_0 = f"Build completed in {showDuration(seconds)}"  #543 (line in Coconut source)


                return _coconut_tail_call_of(_say)(opts, Info(), _color(Green(), _coconut_where_text_0) if opts.shakeColor else _coconut_where_text_0)  #542 (line in Coconut source)


        if _coconut_match_check_8 is False:  #535 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finish:', _coconut_match_args, _coconut_match_kwargs)  #535 (line in Coconut source)




__all__ = [  #546 (line in Coconut source)
    "shakeOptDescrs",  #547 (line in Coconut source)
    "shakeArgs",  #548 (line in Coconut source)
    "shakeArgsWith",  #549 (line in Coconut source)
    "shakeArgsOptionsWith"]  #550 (line in Coconut source)
