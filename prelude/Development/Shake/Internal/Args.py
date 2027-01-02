#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4ac6af2c

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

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



class _Extras(_coconut.NamedTuple("_Extras", [("directory", 'Maybe[str]'), ("print_directory", 'bool'), ("help", 'bool'), ("version", 'bool'), ("sleep", 'bool'), ("time", 'bool'), ("exception", 'bool'), ("build", 'bool'), ("list", 'bool'), ("sanity", 'bool'), ("remove", 'T.Tuple[str, ...]')])):  #88 (line in Coconut source)
    """What to do that ShakeOptions doesn't say."""  #101 (line in Coconut source)


    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('directory', 'print_directory', 'help', 'version', 'sleep', 'time', 'exception', 'build', 'list', 'sanity', 'remove')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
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

@_coconut_tco  #110 (line in Coconut source)
def _flag(  #104 (line in Coconut source)
    short: str,  #105 (line in Coconut source)
    long: _coconut.typing.Sequence[str],  #106 (line in Coconut source)
    value: _coconut_typevar_A_0,  #107 (line in Coconut source)
    description: str  #108 (line in Coconut source)
    ) -> Option[Either[str, _coconut_typevar_A_0]]:  #109 (line in Coconut source)
    return _coconut_tail_call_of(Option)(short, long, NoArg(Right(value)), description)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flag)  #104 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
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

@_coconut_tco  #130 (line in Coconut source)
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
    if text.isdecimal() and int(text) >= least:  #134 (line in Coconut source)
        return _coconut_tail_call_of(Right)(func(int(text)))  #134 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"the `--{flag}' option requires a number, {least} or above")  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #133 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def _optional_number(  #139 (line in Coconut source)
    short: str,  #140 (line in Coconut source)
    long: _coconut.typing.Sequence[str],  #141 (line in Coconut source)
    least: int,  #142 (line in Coconut source)
    default: int,  #143 (line in Coconut source)
    func: _coconut.typing.Callable[[int], _coconut_typevar_A_4],  #144 (line in Coconut source)
    description: str  #145 (line in Coconut source)
    ) -> Option[Either[str, _coconut_typevar_A_4]]:  #146 (line in Coconut source)
    return _coconut_tail_call_of(Option)(  #147 (line in Coconut source)
        short,  #148 (line in Coconut source)
        long,  #149 (line in Coconut source)
        OptArg(_coconut_partial(maybe, Right(func(default)), _coconut_partial(_number, least, long[0], func)), "N"),  #150 (line in Coconut source)
        description)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional_number)  #139 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def _abbreviate(text: str) -> Either[str, _Change]:  #155 (line in Coconut source)
    _coconut_where_full_0, _coconut_where_equals_0, _coconut_where_short_0 = text.partition("=")  #164 (line in Coconut source)


    if _coconut_where_equals_0:  #156 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #156 (line in Coconut source)
                lambda opts: opts._replace(  #157 (line in Coconut source)
                    shakeAbbreviations=(*opts.shakeAbbreviations, (_coconut_where_full_0, _coconut_where_short_0))))  #158 (line in Coconut source)
    return _coconut_tail_call_of(Left)("the `--abbrev' option requires an = in the argument")  #162 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abbreviate)  #155 (line in Coconut source)


_verbosities: T.Tuple[Verbosity, ...] = (  #167 (line in Coconut source)
    Silent(), Error(), Warn(), Info(), Verbose(), Diagnostic())  #168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #167 (line in Coconut source)
    _coconut.globals())  #168 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _louder(by: int, opts: ShakeOptions) -> ShakeOptions:  #172 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(  #173 (line in Coconut source)
        shakeVerbosity=_verbosities[  #174 (line in Coconut source)
            max(0, min(len(_verbosities) - 1, fromEnum(opts.shakeVerbosity) + by))])  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_louder)  #172 (line in Coconut source)


def _debug(path: Maybe[str]) -> _Change:  #180 (line in Coconut source)
    return lambda opts: opts._replace(  #180 (line in Coconut source)
        shakeVerbosity=Diagnostic(),  #181 (line in Coconut source)
        shakeOutput=maybe(  #182 (line in Coconut source)
            opts.shakeOutput, lambda file: _coconut_partial(_debug_output, opts.shakeOutput, file), path))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_debug)  #180 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def _debug_output(  #188 (line in Coconut source)
    output: _coconut.typing.Callable[[Verbosity, str], IO[Unit]],  #189 (line in Coconut source)
    path: str,  #190 (line in Coconut source)
    level: Verbosity,  #191 (line in Coconut source)
    msg: str  #192 (line in Coconut source)
    ) -> IO[Unit]:  #193 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(when(level != Diagnostic(), output(level, msg)), IO(  #194 (line in Coconut source)
        lambda: _append(path, msg + "\n")))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_debug_output)  #188 (line in Coconut source)


def _append(path: str, text: str) -> (_coconut.typing.Tuple[()]):  #199 (line in Coconut source)
    with open(path, "a", encoding="utf-8") as file:  #200 (line in Coconut source)
        file.write(text)  #201 (line in Coconut source)
    return ()  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_append)  #199 (line in Coconut source)


def _rebuild(what: T.Any) -> (_coconut.typing.Callable[[Maybe[str]], _Change]):  #205 (line in Coconut source)
    return lambda pattern: lambda opts: opts._replace(  #206 (line in Coconut source)
        shakeRebuild=(*opts.shakeRebuild, (what, fromMaybe("**", pattern))))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuild)  #205 (line in Coconut source)


def _changes(by: Change) -> _Change:  #211 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", shakeChange=by)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changes)  #211 (line in Coconut source)


if TYPE_CHECKING:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def _hashed(by: Change) -> Change:  #214 (line in Coconut source)
        # (what's shared is found by what's in it)
        _coconut_case_fields_0 = _coconut_match_fields(None, ChangeModtime, 'ChangeModtime', 0)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ChangeModtimeAndDigestInput, 'ChangeModtimeAndDigestInput', 0)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ChangeModtime, _coconut.typing.cast(ChangeModtime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #217 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(ChangeModtimeAndDigestInput, _coconut.typing.cast(ChangeModtimeAndDigestInput, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #217 (line in Coconut source)
        if (_coconut.is_instance(by, _coconut_case_instance_0) or _coconut.is_instance(by, _coconut_case_instance_1)):  #217 (line in Coconut source)
            return ChangeModtimeAndDigest()  #217 (line in Coconut source)
        return by  #218 (line in Coconut source)


else:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_match_params('0 by', {"by": 'Change', "return": 'Change'})  #214 (line in Coconut source)
    def _hashed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #214 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
        if not _coconut_match_check_0:  #217 (line in Coconut source)
            if _coconut_match_args_len == 1:  #217 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_0 = True  #217 (line in Coconut source)
            if _coconut_match_check_0:  #217 (line in Coconut source)
                _coconut_match_check_0 = False  #217 (line in Coconut source)
                if not _coconut_match_check_0:  #217 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ChangeModtime if TYPE_CHECKING or _coconut_type(ChangeModtime) is _coconut_type else _coconut_checkable(ChangeModtime)):  #217 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ChangeModtime, 'ChangeModtime', 0)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #217 (line in Coconut source)
                            _coconut_match_check_0 = True  #217 (line in Coconut source)

                if not _coconut_match_check_0:  #217 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0  #217 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, ChangeModtimeAndDigestInput if TYPE_CHECKING or _coconut_type(ChangeModtimeAndDigestInput) is _coconut_type else _coconut_checkable(ChangeModtimeAndDigestInput)):  #217 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ChangeModtimeAndDigestInput, 'ChangeModtimeAndDigestInput', 0)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #217 (line in Coconut source)
                            _coconut_match_check_0 = True  #217 (line in Coconut source)

            if _coconut_match_check_0:  #217 (line in Coconut source)

                return _coconut_tail_call_of(ChangeModtimeAndDigest)()  #217 (line in Coconut source)

        if not _coconut_match_check_0:  #218 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("by" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("by")  #218 (line in Coconut source)
                _coconut_match_set_name_by = _coconut_match_temp_4  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_0 = True  #218 (line in Coconut source)
            if _coconut_match_check_0:  #218 (line in Coconut source)
                by = _coconut_match_set_name_by  #218 (line in Coconut source)

                return by  #218 (line in Coconut source)



        if _coconut_match_check_0 is False:  #214 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hashed', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)




@_coconut_tco  #221 (line in Coconut source)
def _share(path: Maybe[str], opts: ShakeOptions) -> ShakeOptions:  #221 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(  #222 (line in Coconut source)
        shakeShare=Just(fromMaybe("", path)), shakeChange=_hashed(opts.shakeChange))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_share)  #221 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _ensure_share(opts: ShakeOptions) -> ShakeOptions:  #227 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(shakeShare=Just(fromMaybe(".", opts.shakeShare)))  #228 (line in Coconut source)


#: shakeOptDescrs :: [OptDescr (Either String (ShakeOptions -> ShakeOptions))]
#: -- the flags that change options, for a program that parses its command line
#: --  by itself
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ensure_share)  #227 (line in Coconut source)


shakeOptDescrs: T.List[Option[Either[str, _Change]]] = [  #234 (line in Coconut source)
    Option(  #235 (line in Coconut source)
        "a",  #236 (line in Coconut source)
        ["abbrev",],  #237 (line in Coconut source)
        ReqArg(_abbreviate, "FULL=SHORT"),  #238 (line in Coconut source)
        "Use abbreviation in status messages."),  #239 (line in Coconut source)
    _flag(  #241 (line in Coconut source)
        "",  #242 (line in Coconut source)
        ["allow-redefine-rules",],  #243 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeAllowRedefineRules=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeAllowRedefineRules=True)),  #244 (line in Coconut source)
        "Allow redefining built-in rules"),  #245 (line in Coconut source)
    _flag(  #247 (line in Coconut source)
        "",  #248 (line in Coconut source)
        ["no-allow-redefine-rules",],  #249 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeAllowRedefineRules=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeAllowRedefineRules=False)),  #250 (line in Coconut source)
        "Forbid redefining built-in rules (default)"),  #251 (line in Coconut source)
    _flag("", ["color", "colour"], ((lambda _coconut_obj: _coconut_obj._replace(shakeColor=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeColor=True)), "Colorize the output."),  #253 (line in Coconut source)
    _flag(  #254 (line in Coconut source)
        "",  #255 (line in Coconut source)
        ["no-color", "no-colour"],  #256 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeColor=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeColor=False)),  #257 (line in Coconut source)
        "Don't colorize the output."),  #258 (line in Coconut source)
    _optional("d", ["debug",], "FILE", _debug, "Print lots of debugging information."),  #260 (line in Coconut source)
    _flag("", ["digest",], _changes(ChangeDigest()), "Files change when digest changes."),  #261 (line in Coconut source)
    _flag(  #262 (line in Coconut source)
        "",  #263 (line in Coconut source)
        ["digest-and",],  #264 (line in Coconut source)
        _changes(ChangeModtimeAndDigest()),  #265 (line in Coconut source)
        "Files change when modtime and digest change."),  #266 (line in Coconut source)
    _flag(  #268 (line in Coconut source)
        "",  #269 (line in Coconut source)
        ["digest-and-input",],  #270 (line in Coconut source)
        _changes(ChangeModtimeAndDigestInput()),  #271 (line in Coconut source)
        "Files change on modtime (and digest for inputs)."),  #272 (line in Coconut source)
    _flag(  #274 (line in Coconut source)
        "",  #275 (line in Coconut source)
        ["digest-or",],  #276 (line in Coconut source)
        _changes(ChangeModtimeOrDigest()),  #277 (line in Coconut source)
        "Files change when modtime or digest change."),  #278 (line in Coconut source)
    _flag(  #280 (line in Coconut source)
        "",  #281 (line in Coconut source)
        ["digest-not",],  #282 (line in Coconut source)
        _changes(ChangeModtime()),  #283 (line in Coconut source)
        "Files change when modtime changes."),  #284 (line in Coconut source)
    _optional_number(  #286 (line in Coconut source)
        "j",  #287 (line in Coconut source)
        ["jobs",],  #288 (line in Coconut source)
        0,  #289 (line in Coconut source)
        0,  #290 (line in Coconut source)
        lambda n: _coconut.operator.methodcaller("_replace", shakeThreads=n),  #291 (line in Coconut source)
        "Allow N jobs/threads at once [default CPUs]."),  #292 (line in Coconut source)
    _flag(  #294 (line in Coconut source)
        "k",  #295 (line in Coconut source)
        ["keep-going",],  #296 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeStaunch=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeStaunch=True)),  #297 (line in Coconut source)
        "Keep going when some targets can't be made."),  #298 (line in Coconut source)
    _flag(  #300 (line in Coconut source)
        "l",  #301 (line in Coconut source)
        ["lint",],  #302 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeLint=Just(LintBasic()))) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeLint=Just(LintBasic()))),  #303 (line in Coconut source)
        "Perform limited validation after the run."),  #304 (line in Coconut source)
    _required(  #306 (line in Coconut source)
        "",  #307 (line in Coconut source)
        ["lint-watch",],  #308 (line in Coconut source)
        "PATTERN",  #309 (line in Coconut source)
        lambda x: lambda opts: opts._replace(shakeLintWatch=(*opts.shakeLintWatch, x)),  #310 (line in Coconut source)
        "Error if any of the patterns are created (expensive)."),  #311 (line in Coconut source)
    _required(  #313 (line in Coconut source)
        "",  #314 (line in Coconut source)
        ["lint-ignore",],  #315 (line in Coconut source)
        "PATTERN",  #316 (line in Coconut source)
        lambda x: lambda opts: opts._replace(shakeLintIgnore=(*opts.shakeLintIgnore, x)),  #317 (line in Coconut source)
        "Ignore any lint errors in these patterns."),  #318 (line in Coconut source)
    _flag("", ["no-lint",], _coconut.operator.methodcaller("_replace", shakeLint=nothing), "Turn off --lint."),  #320 (line in Coconut source)
    _optional(  #321 (line in Coconut source)
        "",  #322 (line in Coconut source)
        ["live",],  #323 (line in Coconut source)
        "FILE",  #324 (line in Coconut source)
        lambda x: lambda opts: opts._replace(  #325 (line in Coconut source)
            shakeLiveFiles=(*opts.shakeLiveFiles, fromMaybe("live.txt", x))),  #326 (line in Coconut source)
        "List the files that are live [to live.txt]."),  #328 (line in Coconut source)
    _required(  #330 (line in Coconut source)
        "m",  #331 (line in Coconut source)
        ["metadata",],  #332 (line in Coconut source)
        "PREFIX",  #333 (line in Coconut source)
        lambda x: _coconut.operator.methodcaller("_replace", shakeFiles=x),  #334 (line in Coconut source)
        "Prefix for storing metadata files."),  #335 (line in Coconut source)
    _flag(  #337 (line in Coconut source)
        "",  #338 (line in Coconut source)
        ["skip-commands",],  #339 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeRunCommands=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeRunCommands=False)),  #340 (line in Coconut source)
        "Try and avoid running external programs."),  #341 (line in Coconut source)
    _optional(  #343 (line in Coconut source)
        "B",  #344 (line in Coconut source)
        ["rebuild",],  #345 (line in Coconut source)
        "PATTERN",  #346 (line in Coconut source)
        _rebuild(RebuildNow()),  #347 (line in Coconut source)
        "If required, these files will rebuild even if nothing has changed."),  #348 (line in Coconut source)
    _optional(  #350 (line in Coconut source)
        "",  #351 (line in Coconut source)
        ["no-rebuild",],  #352 (line in Coconut source)
        "PATTERN",  #353 (line in Coconut source)
        _rebuild(RebuildNormal()),  #354 (line in Coconut source)
        "If required, these files will rebuild only if things have changed (default)."),  #355 (line in Coconut source)
    _optional(  #357 (line in Coconut source)
        "",  #358 (line in Coconut source)
        ["skip",],  #359 (line in Coconut source)
        "PATTERN",  #360 (line in Coconut source)
        _rebuild(RebuildLater()),  #361 (line in Coconut source)
        "Don't rebuild matching files this run."),  #362 (line in Coconut source)
    _optional(  #364 (line in Coconut source)
        "r",  #365 (line in Coconut source)
        ["report", "profile"],  #366 (line in Coconut source)
        "FILE",  #367 (line in Coconut source)
        lambda x: lambda opts: opts._replace(  #368 (line in Coconut source)
            shakeReport=(*opts.shakeReport, fromMaybe("report.json", x))),  #369 (line in Coconut source)
        "Write out profiling information [to report.json]."),  #371 (line in Coconut source)
    _flag("", ["no-reports",], ((lambda _coconut_obj: _coconut_obj._replace(shakeReport=())) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeReport=())), "Turn off --report."),  #373 (line in Coconut source)
    _required(  #374 (line in Coconut source)
        "",  #375 (line in Coconut source)
        ["rule-version",],  #376 (line in Coconut source)
        "VERSION",  #377 (line in Coconut source)
        lambda x: _coconut.operator.methodcaller("_replace", shakeVersion=x),  #378 (line in Coconut source)
        "Version of the build rules."),  #379 (line in Coconut source)
    _flag(  #381 (line in Coconut source)
        "",  #382 (line in Coconut source)
        ["no-rule-version",],  #383 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeVersionIgnore=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeVersionIgnore=True)),  #384 (line in Coconut source)
        "Ignore the build rules version."),  #385 (line in Coconut source)
    _optional("", ["share",], "DIRECTORY", lambda x: _coconut_partial(_share, x), "Shared cache location."),  #387 (line in Coconut source)
    _flag(  #388 (line in Coconut source)
        "", ["share-copy",], ((lambda _coconut_obj: _coconut_obj._replace(shakeSymlink=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeSymlink=False)), "Copy files into the cache."),  #389 (line in Coconut source)
    _flag(  #391 (line in Coconut source)
        "",  #392 (line in Coconut source)
        ["share-symlink",],  #393 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(shakeSymlink=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeSymlink=True)),  #394 (line in Coconut source)
        "Symlink files into the cache."),  #395 (line in Coconut source)
    _flag("s", ["silent",], ((lambda _coconut_obj: _coconut_obj._replace(shakeVerbosity=Silent())) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeVerbosity=Silent())), "Don't print anything."),  #397 (line in Coconut source)
    _flag(  #398 (line in Coconut source)
        "S", ["no-keep-going", "stop"], ((lambda _coconut_obj: _coconut_obj._replace(shakeStaunch=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeStaunch=False)), "Turns off -k."),  #399 (line in Coconut source)
    _optional_number(  #401 (line in Coconut source)
        "p",  #402 (line in Coconut source)
        ["progress",],  #403 (line in Coconut source)
        1,  #404 (line in Coconut source)
        5,  #405 (line in Coconut source)
        lambda n: _coconut.operator.methodcaller("_replace", shakeProgress=_coconut_partial(progressDisplay, n, progressTitlebar)),  #406 (line in Coconut source)
        "Show progress messages [every N secs, default 5]."),  #407 (line in Coconut source)
    _flag(  #409 (line in Coconut source)
        "",  #410 (line in Coconut source)
        ["no-progress",],  #411 (line in Coconut source)
        _coconut.operator.methodcaller("_replace", shakeProgress=(lambda _: pure(()))),  #412 (line in Coconut source)
        "Don't show progress messages."),  #413 (line in Coconut source)
    _flag("q", ["quiet",], _coconut_partial(_louder, -1), "Print less (pass repeatedly for even less)."),  #415 (line in Coconut source)
    _flag("", ["timings",], ((lambda _coconut_obj: _coconut_obj._replace(shakeTimings=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", shakeTimings=True)), "Print phase timings."),  #416 (line in Coconut source)
    _flag(  #417 (line in Coconut source)
        "V",  #418 (line in Coconut source)
        ["verbose", "trace"],  #419 (line in Coconut source)
        _coconut_partial(_louder, 1),  #420 (line in Coconut source)
        "Print more (pass repeatedly for even more).")]  #421 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #234 (line in Coconut source)


_extra_descrs: T.List[Option[Either[str, _coconut.typing.Callable[[_Extras], _Extras]]]] = [  #426 (line in Coconut source)
    _flag("", ["no-build",], ((lambda _coconut_obj: _coconut_obj._replace(build=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", build=False)), "Don't build anything."),  #427 (line in Coconut source)
    _required(  #428 (line in Coconut source)
        "C",  #429 (line in Coconut source)
        ["directory",],  #430 (line in Coconut source)
        "DIRECTORY",  #431 (line in Coconut source)
        lambda x: _coconut.operator.methodcaller("_replace", directory=Just(x)),  #432 (line in Coconut source)
        "Change to DIRECTORY before doing anything."),  #433 (line in Coconut source)
    _flag("", ["exception",], ((lambda _coconut_obj: _coconut_obj._replace(exception=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", exception=True)), "Throw exceptions directly."),  #435 (line in Coconut source)
    _flag("h", ["help",], ((lambda _coconut_obj: _coconut_obj._replace(help=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", help=True)), "Print this message and exit."),  #436 (line in Coconut source)
    _flag(  #437 (line in Coconut source)
        "v", ["version",], ((lambda _coconut_obj: _coconut_obj._replace(version=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", version=True)), "Print the version number and exit."),  #438 (line in Coconut source)
    _flag("", ["sleep",], ((lambda _coconut_obj: _coconut_obj._replace(sleep=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", sleep=True)), "Sleep for a second before building."),  #440 (line in Coconut source)
    _flag("", ["no-time",], ((lambda _coconut_obj: _coconut_obj._replace(time=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", time=False)), "Don't print build time."),  #441 (line in Coconut source)
    _flag(  #442 (line in Coconut source)
        "w",  #443 (line in Coconut source)
        ["print-directory",],  #444 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(print_directory=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", print_directory=True)),  #445 (line in Coconut source)
        "Print the current directory."),  #446 (line in Coconut source)
    _flag(  #448 (line in Coconut source)
        "",  #449 (line in Coconut source)
        ["no-print-directory",],  #450 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(print_directory=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", print_directory=False)),  #451 (line in Coconut source)
        "Turn off -w, even if it was turned on implicitly."),  #452 (line in Coconut source)
    _flag("", ["share-list",], ((lambda _coconut_obj: _coconut_obj._replace(list=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", list=True)), "List the shared cache files."),  #454 (line in Coconut source)
    _flag(  #455 (line in Coconut source)
        "",  #456 (line in Coconut source)
        ["share-sanity",],  #457 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj._replace(sanity=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", sanity=True)),  #458 (line in Coconut source)
        "Sanity check the shared cache files."),  #459 (line in Coconut source)
    _optional(  #461 (line in Coconut source)
        "",  #462 (line in Coconut source)
        ["share-remove",],  #463 (line in Coconut source)
        "SUBSTRING",  #464 (line in Coconut source)
        lambda x: lambda extras: extras._replace(remove=(*extras.remove, fromMaybe("", x))),  #465 (line in Coconut source)
        "Remove the shared cache keys.")]  #466 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #426 (line in Coconut source)


# Working with flags:


if TYPE_CHECKING:  #474 (line in Coconut source)
    @_coconut_tco  #474 (line in Coconut source)
    def _map_arg(func: _coconut.typing.Callable[[T.Any], T.Any], arg: ArgDescr[T.Any]) -> ArgDescr[T.Any]:  #474 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #474 (line in Coconut source)
            if _coconut.isinstance(arg, _coconut.unhandled_data_type(NoArg, 1)[0] or NoArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(ReqArg, 2)[0] or ReqArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(OptArg, 2)[0] or OptArg):  #474 (line in Coconut source)
                pass  #474 (line in Coconut source)
            else:  #474 (line in Coconut source)
                _coconut.match_must_be_total(arg)  #474 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, NoArg, 'NoArg', 1)  # type: _coconut_matched_fields  #476 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ReqArg, 'ReqArg', 2)  # type: _coconut_matched_fields  #477 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, OptArg, 'OptArg', 2)  # type: _coconut_matched_fields  #478 (line in Coconut source)
        if _coconut.isinstance(arg, NoArg):  #476 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(NoArg)(arg))[0]  #476 (line in Coconut source)
            return NoArg(func(value))  #476 (line in Coconut source)
        if _coconut.isinstance(arg, ReqArg):  #477 (line in Coconut source)
            _coconut_case_get_0 = _coconut.data_fields_tuple(_coconut.fields_of(ReqArg)(arg))[0]  #477 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(ReqArg)(arg))[1]  #477 (line in Coconut source)
            return ReqArg(_coconut_base_compose(_coconut_case_get_0, (func, 0, False)), _coconut_case_name_0)  #477 (line in Coconut source)
        if _coconut.isinstance(arg, OptArg):  #478 (line in Coconut source)
            _coconut_case_get_1 = _coconut.data_fields_tuple(_coconut.fields_of(OptArg)(arg))[0]  #478 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(OptArg)(arg))[1]  #478 (line in Coconut source)
            return OptArg(_coconut_base_compose(_coconut_case_get_1, (func, 0, False)), _coconut_case_name_1)  #478 (line in Coconut source)


        raise _coconut.NotImplementedError  #474 (line in Coconut source)
else:  #474 (line in Coconut source)
    @_coconut_tco  #474 (line in Coconut source)
    @_coconut_match_params('2 func, arg', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "arg": 'ArgDescr[T.Any]', "return": 'ArgDescr[T.Any]'})  #474 (line in Coconut source)
    def _map_arg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #474 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #474 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #474 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #474 (line in Coconut source)
        if not _coconut_match_check_1:  #476 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #476 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #476 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #476 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, NoArg if TYPE_CHECKING or _coconut_type(NoArg) is _coconut_type else _coconut_checkable(NoArg)):  #476 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, NoArg, 'NoArg', 1)  # type: _coconut_matched_fields  #476 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #476 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_6[0]  #476 (line in Coconut source)
                        if not _coconut_match_kwargs:  #476 (line in Coconut source)
                            _coconut_match_check_1 = True  #476 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #476 (line in Coconut source)
                        _coconut_match_check_1 = None  #476 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, NoArg, 'NoArg', 1, ())  #476 (line in Coconut source)
            if _coconut_match_check_1:  #476 (line in Coconut source)
                func = _coconut_match_set_name_func  #476 (line in Coconut source)
                value = _coconut_match_set_name_value  #476 (line in Coconut source)

                return _coconut_tail_call_of(NoArg)(func(value))  #476 (line in Coconut source)

        if not _coconut_match_check_1:  #477 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #477 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #477 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #477 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, ReqArg if TYPE_CHECKING or _coconut_type(ReqArg) is _coconut_type else _coconut_checkable(ReqArg)):  #477 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, ReqArg, 'ReqArg', 2)  # type: _coconut_matched_fields  #477 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #477 (line in Coconut source)
                        _coconut_match_set_name_get = _coconut_match_temp_8[0]  #477 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_8[1]  #477 (line in Coconut source)
                        if not _coconut_match_kwargs:  #477 (line in Coconut source)
                            _coconut_match_check_1 = True  #477 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #477 (line in Coconut source)
                        _coconut_match_check_1 = None  #477 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, ReqArg, 'ReqArg', 2, ())  #477 (line in Coconut source)
            if _coconut_match_check_1:  #477 (line in Coconut source)
                func = _coconut_match_set_name_func  #477 (line in Coconut source)
                get = _coconut_match_set_name_get  #477 (line in Coconut source)
                name = _coconut_match_set_name_name  #477 (line in Coconut source)

                return _coconut_tail_call_of(ReqArg)(_coconut_base_compose(get, (func, 0, False)), name)  #477 (line in Coconut source)

        if not _coconut_match_check_1:  #478 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #478 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #478 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #478 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, OptArg if TYPE_CHECKING or _coconut_type(OptArg) is _coconut_type else _coconut_checkable(OptArg)):  #478 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, OptArg, 'OptArg', 2)  # type: _coconut_matched_fields  #478 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #478 (line in Coconut source)
                        _coconut_match_set_name_get = _coconut_match_temp_10[0]  #478 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_10[1]  #478 (line in Coconut source)
                        if not _coconut_match_kwargs:  #478 (line in Coconut source)
                            _coconut_match_check_1 = True  #478 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #478 (line in Coconut source)
                        _coconut_match_check_1 = None  #478 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, OptArg, 'OptArg', 2, ())  #478 (line in Coconut source)
            if _coconut_match_check_1:  #478 (line in Coconut source)
                func = _coconut_match_set_name_func  #478 (line in Coconut source)
                get = _coconut_match_set_name_get  #478 (line in Coconut source)
                name = _coconut_match_set_name_name  #478 (line in Coconut source)

                return _coconut_tail_call_of(OptArg)(_coconut_base_compose(get, (func, 0, False)), name)  #478 (line in Coconut source)



        if not _coconut_match_check_1:  #474 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_arg', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #474 (line in Coconut source)




def _tagged(tag: _coconut.typing.Callable[[T.Any], T.Any], descrs: _coconut.typing.Iterable[Option]) -> T.List[Option]:  #481 (line in Coconut source)
    """Flags whose results say where they're from."""  #482 (line in Coconut source)
    return [  #483 (line in Coconut source)
        descr._replace(  #484 (line in Coconut source)
            argDescr=_map_arg((lambda result: (fmap)(tag, result)), descr.argDescr))  #485 (line in Coconut source)
        for descr in descrs]  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tagged)  #481 (line in Coconut source)


def _without_overlap(users: _coconut.typing.Sequence[Option], descrs: _coconut.typing.Sequence[Option]) -> T.List[Option]:  #491 (line in Coconut source)
    """descrs, without the names that are in users."""  #492 (line in Coconut source)
    _coconut_where_shorts_0 = {c for descr in users for c in descr.short}  #501 (line in Coconut source)
    _coconut_where_longs_0 = {name for descr in users for name in descr.long}  #502 (line in Coconut source)


    return [  #493 (line in Coconut source)
        descr._replace(short=short, long=long) for descr in descrs  #494 (line in Coconut source)
        for short, long in [(  #495 (line in Coconut source)
            "".join([_coconut_comp_c for _coconut_comp_c in descr.short if _coconut_comp_c not in _coconut_where_shorts_0]),  #496 (line in Coconut source)
            [name for name in descr.long if name not in _coconut_where_longs_0]),]  #497 (line in Coconut source)
        if short or long]  #499 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_overlap)  #491 (line in Coconut source)


if TYPE_CHECKING:  #505 (line in Coconut source)
    def _names(short: str, long: _coconut.typing.Sequence[str], arg: ArgDescr[T.Any]) -> T.List[str]:  #505 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #505 (line in Coconut source)
            if _coconut.isinstance(arg, _coconut.unhandled_data_type(NoArg, 1)[0] or NoArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(ReqArg, 2)[0] or ReqArg) or _coconut.isinstance(arg, _coconut.unhandled_data_type(OptArg, 2)[0] or OptArg):  #505 (line in Coconut source)
                pass  #505 (line in Coconut source)
            else:  #505 (line in Coconut source)
                _coconut.match_must_be_total(arg)  #505 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, NoArg, 'NoArg', 1)  # type: _coconut_matched_fields  #507 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ReqArg, 'ReqArg', 2)  # type: _coconut_matched_fields  #510 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, OptArg, 'OptArg', 2)  # type: _coconut_matched_fields  #513 (line in Coconut source)
        if _coconut.isinstance(arg, NoArg):  #507 (line in Coconut source)
            return [f"-{c}" for c in short] + [  #507 (line in Coconut source)
                f"--{name}" for name in long]  #508 (line in Coconut source)
        if _coconut.isinstance(arg, ReqArg):  #510 (line in Coconut source)
            _coconut_case_arg_0 = _coconut.data_fields_tuple(_coconut.fields_of(ReqArg)(arg))[1]  #510 (line in Coconut source)
            return [f"-{c} {_coconut_case_arg_0}" for c in short] + [  #510 (line in Coconut source)
                f"--{name}={_coconut_case_arg_0}" for name in long]  #511 (line in Coconut source)
        if _coconut.isinstance(arg, OptArg):  #513 (line in Coconut source)
            _coconut_case_arg_1 = _coconut.data_fields_tuple(_coconut.fields_of(OptArg)(arg))[1]  #513 (line in Coconut source)
            return [f"-{c}[{_coconut_case_arg_1}]" for c in short] + [  #513 (line in Coconut source)
                f"--{name}[={_coconut_case_arg_1}]" for name in long]  #514 (line in Coconut source)


        raise _coconut.NotImplementedError  #505 (line in Coconut source)
else:  #505 (line in Coconut source)
    @_coconut_match_params('3 short, long, arg', {"short": 'str', "long": '_coconut.typing.Sequence[str]', "arg": 'ArgDescr[T.Any]', "return": 'T.List[str]'})  #505 (line in Coconut source)
    def _names(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #505 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #505 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #505 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #505 (line in Coconut source)
        if not _coconut_match_check_2:  #507 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("short" not in _coconut_match_kwargs) and ("long" not in _coconut_match_kwargs):  #507 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_match_args[0]  #507 (line in Coconut source)
                _coconut_match_set_name_long = _coconut_match_args[1]  #507 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #507 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, NoArg if TYPE_CHECKING or _coconut_type(NoArg) is _coconut_type else _coconut_checkable(NoArg)):  #507 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, NoArg, 'NoArg', 1)  # type: _coconut_matched_fields  #507 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #507 (line in Coconut source)
                        if not _coconut_match_kwargs:  #507 (line in Coconut source)
                            _coconut_match_check_2 = True  #507 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #507 (line in Coconut source)
                        _coconut_match_check_2 = None  #507 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, NoArg, 'NoArg', 1, ())  #507 (line in Coconut source)
            if _coconut_match_check_2:  #507 (line in Coconut source)
                short = _coconut_match_set_name_short  #507 (line in Coconut source)
                long = _coconut_match_set_name_long  #507 (line in Coconut source)

                return [f"-{c}" for c in short] + [  #507 (line in Coconut source)
                    f"--{name}" for name in long]  #508 (line in Coconut source)

        if not _coconut_match_check_2:  #510 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("short" not in _coconut_match_kwargs) and ("long" not in _coconut_match_kwargs):  #510 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_match_args[0]  #510 (line in Coconut source)
                _coconut_match_set_name_long = _coconut_match_args[1]  #510 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #510 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, ReqArg if TYPE_CHECKING or _coconut_type(ReqArg) is _coconut_type else _coconut_checkable(ReqArg)):  #510 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, ReqArg, 'ReqArg', 2)  # type: _coconut_matched_fields  #510 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #510 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_14[1]  #510 (line in Coconut source)
                        if not _coconut_match_kwargs:  #510 (line in Coconut source)
                            _coconut_match_check_2 = True  #510 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #510 (line in Coconut source)
                        _coconut_match_check_2 = None  #510 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, ReqArg, 'ReqArg', 2, ())  #510 (line in Coconut source)
            if _coconut_match_check_2:  #510 (line in Coconut source)
                short = _coconut_match_set_name_short  #510 (line in Coconut source)
                long = _coconut_match_set_name_long  #510 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #510 (line in Coconut source)

                return [f"-{c} {arg}" for c in short] + [  #510 (line in Coconut source)
                    f"--{name}={arg}" for name in long]  #511 (line in Coconut source)

        if not _coconut_match_check_2:  #513 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("short" not in _coconut_match_kwargs) and ("long" not in _coconut_match_kwargs):  #513 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_match_args[0]  #513 (line in Coconut source)
                _coconut_match_set_name_long = _coconut_match_args[1]  #513 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #513 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, OptArg if TYPE_CHECKING or _coconut_type(OptArg) is _coconut_type else _coconut_checkable(OptArg)):  #513 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, OptArg, 'OptArg', 2)  # type: _coconut_matched_fields  #513 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #513 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_16[1]  #513 (line in Coconut source)
                        if not _coconut_match_kwargs:  #513 (line in Coconut source)
                            _coconut_match_check_2 = True  #513 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #513 (line in Coconut source)
                        _coconut_match_check_2 = None  #513 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, OptArg, 'OptArg', 2, ())  #513 (line in Coconut source)
            if _coconut_match_check_2:  #513 (line in Coconut source)
                short = _coconut_match_set_name_short  #513 (line in Coconut source)
                long = _coconut_match_set_name_long  #513 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #513 (line in Coconut source)

                return [f"-{c}[{arg}]" for c in short] + [  #513 (line in Coconut source)
                    f"--{name}[={arg}]" for name in long]  #514 (line in Coconut source)



        if not _coconut_match_check_2:  #505 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _names', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #505 (line in Coconut source)




def _shown_descr(descr: Option) -> T.List[str]:  #518 (line in Coconut source)
    _coconut_where_names_0 = ", ".join(_names(descr.short, descr.long, descr.argDescr))  #523 (line in Coconut source)


    return ([f"  {_coconut_where_names_0:<28}{descr.description}",]  #519 (line in Coconut source)
        if len(_coconut_where_names_0) <= 26  #520 (line in Coconut source)
        else [f"  {_coconut_where_names_0}", " " * 30 + descr.description])  #521 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_descr)  #518 (line in Coconut source)


@_coconut_tco  #526 (line in Coconut source)
def _by_name(descr: Option) -> str:  #526 (line in Coconut source)
    return _coconut_tail_call_of((descr.long[0] if descr.long else descr.short  #527 (line in Coconut source)
        ).removeprefix)("no-")  #528 (line in Coconut source)


# Running:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_name)  #526 (line in Coconut source)


def _color(color: Color, text: str) -> str:  #534 (line in Coconut source)
    return setSGRCode([SetColor(Foreground(), Vivid(), color),]) + text + setSGRCode([Reset(),])  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_color)  #534 (line in Coconut source)


if TYPE_CHECKING:  #538 (line in Coconut source)
    def _message_color(level: Verbosity) -> _coconut.typing.Callable[[str], str]:  #538 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Silent, 'Silent', 0)  # type: _coconut_matched_fields  #540 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Error, 'Error', 0)  # type: _coconut_matched_fields  #541 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Warn, 'Warn', 0)  # type: _coconut_matched_fields  #542 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Silent, _coconut.typing.cast(Silent, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #540 (line in Coconut source)
        if _coconut.is_instance(level, _coconut_case_instance_2):  #540 (line in Coconut source)
            return ident  #540 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Error, _coconut.typing.cast(Error, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #541 (line in Coconut source)
        if _coconut.is_instance(level, _coconut_case_instance_3):  #541 (line in Coconut source)
            return _coconut_partial(_color, Red())  #541 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Warn, _coconut.typing.cast(Warn, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #542 (line in Coconut source)
        if _coconut.is_instance(level, _coconut_case_instance_4):  #542 (line in Coconut source)
            return _coconut_partial(_color, Yellow())  #542 (line in Coconut source)
        return _coconut_partial(_color, Blue())  #543 (line in Coconut source)


else:  #538 (line in Coconut source)
    @_coconut_match_params('1 level', {"level": 'Verbosity', "return": '_coconut.typing.Callable[[str], str]'})  #538 (line in Coconut source)
    def _message_color(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #538 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #538 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #538 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #538 (line in Coconut source)
        if not _coconut_match_check_3:  #540 (line in Coconut source)
            if _coconut_match_args_len == 1:  #540 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #540 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Silent if TYPE_CHECKING or _coconut_type(Silent) is _coconut_type else _coconut_checkable(Silent)):  #540 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Silent, 'Silent', 0)  # type: _coconut_matched_fields  #540 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #540 (line in Coconut source)
                        if not _coconut_match_kwargs:  #540 (line in Coconut source)
                            _coconut_match_check_3 = True  #540 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #540 (line in Coconut source)
                        _coconut_match_check_3 = None  #540 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_17, Silent, 'Silent', 0, ())  #540 (line in Coconut source)
            if _coconut_match_check_3:  #540 (line in Coconut source)

                return ident  #540 (line in Coconut source)

        if not _coconut_match_check_3:  #541 (line in Coconut source)
            if _coconut_match_args_len == 1:  #541 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #541 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Error if TYPE_CHECKING or _coconut_type(Error) is _coconut_type else _coconut_checkable(Error)):  #541 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Error, 'Error', 0)  # type: _coconut_matched_fields  #541 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #541 (line in Coconut source)
                        if not _coconut_match_kwargs:  #541 (line in Coconut source)
                            _coconut_match_check_3 = True  #541 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #541 (line in Coconut source)
                        _coconut_match_check_3 = None  #541 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_19, Error, 'Error', 0, ())  #541 (line in Coconut source)
            if _coconut_match_check_3:  #541 (line in Coconut source)

                return _coconut_partial(_color, Red())  #541 (line in Coconut source)

        if not _coconut_match_check_3:  #542 (line in Coconut source)
            if _coconut_match_args_len == 1:  #542 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #542 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Warn if TYPE_CHECKING or _coconut_type(Warn) is _coconut_type else _coconut_checkable(Warn)):  #542 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Warn, 'Warn', 0)  # type: _coconut_matched_fields  #542 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #542 (line in Coconut source)
                        if not _coconut_match_kwargs:  #542 (line in Coconut source)
                            _coconut_match_check_3 = True  #542 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #542 (line in Coconut source)
                        _coconut_match_check_3 = None  #542 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_21, Warn, 'Warn', 0, ())  #542 (line in Coconut source)
            if _coconut_match_check_3:  #542 (line in Coconut source)

                return _coconut_partial(_color, Yellow())  #542 (line in Coconut source)

        if not _coconut_match_check_3:  #543 (line in Coconut source)
            if _coconut_match_args_len == 1:  #543 (line in Coconut source)
                if not _coconut_match_kwargs:  #543 (line in Coconut source)
                    _coconut_match_check_3 = True  #543 (line in Coconut source)
            if _coconut_match_check_3:  #543 (line in Coconut source)

                return _coconut_partial(_color, Blue())  #543 (line in Coconut source)



        if not _coconut_match_check_3:  #538 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _message_color', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #538 (line in Coconut source)




@_coconut_tco  #546 (line in Coconut source)
def _in_color(opts: ShakeOptions) -> ShakeOptions:  #546 (line in Coconut source)
    _coconut_where_output_0 = opts.shakeOutput  #552 (line in Coconut source)


    if not opts.shakeColor:  #547 (line in Coconut source)
        return opts  #547 (line in Coconut source)
    return _coconut_tail_call_of(opts._replace)(  #548 (line in Coconut source)
            shakeOutput=(lambda level, msg: _coconut_where_output_0(level, _message_color(level)(msg))))  #549 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_color)  #546 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def shakeArgs(opts: ShakeOptions, rules: Rules[T.Any]) -> IO[Unit]:  #555 (line in Coconut source)
    """
    shakeArgs :: ShakeOptions -> Rules () -> IO ()
    -- a whole build program: its command line has what to build, if not what
    --  the rules want, and flags that change opts (--help says which)
    """  #560 (line in Coconut source)
    return _coconut_tail_call_of(shakeArgsWith)(opts, [], lambda _, targets: pure(Just(_rules_for(rules, targets))))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeArgs)  #555 (line in Coconut source)


@_coconut_tco  #564 (line in Coconut source)
def _rules_for(rules: Rules[T.Any], targets: _coconut.typing.Sequence[str]) -> Rules[T.Any]:  #564 (line in Coconut source)
    if targets:  #565 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(want(targets), withoutActions(rules))  #565 (line in Coconut source)
    return rules  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rules_for)  #564 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #568 (line in Coconut source)

@_coconut_tco  #578 (line in Coconut source)
def shakeArgsWith(  #568 (line in Coconut source)
    opts: ShakeOptions,  #569 (line in Coconut source)
    flags: _coconut.typing.Sequence[Option[Either[str, _coconut_typevar_A_5]]],  #570 (line in Coconut source)
    act: _coconut.typing.Callable[[T.List[_coconut_typevar_A_5], T.List[str]], IO[Maybe[Rules[T.Any]]]]  #571 (line in Coconut source)
    ) -> IO[Unit]:  #572 (line in Coconut source)
    """
    shakeArgsWith :: ShakeOptions -> [OptDescr (Either String a)] -> ([a] -> [String] -> IO (Maybe (Rules ()))) -> IO ()
    -- shakeArgs, with more flags: act gets the ones that were given (or a
    --  flag gives a Left, with an error) and the targets, and gives the rules,
    --  or Nothing if there's nothing to build
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(shakeArgsOptionsWith)(opts, flags, lambda changed, given, targets:  #579 (line in Coconut source)
        ((fmap)(_coconut_lambda_partial(fmap, lambda rules: (changed, rules)), act(given, targets))))  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeArgsWith)  #568 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #584 (line in Coconut source)

@_coconut_tco  #594 (line in Coconut source)
def shakeArgsOptionsWith(  #584 (line in Coconut source)
    opts: ShakeOptions,  #585 (line in Coconut source)
    flags: _coconut.typing.Sequence[Option[Either[str, _coconut_typevar_A_6]]],  #586 (line in Coconut source)
    act: _coconut.typing.Callable[[ShakeOptions, T.List[_coconut_typevar_A_6], T.List[str]], IO[  #587 (line in Coconut source)
        Maybe[(_coconut.typing.Tuple[ShakeOptions, Rules[T.Any]])]]]  #588 (line in Coconut source)
    ) -> IO[Unit]:  #590 (line in Coconut source)
    """
    shakeArgsOptionsWith :: ShakeOptions -> [OptDescr (Either String a)] -> (ShakeOptions -> [a] -> [String] -> IO (Maybe (ShakeOptions, Rules ()))) -> IO ()
    -- shakeArgsWith, where act can also change the options
    """  #594 (line in Coconut source)
    return _coconut_tail_call_of(getArgs.__bind__)(lambda args: _with_args(opts, flags, act, args))  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeArgsOptionsWith)  #584 (line in Coconut source)


class _coconut_union__From(_coconut.union_base):  #598 (line in Coconut source)
    __slots__ = ()  #598 (line in Coconut source)
    if TYPE_CHECKING:  #598 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_User], _coconut.typing.Type[_Shake], _coconut.typing.Type[_Extra]], ...]]'  #598 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__From]]'  #598 (line in Coconut source)
    else:  #598 (line in Coconut source)
        _coconut_union_variants = ('_User', '_Shake', '_Extra')  #598 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__From = _coconut.class_named(_coconut_py_str('_From'))(_coconut_union__From)  #598 (line in Coconut source)
class _User(_coconut_union__From, _coconut.NamedTuple("_User", [("value", 'T.Any')]), _coconut.union_variant):  #599 (line in Coconut source)
    __slots__ = ()  #599 (line in Coconut source)
    _coconut_is_data = True  #599 (line in Coconut source)
    __match_args__ = ('value',)  #599 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #599 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #599 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #599 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #599 (line in Coconut source)
    def __eq__(self, other):  #599 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #599 (line in Coconut source)
    def __hash__(self):  #599 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #599 (line in Coconut source)
    if not TYPE_CHECKING:  #599 (line in Coconut source)
        value: T.Any  #599 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #599 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #599 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #599 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #599 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #599 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #599 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #599 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #599 (line in Coconut source)
class _Shake(_coconut_union__From, _coconut.NamedTuple("_Shake", [("change", '_Change')]), _coconut.union_variant):  #600 (line in Coconut source)
    __slots__ = ()  #600 (line in Coconut source)
    _coconut_is_data = True  #600 (line in Coconut source)
    __match_args__ = ('change',)  #600 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #600 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #600 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #600 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #600 (line in Coconut source)
    def __eq__(self, other):  #600 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #600 (line in Coconut source)
    def __hash__(self):  #600 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #600 (line in Coconut source)
    if not TYPE_CHECKING:  #600 (line in Coconut source)
        change: _Change  #600 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #600 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #600 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #600 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #600 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #600 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (change,) = _coconut.data_field_getters(1)  #600 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #600 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('change',))  #600 (line in Coconut source)
class _Extra(_coconut_union__From, _coconut.NamedTuple("_Extra", [("change", '_coconut.typing.Callable[[_Extras], _Extras]')]), _coconut.union_variant):  #601 (line in Coconut source)
    __slots__ = ()  #601 (line in Coconut source)
    _coconut_is_data = True  #601 (line in Coconut source)
    __match_args__ = ('change',)  #601 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #601 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #601 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #601 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #601 (line in Coconut source)
    def __eq__(self, other):  #601 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #601 (line in Coconut source)
    def __hash__(self):  #601 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #601 (line in Coconut source)
    if not TYPE_CHECKING:  #601 (line in Coconut source)
        change: _coconut.typing.Callable[[_Extras], _Extras]  #601 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #601 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #601 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #601 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #601 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #601 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (change,) = _coconut.data_field_getters(1)  #601 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #601 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('change',))  #601 (line in Coconut source)


if TYPE_CHECKING:  #598 (line in Coconut source)
    _From: _coconut.typing.TypeAlias = _User | _Shake | _Extra  #598 (line in Coconut source)
else:  #598 (line in Coconut source)
    _coconut_union__From.__union_variants__ = (_User, _Shake, _Extra)  #598 (line in Coconut source)
    _coconut_union__From.__union__ = _coconut_union__From  #598 (line in Coconut source)
    _From = _coconut_union__From  #598 (line in Coconut source)

@_coconut_tco  #604 (line in Coconut source)
def _with_args(opts: ShakeOptions, users: _coconut.typing.Sequence[Option], act: T.Any, args: _coconut.typing.Sequence[str]) -> IO[Unit]:  #604 (line in Coconut source)
    ours = _without_overlap(  #605 (line in Coconut source)
        users,  #606 (line in Coconut source)
        sorted(  #607 (line in Coconut source)
            [*_tagged(_Shake, shakeOptDescrs), *_tagged(_Extra, _extra_descrs)],  #608 (line in Coconut source)
            key=_by_name))  #609 (line in Coconut source)
    found, targets, errors = getOpt(Permute(), [*ours, *_tagged(_User, users)], args)  #612 (line in Coconut source)
    flags = [flag.x for flag in found if (isinstance)(flag, Right)]  #613 (line in Coconut source)
    extras = reduce(  #614 (line in Coconut source)
        lambda x, flag: flag.change(x),  #615 (line in Coconut source)
        (flag for flag in flags if (_coconut.isinstance)(flag, _Extra)),  #616 (line in Coconut source)
        _Extras())  #617 (line in Coconut source)
    changed = reduce(  #619 (line in Coconut source)
        lambda x, flag: flag.change(x),  #620 (line in Coconut source)
        (flag for flag in flags if (_coconut.isinstance)(flag, _Shake)),  #621 (line in Coconut source)
        opts)  #622 (line in Coconut source)
    shared = (  #624 (line in Coconut source)
        _ensure_share(changed)  #625 (line in Coconut source)
        if extras.list or extras.sanity or extras.remove  #626 (line in Coconut source)
        else changed)  #627 (line in Coconut source)
    return _coconut_tail_call_of(_start)(  #629 (line in Coconut source)
        _Invocation(opts, _in_color(shared), shared, extras, ours, users, act),  #630 (line in Coconut source)
        [flag.value for flag in flags if (_coconut.isinstance)(flag, _User)],  #631 (line in Coconut source)
        targets,  #632 (line in Coconut source)
        [flag.x for flag in found if (isinstance)(flag, Left)] + errors)  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_args)  #604 (line in Coconut source)


# what the options were, what they are, and what gives messages without colors
class _Invocation(_coconut.NamedTuple("_Invocation", [("before", 'ShakeOptions'), ("opts", 'ShakeOptions'), ("plain", 'ShakeOptions'), ("extras", '_Extras'), ("ours", 'T.List[Option]'), ("users", '_coconut.typing.Sequence[Option]'), ("act", 'T.Any')])):  #637 (line in Coconut source)
    """The program and its flags."""  #647 (line in Coconut source)


    __slots__ = ()  #637 (line in Coconut source)
    _coconut_is_data = True  #637 (line in Coconut source)
    __match_args__ = ('before', 'opts', 'plain', 'extras', 'ours', 'users', 'act')  #637 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #637 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #637 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #637 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #637 (line in Coconut source)
    def __eq__(self, other):  #637 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #637 (line in Coconut source)
    def __hash__(self):  #637 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #637 (line in Coconut source)
    if not TYPE_CHECKING:  #637 (line in Coconut source)
        before: ShakeOptions  #637 (line in Coconut source)
        opts: ShakeOptions  #637 (line in Coconut source)
        plain: ShakeOptions  #637 (line in Coconut source)
        extras: _Extras  #637 (line in Coconut source)
        ours: T.List[Option]  #637 (line in Coconut source)
        users: _coconut.typing.Sequence[Option]  #637 (line in Coconut source)
        act: T.Any  #637 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #637 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #637 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #637 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #637 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #637 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, opts, plain, extras, ours, users, act,) = _coconut.data_field_getters(7)  #637 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #637 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'opts', 'plain', 'extras', 'ours', 'users', 'act'))  #637 (line in Coconut source)

@_coconut_tco  #650 (line in Coconut source)
def _say(opts: ShakeOptions, level: Verbosity, msg: str) -> IO[Unit]:  #650 (line in Coconut source)
    return _coconut_tail_call_of(when)(fromEnum(opts.shakeVerbosity) >= fromEnum(level), opts.shakeOutput(level, msg))  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_say)  #650 (line in Coconut source)


if TYPE_CHECKING:  #654 (line in Coconut source)
    @_coconut_tco  #654 (line in Coconut source)
    def _start(program: _Invocation, given: T.List[T.Any], targets: T.List[str], errors: T.List[str]) -> IO[Unit]:  #654 (line in Coconut source)

        if errors:  #661 (line in Coconut source)
            return ((seqM)((seqM)(  #669 (line in Coconut source)
                _say(  #662 (line in Coconut source)
                    program.plain,  #663 (line in Coconut source)
                    Error(),  #664 (line in Coconut source)
                    "\n".join(  #665 (line in Coconut source)
                        [f"shake: {line}" for line in "\n".join(errors).splitlines() if line])),  #666 (line in Coconut source)
                _show_help(program, False)), exitFailure))  #669 (line in Coconut source)
        if program.extras.help:  #671 (line in Coconut source)
            return _show_help(program, True)  #671 (line in Coconut source)
        if program.extras.version:  #672 (line in Coconut source)
            return _say(program.plain, Info(), "Shake build system, version 0.19.9 (in Coconut)")  #673 (line in Coconut source)
        return _build(program, given, targets)  #674 (line in Coconut source)


else:  #654 (line in Coconut source)
    @_coconut_tco  #654 (line in Coconut source)
    @_coconut_match_params('0 program, given, targets, errors', {"program": '_Invocation', "given": 'T.List[T.Any]', "targets": 'T.List[str]', "errors": 'T.List[str]', "return": 'IO[Unit]'})  #654 (line in Coconut source)
    def _start(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #654 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #654 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #654 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #654 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #654 (line in Coconut source)
        if not _coconut_match_check_4:  #661 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #661 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("program" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("errors" in _coconut_match_kwargs)):  #661 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_args[0]  #661 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("errors")  #661 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_23  #661 (line in Coconut source)
                if not _coconut_match_kwargs:  #661 (line in Coconut source)
                    _coconut_match_check_4 = True  #661 (line in Coconut source)
            if _coconut_match_check_4:  #661 (line in Coconut source)
                program = _coconut_match_set_name_program  #661 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #661 (line in Coconut source)
                if errors:  #661 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))((seqM)(  #669 (line in Coconut source)
                        _say(  #662 (line in Coconut source)
                            program.plain,  #663 (line in Coconut source)
                            Error(),  #664 (line in Coconut source)
                            "\n".join(  #665 (line in Coconut source)
                                [f"shake: {line}" for line in "\n".join(errors).splitlines() if line])),  #666 (line in Coconut source)
                        _show_help(program, False)), exitFailure)  #669 (line in Coconut source)
                else:  #661 (line in Coconut source)
                    _coconut_match_check_4 = False  #661 (line in Coconut source)

        if not _coconut_match_check_4:  #671 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #671 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("program" not in _coconut_match_kwargs):  #671 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_args[0]  #671 (line in Coconut source)
                if not _coconut_match_kwargs:  #671 (line in Coconut source)
                    _coconut_match_check_4 = True  #671 (line in Coconut source)
            if _coconut_match_check_4:  #671 (line in Coconut source)
                program = _coconut_match_set_name_program  #671 (line in Coconut source)
                if program.extras.help:  #671 (line in Coconut source)

                    return _coconut_tail_call_of(_show_help)(program, True)  #671 (line in Coconut source)
                else:  #671 (line in Coconut source)
                    _coconut_match_check_4 = False  #671 (line in Coconut source)

        if not _coconut_match_check_4:  #672 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #672 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("program" not in _coconut_match_kwargs):  #672 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_args[0]  #672 (line in Coconut source)
                if not _coconut_match_kwargs:  #672 (line in Coconut source)
                    _coconut_match_check_4 = True  #672 (line in Coconut source)
            if _coconut_match_check_4:  #672 (line in Coconut source)
                program = _coconut_match_set_name_program  #672 (line in Coconut source)
                if program.extras.version:  #672 (line in Coconut source)

                    return _coconut_tail_call_of(_say)(program.plain, Info(), "Shake build system, version 0.19.9 (in Coconut)")  #673 (line in Coconut source)
                else:  #672 (line in Coconut source)
                    _coconut_match_check_4 = False  #672 (line in Coconut source)

        if not _coconut_match_check_4:  #674 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #674 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("program" not in _coconut_match_kwargs) and ("given" not in _coconut_match_kwargs) and ("targets" not in _coconut_match_kwargs):  #674 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_args[0]  #674 (line in Coconut source)
                _coconut_match_set_name_given = _coconut_match_args[1]  #674 (line in Coconut source)
                _coconut_match_set_name_targets = _coconut_match_args[2]  #674 (line in Coconut source)
                if not _coconut_match_kwargs:  #674 (line in Coconut source)
                    _coconut_match_check_4 = True  #674 (line in Coconut source)
            if _coconut_match_check_4:  #674 (line in Coconut source)
                program = _coconut_match_set_name_program  #674 (line in Coconut source)
                given = _coconut_match_set_name_given  #674 (line in Coconut source)
                targets = _coconut_match_set_name_targets  #674 (line in Coconut source)

                return _coconut_tail_call_of(_build)(program, given, targets)  #674 (line in Coconut source)



        if _coconut_match_check_4 is False:  #654 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _start', _coconut_match_args, _coconut_match_kwargs)  #654 (line in Coconut source)




def _changed_fields(before: ShakeOptions, after: ShakeOptions) -> T.List[str]:  #677 (line in Coconut source)
    return [f"  - {name}: {old} => {new}"  #678 (line in Coconut source)
        for name, old, new in zip(ShakeOptions._fields, before, after)  #679 (line in Coconut source)
        if old != new and not callable(new)]  #680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed_fields)  #677 (line in Coconut source)


@do  #684 (line in Coconut source)
@_coconut_lazy_annotated  #685 (line in Coconut source)
async def _show_help(program: _Invocation, long: bool) -> IO[Unit]:  #685 (line in Coconut source)
    name = await getProgName  #686 (line in Coconut source)
    targets, suffix = await (  #687 (line in Coconut source)
        catch(_help_targets(program), _coconut_partial(_no_targets, program)) if long else pure(([], [])))  #688 (line in Coconut source)
    changes = _changed_fields(program.before, program.opts) if long else []  #690 (line in Coconut source)

    def section(title: str, lines: T.List[str]) -> T.List[str]:  #692 (line in Coconut source)
        return (["", *([title,] if title else []), *lines] if lines else [])  #693 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(section, None, lambda: {"str": lambda: str, "T": lambda: T})  #692 (line in Coconut source)


    return program.plain.shakeOutput(Error(), "\n".join([  #696 (line in Coconut source)
        f"Usage: {name} [options] [target] ...",  #697 (line in Coconut source)
        *section(  #698 (line in Coconut source)
            "Standard options:" if program.users else "Options:",  #699 (line in Coconut source)
            list(flatten(map(_shown_descr, program.ours)))),  #700 (line in Coconut source)
        *section("Extra options:", list(flatten(map(_shown_descr, program.users)))),  #702 (line in Coconut source)
        *section("Changed ShakeOptions:", changes),  #703 (line in Coconut source)
        *section("Targets:", targets),  #704 (line in Coconut source)
        *section("", suffix)]))  #705 (line in Coconut source)



@_coconut_tco  #709 (line in Coconut source)
def _no_targets(  #709 (line in Coconut source)
    program: _Invocation,  #710 (line in Coconut source)
    exc: SomeException  #711 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[T.List[str], T.List[str]])]:  #712 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #713 (line in Coconut source)
        lambda _: ([], []),  #714 (line in Coconut source)
        _say(program.plain, Info(), f"Failure to collect targets: {exc}"))  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_targets)  #709 (line in Coconut source)


@do  #718 (line in Coconut source)
@_coconut_lazy_annotated  #719 (line in Coconut source)
async def _help_targets(program: _Invocation) -> IO[(_coconut.typing.Tuple[T.List[str], T.List[str]])]:  #719 (line in Coconut source)
    found = await program.act(program.opts, [], [])  #720 (line in Coconut source)
    _coconut_match_to_0 = found  #721 (line in Coconut source)
    _coconut_match_check_5 = False  #721 (line in Coconut source)
    if TYPE_CHECKING:  #721 (line in Coconut source)
        _coconut_match_set_name_rules = _coconut.unmatched  #721 (line in Coconut source)
        rules = _coconut.unmatched  #721 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #721 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #721 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #721 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_temp_24[0]  #721 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_25) == 2):  #721 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_25[1]  #721 (line in Coconut source)
                _coconut_match_check_5 = True  #721 (line in Coconut source)
    if _coconut_match_check_5:  #721 (line in Coconut source)
        rules = _coconut_match_set_name_rules  #721 (line in Coconut source)
    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #721 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Just((_, rules)) in found:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #721 (line in Coconut source)
    if _coconut_match_check_5:  #721 (line in Coconut source)
        targets = await getTargets(program.opts, rules)  #722 (line in Coconut source)
        suffix = await getHelpSuffix(program.opts, rules)  #723 (line in Coconut source)
        return pure(([  #724 (line in Coconut source)
                    f"  - {name}{maybe('', lambda doc: f' - {doc}', doc)}"  #727 (line in Coconut source)
                    for name, doc in targets],  #728 (line in Coconut source)
                suffix))  #730 (line in Coconut source)
    return pure(([], []))  #733 (line in Coconut source)



if TYPE_CHECKING:  #736 (line in Coconut source)
    @_coconut_tco  #736 (line in Coconut source)
    def _rules_of(extras: _Extras, rules: Rules[T.Any]) -> Rules[T.Any]:  #736 (line in Coconut source)

        if not extras.build:  #738 (line in Coconut source)
            return withoutActions(rules)  #738 (line in Coconut source)
        if extras.list or extras.sanity or extras.remove:  #739 (line in Coconut source)
            return (seqM)(  #743 (line in Coconut source)
                action((  #739 (line in Coconut source)
                seqM)(  #742 (line in Coconut source)
                (seqM)(  #741 (line in Coconut source)
                (actionShareRemove(extras.remove) if extras.remove else pure(())),  #740 (line in Coconut source)
                (actionShareList if extras.list else pure(()))),  #741 (line in Coconut source)
                (actionShareSanity if extras.sanity else pure(())))),  #742 (line in Coconut source)
                withoutActions(rules))  #743 (line in Coconut source)
        return rules  #744 (line in Coconut source)


else:  #736 (line in Coconut source)
    @_coconut_tco  #736 (line in Coconut source)
    @_coconut_match_params('0 extras, rules', {"extras": '_Extras', "rules": 'Rules[T.Any]', "return": 'Rules[T.Any]'})  #736 (line in Coconut source)
    def _rules_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #736 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #736 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #736 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #736 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #736 (line in Coconut source)
        if not _coconut_match_check_6:  #738 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #738 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("extras" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rules" in _coconut_match_kwargs)):  #738 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("extras")  #738 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rules")  #738 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_match_temp_26  #738 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_27  #738 (line in Coconut source)
                if not _coconut_match_kwargs:  #738 (line in Coconut source)
                    _coconut_match_check_6 = True  #738 (line in Coconut source)
            if _coconut_match_check_6:  #738 (line in Coconut source)
                extras = _coconut_match_set_name_extras  #738 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #738 (line in Coconut source)
                if not extras.build:  #738 (line in Coconut source)

                    return _coconut_tail_call_of(withoutActions)(rules)  #738 (line in Coconut source)
                else:  #738 (line in Coconut source)
                    _coconut_match_check_6 = False  #738 (line in Coconut source)

        if not _coconut_match_check_6:  #739 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #739 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("extras" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rules" in _coconut_match_kwargs)):  #739 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("extras")  #739 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rules")  #739 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_match_temp_28  #739 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_29  #739 (line in Coconut source)
                if not _coconut_match_kwargs:  #739 (line in Coconut source)
                    _coconut_match_check_6 = True  #739 (line in Coconut source)
            if _coconut_match_check_6:  #739 (line in Coconut source)
                extras = _coconut_match_set_name_extras  #739 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #739 (line in Coconut source)
                if extras.list or extras.sanity or extras.remove:  #739 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(  #743 (line in Coconut source)
                        action((  #739 (line in Coconut source)
                        seqM)(  #742 (line in Coconut source)
                        (seqM)(  #741 (line in Coconut source)
                        (actionShareRemove(extras.remove) if extras.remove else pure(())),  #740 (line in Coconut source)
                        (actionShareList if extras.list else pure(()))),  #741 (line in Coconut source)
                        (actionShareSanity if extras.sanity else pure(())))),  #742 (line in Coconut source)
                        withoutActions(rules))  #743 (line in Coconut source)
                else:  #739 (line in Coconut source)
                    _coconut_match_check_6 = False  #739 (line in Coconut source)

        if not _coconut_match_check_6:  #744 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #744 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rules" in _coconut_match_kwargs)):  #744 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rules")  #744 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_30  #744 (line in Coconut source)
                if not _coconut_match_kwargs:  #744 (line in Coconut source)
                    _coconut_match_check_6 = True  #744 (line in Coconut source)
            if _coconut_match_check_6:  #744 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #744 (line in Coconut source)

                return rules  #744 (line in Coconut source)



        if _coconut_match_check_6 is False:  #736 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rules_of', _coconut_match_args, _coconut_match_kwargs)  #736 (line in Coconut source)




@_coconut_tco  #747 (line in Coconut source)
def _build(  #747 (line in Coconut source)
    program: _Invocation,  #748 (line in Coconut source)
    given: T.List[T.Any],  #749 (line in Coconut source)
    targets: T.List[str]  #750 (line in Coconut source)
    ) -> IO[Unit]:  #751 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(when(program.extras.sleep, sleep(1)), maybe(  #752 (line in Coconut source)
        ident, _coconut_partial(_coconut_partial, withCurrentDirectory), program.extras.directory  #753 (line in Coconut source)
        )(_build_here(program, given, targets)))  #754 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build)  #747 (line in Coconut source)


@do  #757 (line in Coconut source)
@_coconut_lazy_annotated  #758 (line in Coconut source)
async def _build_here(  #758 (line in Coconut source)
    program: _Invocation,  #759 (line in Coconut source)
    given: T.List[T.Any],  #760 (line in Coconut source)
    targets: T.List[str]  #761 (line in Coconut source)
    ) -> IO[Unit]:  #762 (line in Coconut source)
    if program.extras.print_directory:  #763 (line in Coconut source)
        await IO(_working_directory).__bind__(  #764 (line in Coconut source)
            lambda path: _say(program.plain, Info(), f"shake: In directory `{path}'"))  #765 (line in Coconut source)
    found = await program.act(program.opts, given, targets)  #767 (line in Coconut source)
    _coconut_match_to_1 = found  #768 (line in Coconut source)
    _coconut_match_check_7 = False  #768 (line in Coconut source)
    if TYPE_CHECKING:  #768 (line in Coconut source)
        _coconut_match_set_name_opts = _coconut.unmatched  #768 (line in Coconut source)
        _coconut_match_set_name_rules = _coconut.unmatched  #768 (line in Coconut source)
        opts = _coconut.unmatched  #768 (line in Coconut source)
        rules = _coconut.unmatched  #768 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #768 (line in Coconut source)
        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #768 (line in Coconut source)
        if _coconut_match_temp_31 is not None:  #768 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_temp_31[0]  #768 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) == 2):  #768 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_32[0]  #768 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_32[1]  #768 (line in Coconut source)
                _coconut_match_check_7 = True  #768 (line in Coconut source)
    if _coconut_match_check_7:  #768 (line in Coconut source)
        opts = _coconut_match_set_name_opts  #768 (line in Coconut source)
        rules = _coconut_match_set_name_rules  #768 (line in Coconut source)
    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #768 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Just((opts, rules)) in found:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #768 (line in Coconut source)
    if _coconut_match_check_7:  #768 (line in Coconut source)
        # (the time includes neither what's before the rules nor sleeping)
        seconds, result = await duration(  #770 (line in Coconut source)
            try_(shake(opts, _rules_of(program.extras, rules))))  #771 (line in Coconut source)
        return _finish(  #773 (line in Coconut source)
            opts._replace(shakeOutput=program.plain.shakeOutput),  #774 (line in Coconut source)
            program.extras,  #775 (line in Coconut source)
            seconds,  #776 (line in Coconut source)
            result)  #777 (line in Coconut source)
    return pure(())  #779 (line in Coconut source)



@_coconut_tco  #782 (line in Coconut source)
def _working_directory() -> str:  #782 (line in Coconut source)
    import os  #783 (line in Coconut source)
    return _coconut_tail_call_of(os.getcwd)()  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_working_directory)  #782 (line in Coconut source)


if TYPE_CHECKING:  #787 (line in Coconut source)
    @_coconut_tco  #787 (line in Coconut source)
    def _finish(opts: ShakeOptions, extras: _Extras, seconds: float, result: Either[BaseException, Unit]) -> IO[Unit]:  #787 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #802 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #803 (line in Coconut source)
        if fromEnum(opts.shakeVerbosity) < fromEnum(Info()) or not extras.time:  #799 (line in Coconut source)
            return either(throwIO, pure, result)  #801 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #802 (line in Coconut source)
            _coconut_case_exc_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #802 (line in Coconut source)
            if extras.exception:  #802 (line in Coconut source)
                return throwIO(_coconut_case_exc_0)  #802 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #803 (line in Coconut source)
            _coconut_case_exc_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #803 (line in Coconut source)
            return ((seqM)(  #805 (line in Coconut source)
                _say(opts, Error(), _color(Red(), str(_coconut_case_exc_1)) if opts.shakeColor else str(_coconut_case_exc_1)),  #804 (line in Coconut source)
                exitFailure))  #805 (line in Coconut source)
        _coconut_where_text_0 = f"Build completed in {showDuration(seconds)}"  #810 (line in Coconut source)


        return _say(  #807 (line in Coconut source)
            opts, Info(), _color(Green(), _coconut_where_text_0) if opts.shakeColor else _coconut_where_text_0)  #808 (line in Coconut source)

else:  #787 (line in Coconut source)
    @_coconut_tco  #787 (line in Coconut source)
    @_coconut_match_params('0 opts, extras, seconds, result', {"opts": 'ShakeOptions', "extras": '_Extras', "seconds": 'float', "result": 'Either[BaseException, Unit]', "return": 'IO[Unit]'})  #787 (line in Coconut source)
    def _finish(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #787 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #787 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #787 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #787 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #787 (line in Coconut source)
        if not TYPE_CHECKING:  #787 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_sentinel  #787 (line in Coconut source)
        if not _coconut_match_check_8:  #794 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #794 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("opts" not in _coconut_match_kwargs) and ("extras" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("result" in _coconut_match_kwargs)):  #794 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #794 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_match_args[1]  #794 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("result")  #794 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_34  #794 (line in Coconut source)
                if not _coconut_match_kwargs:  #794 (line in Coconut source)
                    _coconut_match_check_8 = True  #794 (line in Coconut source)
            if _coconut_match_check_8:  #794 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #794 (line in Coconut source)
                extras = _coconut_match_set_name_extras  #794 (line in Coconut source)
                result = _coconut_match_set_name_result  #794 (line in Coconut source)
                if fromEnum(opts.shakeVerbosity) < fromEnum(Info()) or not extras.time:  #799 (line in Coconut source)

                    return _coconut_tail_call_of(either)(throwIO, pure, result)  #801 (line in Coconut source)
                else:  #799 (line in Coconut source)
                    _coconut_match_check_8 = False  #794 (line in Coconut source)

        if not _coconut_match_check_8:  #802 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #802 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("extras" not in _coconut_match_kwargs):  #802 (line in Coconut source)
                _coconut_match_set_name_extras = _coconut_match_args[1]  #802 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[3]  #802 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #802 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_35, Left, 'Left', 1)  # type: _coconut_matched_fields  #802 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #802 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_33[0]  #802 (line in Coconut source)
                        if not _coconut_match_kwargs:  #802 (line in Coconut source)
                            _coconut_match_check_8 = True  #802 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #802 (line in Coconut source)
                        _coconut_match_check_8 = None  #802 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_35, Left, 'Left', 1, ())  #802 (line in Coconut source)
            if _coconut_match_check_8:  #802 (line in Coconut source)
                extras = _coconut_match_set_name_extras  #802 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #802 (line in Coconut source)
                if extras.exception:  #802 (line in Coconut source)

                    return _coconut_tail_call_of(throwIO)(exc)  #802 (line in Coconut source)
                else:  #802 (line in Coconut source)
                    _coconut_match_check_8 = False  #802 (line in Coconut source)

        if not _coconut_match_check_8:  #803 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #803 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("opts" not in _coconut_match_kwargs):  #803 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #803 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[3]  #803 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_33 is _coconut_match_temp_36 or _coconut.isinstance(_coconut_match_temp_36, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #803 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_33 is not _coconut_match_temp_36 else _coconut_match_temp_36  # type: _coconut_matched_fields  #803 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #803 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_37[0]  #803 (line in Coconut source)
                        if not _coconut_match_kwargs:  #803 (line in Coconut source)
                            _coconut_match_check_8 = True  #803 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #803 (line in Coconut source)
                        _coconut_match_check_8 = None  #803 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_36, Left, 'Left', 1, ())  #803 (line in Coconut source)
            if _coconut_match_check_8:  #803 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #803 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #803 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(  #805 (line in Coconut source)
                    _say(opts, Error(), _color(Red(), str(exc)) if opts.shakeColor else str(exc)),  #804 (line in Coconut source)
                    exitFailure)  #805 (line in Coconut source)

        if not _coconut_match_check_8:  #807 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #807 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("opts" not in _coconut_match_kwargs) and ("seconds" not in _coconut_match_kwargs):  #807 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #807 (line in Coconut source)
                _coconut_match_set_name_seconds = _coconut_match_args[2]  #807 (line in Coconut source)
                if not _coconut_match_kwargs:  #807 (line in Coconut source)
                    _coconut_match_check_8 = True  #807 (line in Coconut source)
            if _coconut_match_check_8:  #807 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #807 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #807 (line in Coconut source)

                _coconut_where_text_0 = f"Build completed in {showDuration(seconds)}"  #810 (line in Coconut source)


                return _coconut_tail_call_of(_say)(  #807 (line in Coconut source)
                    opts, Info(), _color(Green(), _coconut_where_text_0) if opts.shakeColor else _coconut_where_text_0)  #808 (line in Coconut source)


        if not _coconut_match_check_8:  #787 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finish', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_3)  #787 (line in Coconut source)




__all__ = [  #813 (line in Coconut source)
    "shakeOptDescrs",  #814 (line in Coconut source)
    "shakeArgs",  #815 (line in Coconut source)
    "shakeArgsWith",  #816 (line in Coconut source)
    "shakeArgsOptionsWith"]  #817 (line in Coconut source)
