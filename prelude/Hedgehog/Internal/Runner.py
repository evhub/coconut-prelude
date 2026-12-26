#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa0c9bf6f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Hedgehog/Internal/Runner.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hedgehog.Internal.Runner: running properties, and shrinking what fails.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
import os as _os  #6 (line in Coconut source)
import sys as _sys  #7 (line in Coconut source)
import threading as _threading  #8 (line in Coconut source)
import time as _time  #9 (line in Coconut source)

from prelude.base.classes import mappend  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Data.IORef import IORef  #14 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #14 (line in Coconut source)
from prelude.Data.IORef import readIORef  #14 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #14 (line in Coconut source)
from prelude.Hedgehog.Internal import Seed as _Seed  #15 (line in Coconut source)
from prelude.Hedgehog.Internal.Program import Halted  #16 (line in Coconut source)
from prelude.Hedgehog.Internal.Program import Program  #16 (line in Coconut source)
from prelude.Hedgehog.Internal.Program import evaluate  #16 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Coverage  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import EarlyTermination  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Failure  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Group  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import NoConfidenceTermination  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Property  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import PropertyConfig  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import PropertyName  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import PropertyT  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Skip  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import SkipNothing  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import SkipToShrink  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import combineCoverage  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import confidenceFailure  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import confidenceSuccess  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import coverageSuccess  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import journalCoverage  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import toSkip  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import withSkip  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import withTests  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Failed  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import GaveUp  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import OK  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Paint  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Progress  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Report  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Result  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Running  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Shrinking  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Summary  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import fromResult  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import journalLogs  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import mkFailure  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import paintColor  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import paintNothing  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import renderProgress  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import renderResult  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import renderSummary  #36 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import Seed  #51 (line in Coconut source)
from prelude.Hedgehog.Internal.Tree import Effect  #52 (line in Coconut source)
from prelude.Hedgehog.Internal.Tree import Node  #52 (line in Coconut source)
from prelude.Hedgehog.Internal.Tree import Step  #52 (line in Coconut source)
from prelude.Hedgehog.Range import Size  #53 (line in Coconut source)
from prelude.System.Console.ANSI import clearFromCursorToScreenEndCode  #54 (line in Coconut source)
from prelude.System.Console.ANSI import cursorUpLineCode  #54 (line in Coconut source)
from prelude.System.Console.ANSI import hSupportsANSI  #54 (line in Coconut source)


# Running one test. (These run in IO's place, as plain functions.)


@_coconut_tco  #64 (line in Coconut source)
def _forced(step: Step[T.Any]) -> _coconut.typing.Optional[Node[T.Any]]:  #64 (line in Coconut source)
    if (isinstance)(step, Effect):  #65 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(step.action)  #65 (line in Coconut source)
    return step  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forced)  #64 (line in Coconut source)


def _is_failure(node: _coconut.typing.Optional[Node[T.Any]]) -> bool:  #68 (line in Coconut source)
    return (node is not None and (isinstance)(node.value, Halted))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_failure)  #68 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _run_retrying(retries: int, tree: _coconut.typing.Callable[[], Step[T.Any]]) -> _coconut.typing.Optional[Node[T.Any]]:  #73 (line in Coconut source)
    """Runs a test until it fails, up to so many more times."""  #74 (line in Coconut source)
    while True:  #73 (line in Coconut source)
        node = _forced(tree())  #75 (line in Coconut source)
        if retries <= 0 or _is_failure(node):  #77 (line in Coconut source)
            return node  #77 (line in Coconut source)
        try:  #77 (line in Coconut source)
            _coconut_tre_check_0 = _run_retrying is _coconut_recursive_func_0  #77 (line in Coconut source)
        except _coconut.NameError:  #77 (line in Coconut source)
            _coconut_tre_check_0 = False  #77 (line in Coconut source)
        if _coconut_tre_check_0:  #77 (line in Coconut source)
            (retries, tree,) = (retries - 1, tree,)  #77 (line in Coconut source)
            continue  #77 (line in Coconut source)
        else:  #77 (line in Coconut source)
            return _coconut_tail_call_of(_run_retrying)(retries - 1, tree)  #77 (line in Coconut source)
        return None  #73 (line in Coconut source)


_coconut_recursive_func_0 = _run_retrying  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_retrying)  #73 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def _smallest(  #81 (line in Coconut source)
    config: PropertyConfig,  #82 (line in Coconut source)
    update: _coconut.typing.Callable[[Progress], None],  #83 (line in Coconut source)
    path: T.Tuple[int, ...],  #84 (line in Coconut source)
    node: Node[T.Any]  #85 (line in Coconut source)
    ) -> Result:  #86 (line in Coconut source)
    """takeSmallest: goes to the first shrink that fails too, for as long as there is one."""  #87 (line in Coconut source)
    while True:  #81 (line in Coconut source)
        failed = mkFailure(len(path), path, None, node.value.failure, node.journal)  #88 (line in Coconut source)
        update(Shrinking(failed))  #89 (line in Coconut source)
        smaller = None if len(path) >= config.propertyShrinkLimit else next((  #90 (line in Coconut source)
                (i, child)  #92 (line in Coconut source)
                for i, tree in enumerate(node.children())  #93 (line in Coconut source)
                for child in [_run_retrying(config.propertyShrinkRetries, tree),]  #94 (line in Coconut source)
                if _is_failure(child)),  #95 (line in Coconut source)
            None)  #97 (line in Coconut source)
        if smaller is None:  #99 (line in Coconut source)
            return _coconut_tail_call_of(Failed)(failed)  #100 (line in Coconut source)
        i, child = smaller  #101 (line in Coconut source)
        try:  #102 (line in Coconut source)
            _coconut_tre_check_0 = _smallest is _coconut_recursive_func_1  #102 (line in Coconut source)
        except _coconut.NameError:  #102 (line in Coconut source)
            _coconut_tre_check_0 = False  #102 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #102 (line in Coconut source)
            (config, update, path, node,) = (config, update, path + (i,), T.cast(Node[T.Any], child),)  #102 (line in Coconut source)
            continue  #102 (line in Coconut source)
        else:  #102 (line in Coconut source)
            return _coconut_tail_call_of(_smallest)(config, update, path + (i,), T.cast(Node[T.Any], child))  #102 (line in Coconut source)
        return None  #81 (line in Coconut source)


_coconut_recursive_func_1 = _smallest  #81 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smallest)  #81 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _shrunk_to(  #105 (line in Coconut source)
    path: T.Tuple[int, ...],  #106 (line in Coconut source)
    left: T.Tuple[int, ...],  #107 (line in Coconut source)
    node: _coconut.typing.Optional[Node[T.Any]]  #108 (line in Coconut source)
    ) -> Result:  #109 (line in Coconut source)
    """skipToShrink: takes the shrinks in a path, without looking for others."""  #110 (line in Coconut source)
    while True:  #105 (line in Coconut source)
        if node is None:  #111 (line in Coconut source)
            return _coconut_tail_call_of(GaveUp)()  #112 (line in Coconut source)
        if not left:  #113 (line in Coconut source)
            if _is_failure(node):  #116 (line in Coconut source)
                return _coconut_tail_call_of(Failed)(mkFailure(len(path), path, None, node.value.failure, node.journal))  #115 (line in Coconut source)
            return _coconut_tail_call_of(OK)()  #117 (line in Coconut source)
        tree = next(iter(_coconut_iter_getitem(node.children(), _coconut.slice(left[0], None))), None)  #119 (line in Coconut source)
        if tree is None:  #120 (line in Coconut source)
            return _coconut_tail_call_of(GaveUp)()  #120 (line in Coconut source)
        try:  #120 (line in Coconut source)
            _coconut_tre_check_0 = _shrunk_to is _coconut_recursive_func_2  #120 (line in Coconut source)
        except _coconut.NameError:  #120 (line in Coconut source)
            _coconut_tre_check_0 = False  #120 (line in Coconut source)
        if _coconut_tre_check_0:  #120 (line in Coconut source)
            (path, left, node,) = (path, left[1:], _forced(tree()),)  #120 (line in Coconut source)
            continue  #120 (line in Coconut source)
        else:  #120 (line in Coconut source)
            return _coconut_tail_call_of(_shrunk_to)(path, left[1:], _forced(tree()))  #120 (line in Coconut source)
        return None  #105 (line in Coconut source)





_coconut_recursive_func_2 = _shrunk_to  #105 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrunk_to)  #105 (line in Coconut source)


# Running a property:
class _Run(_coconut.NamedTuple("_Run", [("config", 'PropertyConfig'), ("seed", 'Seed'), ("program", 'Program'), ("skip", 'Skip'), ("update", '_coconut.typing.Callable[[Report[Progress]], None]')])):  #126 (line in Coconut source)
    """What stays the same while a property runs."""  #133 (line in Coconut source)


    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('config', 'seed', 'program', 'skip', 'update')  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        config: PropertyConfig  #126 (line in Coconut source)
        seed: Seed  #126 (line in Coconut source)
        program: Program  #126 (line in Coconut source)
        skip: Skip  #126 (line in Coconut source)
        update: _coconut.typing.Callable[[Report[Progress]], None]  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (config, seed, program, skip, update,) = _coconut.data_field_getters(5)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('config', 'seed', 'program', 'skip', 'update'))  #126 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def checkReport(  #136 (line in Coconut source)
    config: PropertyConfig,  #137 (line in Coconut source)
    size: Size,  #138 (line in Coconut source)
    seed: Seed,  #139 (line in Coconut source)
    m: PropertyT[IO, T.Any],  #140 (line in Coconut source)
    update: _coconut.typing.Callable[[Report[Progress]], None]  #141 (line in Coconut source)
    ) -> IO[Report[Result]]:  #142 (line in Coconut source)
    """
    checkReport
        :: (MonadIO m, MonadCatch m)
        => PropertyConfig -> Size -> Seed -> PropertyT m () -> (Report Progress -> m ()) -> m (Report Result)
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _tests(  #148 (line in Coconut source)
        _Run(  #149 (line in Coconut source)
            config,  #150 (line in Coconut source)
            seed,  #151 (line in Coconut source)
            m.program,  #152 (line in Coconut source)
            _detected_skip() if config.propertySkip is None else config.propertySkip,  #153 (line in Coconut source)
            update),  #154 (line in Coconut source)
        0, 0, size, seed, {}))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkReport)  #136 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _detected_skip() -> Skip:  #160 (line in Coconut source)
    return _coconut_tail_call_of(toSkip)(_os.environ.get("HEDGEHOG_SKIP", ""))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detected_skip)  #160 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _tests(  #163 (line in Coconut source)
    run: _Run,  #164 (line in Coconut source)
    tests: int,  #165 (line in Coconut source)
    discards: int,  #166 (line in Coconut source)
    size: Size,  #167 (line in Coconut source)
    seed: Seed,  #168 (line in Coconut source)
    coverage: Coverage[int]  #169 (line in Coconut source)
    ) -> Report[Result]:  #170 (line in Coconut source)
    """Runs the rest of a property's tests, after so many."""  #171 (line in Coconut source)
    while True:  #163 (line in Coconut source)
        run.update(Report(tests, discards, coverage, run.seed, Running()))  #172 (line in Coconut source)
        ending = _ending(run, tests, coverage)  #173 (line in Coconut source)
        if ending is not None:  #174 (line in Coconut source)
            return _coconut_tail_call_of(Report)(tests, discards, coverage, run.seed, ending)  #175 (line in Coconut source)
        if discards >= run.config.propertyDiscardLimit:  #176 (line in Coconut source)
            return _coconut_tail_call_of(Report)(tests, discards, coverage, run.seed, GaveUp())  #177 (line in Coconut source)
        s0, s1 = _Seed.split(seed)  #178 (line in Coconut source)
        now = size % 100  #179 (line in Coconut source)
        skipped_tests, skipped_discards = (  #180 (line in Coconut source)
            (0, 0) if (isinstance)(run.skip, SkipNothing) else run.skip[:2])  #181 (line in Coconut source)
        if skipped_tests > tests + 1:  #183 (line in Coconut source)
            try:  #184 (line in Coconut source)
                _coconut_tre_check_0 = _tests is _coconut_recursive_func_3  #184 (line in Coconut source)
            except _coconut.NameError:  #184 (line in Coconut source)
                _coconut_tre_check_0 = False  #184 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #184 (line in Coconut source)
                (run, tests, discards, size, seed, coverage,) = (run, tests + 1, discards, now + 1, s1, coverage,)  #184 (line in Coconut source)
                continue  #184 (line in Coconut source)
            else:  #184 (line in Coconut source)
                return _coconut_tail_call_of(_tests)(run, tests + 1, discards, now + 1, s1, coverage)  #184 (line in Coconut source)

        if skipped_discards > discards:  #185 (line in Coconut source)
            try:  #186 (line in Coconut source)
                _coconut_tre_check_0 = _tests is _coconut_recursive_func_3  #186 (line in Coconut source)
            except _coconut.NameError:  #186 (line in Coconut source)
                _coconut_tre_check_0 = False  #186 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #186 (line in Coconut source)
                (run, tests, discards, size, seed, coverage,) = (run, tests, discards + 1, now + 1, s1, coverage,)  #186 (line in Coconut source)
                continue  #186 (line in Coconut source)
            else:  #186 (line in Coconut source)
                return _coconut_tail_call_of(_tests)(run, tests, discards + 1, now + 1, s1, coverage)  #186 (line in Coconut source)

        node = _forced(evaluate(run.program, now, s0))  #187 (line in Coconut source)
        result = _outcome(  #188 (line in Coconut source)
            run, node, lambda status: Report(tests + 1, discards, coverage, run.seed, status))  #189 (line in Coconut source)
        if result is not None:  #191 (line in Coconut source)
            return _coconut_tail_call_of(Report)(tests + 1, discards, coverage, run.seed, result)  #192 (line in Coconut source)
        if node is None:  #193 (line in Coconut source)
            return _coconut_tail_call_of(_tests)(run, tests, discards + 1, now + 1, s1, coverage)  #194 (line in Coconut source)
        covered = combineCoverage(coverage, journalCoverage(journalLogs(node.journal)))  #195 (line in Coconut source)
        return _coconut_tail_call_of(_tests)(run, tests + 1, discards, now + 1, s1, covered)  #196 (line in Coconut source)
        return None  #163 (line in Coconut source)


_coconut_recursive_func_3 = _tests  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tests)  #163 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _outcome(  #199 (line in Coconut source)
    run: _Run,  #200 (line in Coconut source)
    node: _coconut.typing.Optional[Node[T.Any]],  #201 (line in Coconut source)
    report: _coconut.typing.Callable[[Progress], Report[Progress]]) -> _coconut.typing.Optional[Result]:  #202 (line in Coconut source)
    """How the property ends with this test, or None if it goes on."""  #204 (line in Coconut source)
    _coconut_match_to_0 = run.skip  #205 (line in Coconut source)
    _coconut_match_check_0 = False  #205 (line in Coconut source)
    if TYPE_CHECKING:  #205 (line in Coconut source)
        _coconut_match_set_name_path = _coconut_sentinel  #205 (line in Coconut source)
        path = _coconut_sentinel  #205 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, SkipToShrink):  #205 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, SkipToShrink, 'SkipToShrink', 3)  # type: _coconut_matched_fields  #205 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #205 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_0[2]  #205 (line in Coconut source)
            _coconut_match_check_0 = True  #205 (line in Coconut source)
    if _coconut_match_check_0:  #205 (line in Coconut source)
        path = _coconut_match_set_name_path  #205 (line in Coconut source)
    if _coconut_match_check_0:  #205 (line in Coconut source)
        return _coconut_tail_call_of(_shrunk_to)(path, path, node)  #206 (line in Coconut source)
    elif TYPE_CHECKING:  #206 (line in Coconut source)
        try: assert not _coconut.isinstance(run.skip, _coconut.unhandled_data_type(SkipToShrink, 3)[0] or SkipToShrink)  #206 (line in Coconut source)
        finally: pass  #206 (line in Coconut source)
    if node is not None and _is_failure(node):  #209 (line in Coconut source)
        return _coconut_tail_call_of(_smallest)(run.config, _coconut_base_compose(report, (run.update, 0, False)), (), node)  #208 (line in Coconut source)
    return None  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outcome)  #199 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def _ending(run: _Run, tests: int, coverage: Coverage[int]) -> _coconut.typing.Optional[Result]:  #214 (line in Coconut source)
    """How the property ends, if that's enough tests."""  #215 (line in Coconut source)
    criteria = run.config.propertyTerminationCriteria  #216 (line in Coconut source)
    confidence = criteria.confidence  #217 (line in Coconut source)
    # (only looked at once in a while, since each look is another chance of being wrong)
    is_checkpoint = confidence is not None and tests > 0 and tests % 100 == 0  #219 (line in Coconut source)
    reached = is_checkpoint and confidenceSuccess(tests, confidence or 1, coverage)  #220 (line in Coconut source)
    unreachable = is_checkpoint and confidenceFailure(tests, confidence or 1, coverage)  #221 (line in Coconut source)
    is_enough = (  #222 (line in Coconut source)
        tests >= 100 and (reached or unreachable)  #223 (line in Coconut source)
        if (isinstance)(criteria, EarlyTermination)  #224 (line in Coconut source)
        else tests >= criteria.tests)  #225 (line in Coconut source)
    if not is_enough:  #227 (line in Coconut source)
        return None  #228 (line in Coconut source)
    is_covered = coverageSuccess(tests, coverage)  #229 (line in Coconut source)
    is_ok = (  #230 (line in Coconut source)
        not (isinstance)(run.skip, SkipNothing)  #231 (line in Coconut source)
        or is_covered and ((isinstance)(criteria, NoConfidenceTermination) or reached))  #232 (line in Coconut source)
    problem = (  #234 (line in Coconut source)
        "Labels not sufficiently covered after"  #235 (line in Coconut source)
        if (isinstance)(criteria, NoConfidenceTermination)  #236 (line in Coconut source)
        else "Test coverage cannot be reached after")  #237 (line in Coconut source)
    if is_ok:  #241 (line in Coconut source)
        return _coconut_tail_call_of(OK)()  #240 (line in Coconut source)
    return _coconut_tail_call_of(Failed)(  #242 (line in Coconut source)
            mkFailure(0, (), coverage, Failure(None, f"{problem} {tests} tests"), ()))  #243 (line in Coconut source)


# Showing progress. What's still changing is kept below what's finished, if
#  it's going to a terminal.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ending)  #214 (line in Coconut source)


class _Display(_coconut.NamedTuple("_Display", [("paint", 'Paint'), ("is_live", 'bool'), ("live", 'IORef[str]'), ("drawn_at", 'IORef[float]'), ("lock", 'T.Any')])):  #252 (line in Coconut source)
    """Where reports go."""  #259 (line in Coconut source)

    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ('paint', 'is_live', 'live', 'drawn_at', 'lock')  #252 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        paint: Paint  #252 (line in Coconut source)
        is_live: bool  #252 (line in Coconut source)
        live: IORef[str]  #252 (line in Coconut source)
        drawn_at: IORef[float]  #252 (line in Coconut source)
        lock: T.Any  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paint, is_live, live, drawn_at, lock,) = _coconut.data_field_getters(5)  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)

    def draw(self, finished: _coconut.typing.Optional[str], live: _coconut.typing.Callable[[], str], is_urgent: bool=False) -> None:  #261 (line in Coconut source)
        """Prints something that's finished, and replaces what's live."""  #262 (line in Coconut source)
        with self.lock:  #263 (line in Coconut source)
            now = _time.monotonic()  #264 (line in Coconut source)
            if finished is None and not (  #265 (line in Coconut source)
                self.is_live  #266 (line in Coconut source)
                and (is_urgent or now - unIO(readIORef(self.drawn_at)) > 0.05)):  #267 (line in Coconut source)
                return  #269 (line in Coconut source)
            old = unIO(readIORef(self.live))  #270 (line in Coconut source)
            new = live() if self.is_live else ""  #271 (line in Coconut source)
            _sys.stdout.write("".join([  #272 (line in Coconut source)
                cursorUpLineCode(  #273 (line in Coconut source)
                    old.count("\n")  #274 (line in Coconut source)
                ) + clearFromCursorToScreenEndCode if old else "",  #275 (line in Coconut source)
                "" if finished is None else finished + "\n",  #276 (line in Coconut source)
                new]))  #277 (line in Coconut source)
            _sys.stdout.flush()  #279 (line in Coconut source)
            unIO(writeIORef(self.live, new))  #280 (line in Coconut source)
            unIO(writeIORef(self.drawn_at, now))  #281 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paint', 'is_live', 'live', 'drawn_at', 'lock'))  #281 (line in Coconut source)

def _new_display(color: bool) -> _Display:  #284 (line in Coconut source)
    return _Display(  #285 (line in Coconut source)
        paintColor if color else paintNothing,  #286 (line in Coconut source)
        unIO(hSupportsANSI(_sys.stdout)),  #287 (line in Coconut source)
        IORef(""),  #288 (line in Coconut source)
        IORef(0.0),  #289 (line in Coconut source)
        _threading.Lock())  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_display)  #284 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def _lookup_bool(name: str) -> _coconut.typing.Optional[bool]:  #294 (line in Coconut source)
    return _coconut_tail_call_of({"0": False, "no": False, "false": False, "1": True, "yes": True, "true": True}.get)(  #295 (line in Coconut source)
        _os.environ.get(name, ""))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup_bool)  #294 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def _detected_color() -> bool:  #300 (line in Coconut source)
    _coconut_where_chosen_0 = _lookup_bool("HEDGEHOG_COLOR")  #303 (line in Coconut source)


    if _coconut_where_chosen_0 is None:  #301 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(hSupportsANSI(_sys.stdout))  #301 (line in Coconut source)
    return _coconut_where_chosen_0  #301 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detected_color)  #300 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def _detected_seed() -> Seed:  #306 (line in Coconut source)
    _coconut_match_to_1 = _os.environ.get("HEDGEHOG_SEED", "").split()  #307 (line in Coconut source)
    _coconut_match_check_1 = False  #307 (line in Coconut source)
    if TYPE_CHECKING:  #307 (line in Coconut source)
        _coconut_match_set_name_value = _coconut_sentinel  #307 (line in Coconut source)
        _coconut_match_set_name_gamma = _coconut_sentinel  #307 (line in Coconut source)
        value = _coconut_sentinel  #307 (line in Coconut source)
        gamma = _coconut_sentinel  #307 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_1) == 2):  #307 (line in Coconut source)
        _coconut_match_set_name_value = _coconut_match_to_1[0]  #307 (line in Coconut source)
        _coconut_match_set_name_gamma = _coconut_match_to_1[1]  #307 (line in Coconut source)
        _coconut_match_check_1 = True  #307 (line in Coconut source)
    if _coconut_match_check_1:  #307 (line in Coconut source)
        value = _coconut_match_set_name_value  #307 (line in Coconut source)
        gamma = _coconut_match_set_name_gamma  #307 (line in Coconut source)
    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_match_to_1, _coconut.str_like_types)):  #307 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [value, gamma] in _os.environ.get("HEDGEHOG_SEED", "").split():\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #307 (line in Coconut source)
    if _coconut_match_check_1:  #307 (line in Coconut source)
        if value.isdigit() and gamma.isdigit():  #308 (line in Coconut source)
            return _coconut_tail_call_of(Seed)(int(value), int(gamma))  #309 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(_Seed.random)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detected_seed)  #306 (line in Coconut source)


def _detected_workers() -> int:  #313 (line in Coconut source)
    _coconut_where_chosen_1 = _os.environ.get("HEDGEHOG_WORKERS", "")  #316 (line in Coconut source)


    return (int(_coconut_where_chosen_1) if _coconut_where_chosen_1.isdigit() else _os.cpu_count() or 1)  #314 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detected_workers)  #313 (line in Coconut source)


def _check_alone(size: Size, seed: Seed, prop: Property) -> Report[Result]:  #319 (line in Coconut source)
    """Runs a property on its own, and shows how it goes."""  #320 (line in Coconut source)
    display = _new_display(_detected_color())  #321 (line in Coconut source)
    report = unIO(checkReport(  #322 (line in Coconut source)
        prop.propertyConfig, size, seed, prop.propertyTest,  #323 (line in Coconut source)
        lambda progress: display.draw(  #324 (line in Coconut source)
            None, lambda: renderProgress(display.paint, None, progress) + "\n")))  #325 (line in Coconut source)
    display.draw(renderResult(display.paint, None, report), const(""))  #328 (line in Coconut source)
    return report  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_alone)  #319 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def check(prop: Property) -> IO[bool]:  #332 (line in Coconut source)
    """
    check :: MonadIO m => Property -> m Bool
    -- runs a property's tests, reports how it went, and gives whether they passed
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _check_alone(0, _detected_seed(), prop).reportStatus == OK())  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #332 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def recheck(size: Size, seed: Seed, prop: Property) -> IO[Unit]:  #340 (line in Coconut source)
    """
    recheck :: MonadIO m => Size -> Seed -> Property -> m ()
    -- runs one test
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (const(()))(_check_alone(size, seed, withTests(1, prop))))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recheck)  #340 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def recheckAt(seed: Seed, skip: _coconut.typing.Union[Skip, str], prop: Property) -> IO[Unit]:  #348 (line in Coconut source)
    """
    recheckAt :: MonadIO m => Seed -> Skip -> Property -> m ()
    -- goes straight to a test, or a shrink of one: a failure's report ends
    --  with the call that does it again
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (const(()))(_check_alone(0, seed, withSkip(skip, prop))))  #354 (line in Coconut source)


# Groups:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recheckAt)  #348 (line in Coconut source)


class RunnerConfig(_coconut.NamedTuple("RunnerConfig", [("runnerWorkers", '_coconut.typing.Optional[int]'), ("runnerColor", '_coconut.typing.Optional[bool]'), ("runnerSeed", '_coconut.typing.Optional[Seed]'), ("runnerVerbosity", '_coconut.typing.Optional[int]')])):  #360 (line in Coconut source)
    """
    data RunnerConfig = RunnerConfig
      { runnerWorkers :: Maybe WorkerCount, runnerColor :: Maybe UseColor
      , runnerSeed :: Maybe Seed, runnerVerbosity :: Maybe Verbosity }
    -- None goes by the environment: HEDGEHOG_WORKERS, HEDGEHOG_COLOR,
    --  HEDGEHOG_SEED (two numbers), and HEDGEHOG_VERBOSITY (0 to only
    --  show failures, or 1)
    """  #373 (line in Coconut source)


    __slots__ = ()  #360 (line in Coconut source)
    _coconut_is_data = True  #360 (line in Coconut source)
    __match_args__ = ('runnerWorkers', 'runnerColor', 'runnerSeed', 'runnerVerbosity')  #360 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #360 (line in Coconut source)
    def __eq__(self, other):  #360 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #360 (line in Coconut source)
    def __hash__(self):  #360 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #360 (line in Coconut source)
    if not TYPE_CHECKING:  #360 (line in Coconut source)
        runnerWorkers: _coconut.typing.Optional[int]  #360 (line in Coconut source)
        runnerColor: _coconut.typing.Optional[bool]  #360 (line in Coconut source)
        runnerSeed: _coconut.typing.Optional[Seed]  #360 (line in Coconut source)
        runnerVerbosity: _coconut.typing.Optional[int]  #360 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #360 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #360 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #360 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #360 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #360 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runnerWorkers, runnerColor, runnerSeed, runnerVerbosity,) = _coconut.data_field_getters(4)  #360 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #360 (line in Coconut source)
    def __new__(cls,  #360 (line in Coconut source)
        runnerWorkers: _coconut.typing.Optional[int]=None,  #361 (line in Coconut source)
        runnerColor: _coconut.typing.Optional[bool]=None,  #362 (line in Coconut source)
        runnerSeed: _coconut.typing.Optional[Seed]=None,  #363 (line in Coconut source)
        runnerVerbosity: _coconut.typing.Optional[int]=None):  #364 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (runnerWorkers, runnerColor, runnerSeed, runnerVerbosity))  #360 (line in Coconut source)
    if not TYPE_CHECKING:  #360 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #360 (line in Coconut source)
        _field_defaults = {"runnerWorkers": __new__.__defaults__[0], "runnerColor": __new__.__defaults__[1], "runnerSeed": __new__.__defaults__[2], "runnerVerbosity": __new__.__defaults__[3]}  #360 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runnerWorkers', 'runnerColor', 'runnerSeed', 'runnerVerbosity'))  #360 (line in Coconut source)

@_coconut_tco  #376 (line in Coconut source)
def checkGroup(config: RunnerConfig, group: Group) -> IO[bool]:  #376 (line in Coconut source)
    """
    checkGroup :: MonadIO m => RunnerConfig -> Group -> m Bool
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _checked_group(config, group))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkGroup)  #376 (line in Coconut source)


def _checked_group(config: RunnerConfig, group: Group) -> bool:  #383 (line in Coconut source)
    color = _detected_color() if config.runnerColor is None else config.runnerColor  #384 (line in Coconut source)
    seed = _detected_seed() if config.runnerSeed is None else config.runnerSeed  #385 (line in Coconut source)
    workers = (  #386 (line in Coconut source)
        _detected_workers() if config.runnerWorkers is None else config.runnerWorkers)  #387 (line in Coconut source)
    is_quiet = (  #389 (line in Coconut source)
        _os.environ.get("HEDGEHOG_VERBOSITY") == "0" if config.runnerVerbosity is None  #390 (line in Coconut source)
        else config.runnerVerbosity == 0)  #391 (line in Coconut source)
    display = _new_display(color)  #393 (line in Coconut source)
    summary = IORef(Summary(summaryWaiting=len(group.groupProperties)))  #394 (line in Coconut source)
    running: IORef[T.Dict[int, Report[Progress]]] = IORef({})  #395 (line in Coconut source)

    def live() -> str:  #397 (line in Coconut source)
        return "".join([*(  #397 (line in Coconut source)
                renderProgress(display.paint, group.groupProperties[i][0], progress) + "\n"  #399 (line in Coconut source)
                for i, progress in unIO(readIORef(running)).items()),  #400 (line in Coconut source)
            renderSummary(display.paint, unIO(readIORef(summary))) + "\n"])  #402 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(live, None, lambda: {"str": lambda: str})  #397 (line in Coconut source)


    def update(i: int, progress: Report[Progress]) -> None:  #405 (line in Coconut source)
        if display.is_live:  #406 (line in Coconut source)
            with display.lock:  #407 (line in Coconut source)
                unIO(modifyIORef(running, lambda d: {**d, i: progress}))  #408 (line in Coconut source)
            display.draw(None, live)  #409 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(update, None, lambda: {"int": lambda: int, "Report": lambda: Report, "Progress": lambda: Progress})  #405 (line in Coconut source)


    def changed(change: Summary) -> None:  #411 (line in Coconut source)
        with display.lock:  #412 (line in Coconut source)
            unIO(modifyIORef(summary, (lambda old: (mappend)(old, change))))  #413 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(changed, None, lambda: {"Summary": lambda: Summary})  #411 (line in Coconut source)


    def check_one(item: (_coconut.typing.Tuple[int, (_coconut.typing.Tuple[PropertyName, Property])])) -> Result:  #415 (line in Coconut source)
        i, (name, prop) = item  #416 (line in Coconut source)
        changed(Summary(summaryWaiting=-1, summaryRunning=1))  #417 (line in Coconut source)
        report = unIO(  #418 (line in Coconut source)
            checkReport(prop.propertyConfig, 0, seed, prop.propertyTest, _coconut_partial(update, i)))  #419 (line in Coconut source)
        changed((mappend)(Summary(summaryRunning=-1), fromResult(report.reportStatus)))  #421 (line in Coconut source)
        with display.lock:  #422 (line in Coconut source)
            unIO(modifyIORef(running, lambda d: {k: v for k, v in d.items() if k != i}))  #423 (line in Coconut source)
        display.draw(  #424 (line in Coconut source)
            None if is_quiet and report.reportStatus == OK() else renderResult(  #425 (line in Coconut source)
                display.paint, name, report),  #426 (line in Coconut source)
            live,  #428 (line in Coconut source)
            True)  #429 (line in Coconut source)
        return report.reportStatus  #431 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check_one, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "PropertyName": lambda: PropertyName, "Property": lambda: Property, "Result": lambda: Result})  #415 (line in Coconut source)


    _sys.stdout.write(f"━━━ {group.groupName} ━━━\n")  #433 (line in Coconut source)
    results = _map_with(workers, check_one, enumerate(group.groupProperties))  #434 (line in Coconut source)
    display.draw(renderSummary(display.paint, unIO(readIORef(summary))), const(""))  #435 (line in Coconut source)
    return all((result == OK() for result in results))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked_group)  #383 (line in Coconut source)


if TYPE_CHECKING:  #439 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #439 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #439 (line in Coconut source)
    def _map_with(workers: int, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> T.List[_coconut_typevar_B_0]:  #439 (line in Coconut source)
        """map, with this many threads."""  #439 (line in Coconut source)

        if workers <= 1:  #442 (line in Coconut source)
            return [func(x) for x in xs]  #442 (line in Coconut source)
        with thread_map.multiple_sequential_calls(max_workers=workers):  #444 (line in Coconut source)
            return list(thread_map(func, xs))  #445 (line in Coconut source)



        return None  #443 (line in Coconut source)
else:  #439 (line in Coconut source)
    @_coconut_match_params('0 workers, func, xs', {"workers": 'int'})  #439 (line in Coconut source)
    def _map_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #439 (line in Coconut source)
        """map, with this many threads."""  #439 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #439 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #439 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #439 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #439 (line in Coconut source)
        if not _coconut_match_check_2:  #442 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #442 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("workers" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #442 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("workers")  #442 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #442 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #442 (line in Coconut source)
                _coconut_match_set_name_workers = _coconut_match_temp_1  #442 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2  #442 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_3  #442 (line in Coconut source)
                if not _coconut_match_kwargs:  #442 (line in Coconut source)
                    _coconut_match_check_2 = True  #442 (line in Coconut source)
            if _coconut_match_check_2:  #442 (line in Coconut source)
                workers = _coconut_match_set_name_workers  #442 (line in Coconut source)
                func = _coconut_match_set_name_func  #442 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #442 (line in Coconut source)
                if workers <= 1:  #442 (line in Coconut source)

                    return [func(x) for x in xs]  #442 (line in Coconut source)
                else:  #442 (line in Coconut source)
                    _coconut_match_check_2 = False  #442 (line in Coconut source)

        if not _coconut_match_check_2:  #443 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #443 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("workers" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #443 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("workers")  #443 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #443 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #443 (line in Coconut source)
                _coconut_match_set_name_workers = _coconut_match_temp_4  #443 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #443 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_6  #443 (line in Coconut source)
                if not _coconut_match_kwargs:  #443 (line in Coconut source)
                    _coconut_match_check_2 = True  #443 (line in Coconut source)
            if _coconut_match_check_2:  #443 (line in Coconut source)
                workers = _coconut_match_set_name_workers  #443 (line in Coconut source)
                func = _coconut_match_set_name_func  #443 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #443 (line in Coconut source)

                with thread_map.multiple_sequential_calls(max_workers=workers):  #444 (line in Coconut source)
                    return list(thread_map(func, xs))  #445 (line in Coconut source)



        if _coconut_match_check_2 is False:  #439 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_with[A, B]', _coconut_match_args, _coconut_match_kwargs)  #439 (line in Coconut source)




@_coconut_tco  #448 (line in Coconut source)
def checkSequential(group: Group) -> IO[bool]:  #448 (line in Coconut source)
    """
    checkSequential :: MonadIO m => Group -> m Bool
    -- checks one property at a time
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(checkGroup)(RunnerConfig(runnerWorkers=1), group)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkSequential)  #448 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def checkParallel(group: Group) -> IO[bool]:  #456 (line in Coconut source)
    """
    checkParallel :: MonadIO m => Group -> m Bool
    -- checks several properties at once, in threads. Python only runs one
    --  thread at a time (unless it's free-threaded), so this is for
    --  properties that spend their time waiting.
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(checkGroup)(RunnerConfig(), group)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkParallel)  #456 (line in Coconut source)


__all__ = [  #466 (line in Coconut source)
    "checkReport",  #467 (line in Coconut source)
    "check",  #468 (line in Coconut source)
    "recheck",  #469 (line in Coconut source)
    "recheckAt",  #470 (line in Coconut source)
    "RunnerConfig",  #471 (line in Coconut source)
    "checkGroup",  #472 (line in Coconut source)
    "checkSequential",  #473 (line in Coconut source)
    "checkParallel"]  #474 (line in Coconut source)
