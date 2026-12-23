#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2f68cfd7

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Hedgehog/Internal/Runner.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hedgehog.Internal.Runner: running properties, and shrinking what fails.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from prelude.Hedgehog.Internal.Report import Failed  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import GaveUp  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import OK  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Paint  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Progress  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Report  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Result  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Running  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Shrinking  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Summary  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import fromResult  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import journalLogs  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import mkFailure  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import paintColor  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import paintNothing  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import renderProgress  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import renderResult  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import renderSummary  #22 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import Seed  #26 (line in Coconut source)
from prelude.Hedgehog.Internal.Tree import Effect  #27 (line in Coconut source)
from prelude.Hedgehog.Internal.Tree import Node  #27 (line in Coconut source)
from prelude.Hedgehog.Internal.Tree import Step  #27 (line in Coconut source)
from prelude.Hedgehog.Range import Size  #28 (line in Coconut source)
from prelude.System.Console.ANSI import clearFromCursorToScreenEndCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI import cursorUpLineCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI import hSupportsANSI  #29 (line in Coconut source)


# Running one test. (These run in IO's place, as plain functions.)


@_coconut_tco  #35 (line in Coconut source)
def _forced(step: Step[T.Any]) -> _coconut.typing.Optional[Node[T.Any]]:  #35 (line in Coconut source)
    if (isinstance)(step, Effect):  #36 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(step.action)  #36 (line in Coconut source)
    return step  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forced)  #35 (line in Coconut source)


def _is_failure(node: _coconut.typing.Optional[Node[T.Any]]) -> bool:  #39 (line in Coconut source)
    return node is not None and (isinstance)(node.value, Halted)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_failure)  #39 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def _run_retrying(retries: int, tree: _coconut.typing.Callable[[], Step[T.Any]]) -> _coconut.typing.Optional[Node[T.Any]]:  #42 (line in Coconut source)
    """Runs a test until it fails, up to so many more times."""  #43 (line in Coconut source)
    while True:  #42 (line in Coconut source)
        node = _forced(tree())  #44 (line in Coconut source)
        if retries <= 0 or _is_failure(node):  #45 (line in Coconut source)
            return node  #45 (line in Coconut source)
        try:  #45 (line in Coconut source)
            _coconut_tre_check_0 = _run_retrying is _coconut_recursive_func_0  #45 (line in Coconut source)
        except _coconut.NameError:  #45 (line in Coconut source)
            _coconut_tre_check_0 = False  #45 (line in Coconut source)
        if _coconut_tre_check_0:  #45 (line in Coconut source)
            (retries, tree,) = (retries - 1, tree,)  #45 (line in Coconut source)
            continue  #45 (line in Coconut source)
        else:  #45 (line in Coconut source)
            return _coconut_tail_call_of(_run_retrying)(retries - 1, tree)  #45 (line in Coconut source)
        return None  #42 (line in Coconut source)


_coconut_recursive_func_0 = _run_retrying  #42 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_retrying)  #42 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def _smallest(  #48 (line in Coconut source)
    config: PropertyConfig, update: _coconut.typing.Callable[[Progress], None], path: T.Tuple[int, ...], node: Node[T.Any]  #49 (line in Coconut source)
    ) -> Result:  #50 (line in Coconut source)
    """takeSmallest: goes to the first shrink that fails too, for as long as there is one."""  #51 (line in Coconut source)
    while True:  #48 (line in Coconut source)
        failed = mkFailure(len(path), path, None, node.value.failure, node.journal)  #52 (line in Coconut source)
        update(Shrinking(failed))  #53 (line in Coconut source)
        smaller = None if len(path) >= config.propertyShrinkLimit else next((  #54 (line in Coconut source)
                (i, child)  #56 (line in Coconut source)
                for i, tree in enumerate(node.children())  #57 (line in Coconut source)
                for child in [_run_retrying(config.propertyShrinkRetries, tree),]  #58 (line in Coconut source)
                if _is_failure(child)),  #59 (line in Coconut source)
            None)  #61 (line in Coconut source)
        if smaller is None:  #63 (line in Coconut source)
            return _coconut_tail_call_of(Failed)(failed)  #64 (line in Coconut source)
        i, child = smaller  #65 (line in Coconut source)
        try:  #66 (line in Coconut source)
            _coconut_tre_check_0 = _smallest is _coconut_recursive_func_1  #66 (line in Coconut source)
        except _coconut.NameError:  #66 (line in Coconut source)
            _coconut_tre_check_0 = False  #66 (line in Coconut source)
        if _coconut_tre_check_0:  #66 (line in Coconut source)
            (config, update, path, node,) = (config, update, path + (i,), T.cast(Node[T.Any], child),)  #66 (line in Coconut source)
            continue  #66 (line in Coconut source)
        else:  #66 (line in Coconut source)
            return _coconut_tail_call_of(_smallest)(config, update, path + (i,), T.cast(Node[T.Any], child))  #66 (line in Coconut source)
        return None  #48 (line in Coconut source)


_coconut_recursive_func_1 = _smallest  #48 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smallest)  #48 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _shrunk_to(path: T.Tuple[int, ...], left: T.Tuple[int, ...], node: _coconut.typing.Optional[Node[T.Any]]) -> Result:  #69 (line in Coconut source)
    """skipToShrink: takes the shrinks in a path, without looking for others."""  #70 (line in Coconut source)
    while True:  #69 (line in Coconut source)
        if node is None:  #71 (line in Coconut source)
            return _coconut_tail_call_of(GaveUp)()  #72 (line in Coconut source)
        if not left:  #73 (line in Coconut source)
            if _is_failure(node):  #75 (line in Coconut source)
                return _coconut_tail_call_of(Failed)(mkFailure(len(path), path, None, node.value.failure, node.journal))  #75 (line in Coconut source)
            return _coconut_tail_call_of(OK)()  #76 (line in Coconut source)
        tree = next(iter(_coconut_iter_getitem(node.children(), _coconut.slice(left[0], None))), None)  #78 (line in Coconut source)
        if tree is None:  #79 (line in Coconut source)
            return _coconut_tail_call_of(GaveUp)()  #79 (line in Coconut source)
        try:  #79 (line in Coconut source)
            _coconut_tre_check_0 = _shrunk_to is _coconut_recursive_func_2  #79 (line in Coconut source)
        except _coconut.NameError:  #79 (line in Coconut source)
            _coconut_tre_check_0 = False  #79 (line in Coconut source)
        if _coconut_tre_check_0:  #79 (line in Coconut source)
            (path, left, node,) = (path, left[1:], _forced(tree()),)  #79 (line in Coconut source)
            continue  #79 (line in Coconut source)
        else:  #79 (line in Coconut source)
            return _coconut_tail_call_of(_shrunk_to)(path, left[1:], _forced(tree()))  #79 (line in Coconut source)
        return None  #69 (line in Coconut source)





_coconut_recursive_func_2 = _shrunk_to  #69 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrunk_to)  #69 (line in Coconut source)


class _Run(_coconut.typing.NamedTuple("_Run", [("config", 'PropertyConfig'), ("seed", 'Seed'), ("program", 'Program'), ("skip", 'Skip'), ("update", '_coconut.typing.Callable[[Report[Progress]], None]')])):  #85 (line in Coconut source)
    """What stays the same while a property runs."""  #86 (line in Coconut source)


    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('config', 'seed', 'program', 'skip', 'update')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        config: PropertyConfig  #85 (line in Coconut source)
        seed: Seed  #85 (line in Coconut source)
        program: Program  #85 (line in Coconut source)
        skip: Skip  #85 (line in Coconut source)
        update: _coconut.typing.Callable[[Report[Progress]], None]  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (config, seed, program, skip, update,) = _coconut.data_field_getters(5)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('config', 'seed', 'program', 'skip', 'update'))  #85 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def checkReport(  #89 (line in Coconut source)
    config: PropertyConfig, size: Size, seed: Seed, m: PropertyT[IO, T.Any], update: _coconut.typing.Callable[[Report[Progress]], None]  #90 (line in Coconut source)
    ) -> IO[Report[Result]]:  #91 (line in Coconut source)
    """
    checkReport
        :: (MonadIO m, MonadCatch m)
        => PropertyConfig -> Size -> Seed -> PropertyT m () -> (Report Progress -> m ()) -> m (Report Result)
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _tests(  #97 (line in Coconut source)
        _Run(  #98 (line in Coconut source)
            config, seed, m.program, _detected_skip() if config.propertySkip is None else config.propertySkip, update),  #99 (line in Coconut source)
        0, 0, size, seed, {}))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkReport)  #89 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _detected_skip() -> Skip:  #105 (line in Coconut source)
    return _coconut_tail_call_of(toSkip)(_os.environ.get("HEDGEHOG_SKIP", ""))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detected_skip)  #105 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _tests(run: _Run, tests: int, discards: int, size: Size, seed: Seed, coverage: Coverage[int]) -> Report[Result]:  #108 (line in Coconut source)
    """Runs the rest of a property's tests, after so many."""  #109 (line in Coconut source)
    while True:  #108 (line in Coconut source)
        run.update(Report(tests, discards, coverage, run.seed, Running()))  #110 (line in Coconut source)
        ending = _ending(run, tests, coverage)  #111 (line in Coconut source)
        if ending is not None:  #112 (line in Coconut source)
            return _coconut_tail_call_of(Report)(tests, discards, coverage, run.seed, ending)  #113 (line in Coconut source)
        if discards >= run.config.propertyDiscardLimit:  #114 (line in Coconut source)
            return _coconut_tail_call_of(Report)(tests, discards, coverage, run.seed, GaveUp())  #115 (line in Coconut source)
        s0, s1 = _Seed.split(seed)  #116 (line in Coconut source)
        now = size % 100  #117 (line in Coconut source)
        skipped_tests, skipped_discards = (0, 0) if (isinstance)(run.skip, SkipNothing) else run.skip[:2]  #118 (line in Coconut source)
        if skipped_tests > tests + 1:  #119 (line in Coconut source)
            try:  #120 (line in Coconut source)
                _coconut_tre_check_0 = _tests is _coconut_recursive_func_3  #120 (line in Coconut source)
            except _coconut.NameError:  #120 (line in Coconut source)
                _coconut_tre_check_0 = False  #120 (line in Coconut source)
            if _coconut_tre_check_0:  #120 (line in Coconut source)
                (run, tests, discards, size, seed, coverage,) = (run, tests + 1, discards, now + 1, s1, coverage,)  #120 (line in Coconut source)
                continue  #120 (line in Coconut source)
            else:  #120 (line in Coconut source)
                return _coconut_tail_call_of(_tests)(run, tests + 1, discards, now + 1, s1, coverage)  #120 (line in Coconut source)

        if skipped_discards > discards:  #121 (line in Coconut source)
            try:  #122 (line in Coconut source)
                _coconut_tre_check_0 = _tests is _coconut_recursive_func_3  #122 (line in Coconut source)
            except _coconut.NameError:  #122 (line in Coconut source)
                _coconut_tre_check_0 = False  #122 (line in Coconut source)
            if _coconut_tre_check_0:  #122 (line in Coconut source)
                (run, tests, discards, size, seed, coverage,) = (run, tests, discards + 1, now + 1, s1, coverage,)  #122 (line in Coconut source)
                continue  #122 (line in Coconut source)
            else:  #122 (line in Coconut source)
                return _coconut_tail_call_of(_tests)(run, tests, discards + 1, now + 1, s1, coverage)  #122 (line in Coconut source)

        node = _forced(evaluate(run.program, now, s0))  #123 (line in Coconut source)
        result = _outcome(run, node, lambda status: Report(tests + 1, discards, coverage, run.seed, status))  #124 (line in Coconut source)
        if result is not None:  #125 (line in Coconut source)
            return _coconut_tail_call_of(Report)(tests + 1, discards, coverage, run.seed, result)  #126 (line in Coconut source)
        if node is None:  #127 (line in Coconut source)
            return _coconut_tail_call_of(_tests)(run, tests, discards + 1, now + 1, s1, coverage)  #128 (line in Coconut source)
        covered = combineCoverage(coverage, journalCoverage(journalLogs(node.journal)))  #129 (line in Coconut source)
        return _coconut_tail_call_of(_tests)(run, tests + 1, discards, now + 1, s1, covered)  #130 (line in Coconut source)
        return None  #108 (line in Coconut source)


_coconut_recursive_func_3 = _tests  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tests)  #108 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _outcome(run: _Run, node: _coconut.typing.Optional[Node[T.Any]], report: _coconut.typing.Callable[[Progress], Report[Progress]]) -> _coconut.typing.Optional[Result]:  #133 (line in Coconut source)
    """How the property ends with this test, or None if it goes on."""  #134 (line in Coconut source)
    _coconut_match_to_0 = run.skip  #135 (line in Coconut source)
    _coconut_match_check_0 = False  #135 (line in Coconut source)
    if TYPE_CHECKING:  #135 (line in Coconut source)
        _coconut_match_set_name_path = _coconut_sentinel  #135 (line in Coconut source)
        path = _coconut_sentinel  #135 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, SkipToShrink):  #135 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, SkipToShrink, 'SkipToShrink', 3)  # type: _coconut_matched_fields  #135 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #135 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_0[2]  #135 (line in Coconut source)
            _coconut_match_check_0 = True  #135 (line in Coconut source)
    if _coconut_match_check_0:  #135 (line in Coconut source)
        path = _coconut_match_set_name_path  #135 (line in Coconut source)
    if _coconut_match_check_0:  #135 (line in Coconut source)
        return _coconut_tail_call_of(_shrunk_to)(path, path, node)  #136 (line in Coconut source)
    elif TYPE_CHECKING:  #136 (line in Coconut source)
        try: assert not _coconut.isinstance(run.skip, _coconut.unhandled_data_type(SkipToShrink, 3)[0] or SkipToShrink)  #136 (line in Coconut source)
        finally: pass  #136 (line in Coconut source)
    if node is not None and _is_failure(node):  #137 (line in Coconut source)
        return _coconut_tail_call_of(_smallest)(run.config, _coconut_base_compose(report, (run.update, 0, False)), (), node)  #137 (line in Coconut source)
    return None  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outcome)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _ending(run: _Run, tests: int, coverage: Coverage[int]) -> _coconut.typing.Optional[Result]:  #140 (line in Coconut source)
    """How the property ends, if that's enough tests."""  #141 (line in Coconut source)
    criteria = run.config.propertyTerminationCriteria  #142 (line in Coconut source)
    confidence = criteria.confidence  #143 (line in Coconut source)
# (only looked at once in a while, since each look is another chance of being wrong)
    is_checkpoint = confidence is not None and tests > 0 and tests % 100 == 0  #145 (line in Coconut source)
    reached = is_checkpoint and confidenceSuccess(tests, confidence or 1, coverage)  #146 (line in Coconut source)
    unreachable = is_checkpoint and confidenceFailure(tests, confidence or 1, coverage)  #147 (line in Coconut source)
    is_enough = (  #148 (line in Coconut source)
        tests >= 100 and (reached or unreachable) if (isinstance)(criteria, EarlyTermination)  #149 (line in Coconut source)
        else tests >= criteria.tests)  #150 (line in Coconut source)
    if not is_enough:  #152 (line in Coconut source)
        return None  #153 (line in Coconut source)
    is_covered = coverageSuccess(tests, coverage)  #154 (line in Coconut source)
    is_ok = (  #155 (line in Coconut source)
        not (isinstance)(run.skip, SkipNothing)  #156 (line in Coconut source)
        or is_covered and ((isinstance)(criteria, NoConfidenceTermination) or reached))  #157 (line in Coconut source)
    problem = (  #159 (line in Coconut source)
        "Labels not sufficiently covered after" if (isinstance)(criteria, NoConfidenceTermination)  #160 (line in Coconut source)
        else "Test coverage cannot be reached after")  #161 (line in Coconut source)
    if is_ok:  #163 (line in Coconut source)
        return _coconut_tail_call_of(OK)()  #163 (line in Coconut source)
    return _coconut_tail_call_of(Failed)(mkFailure(0, (), coverage, Failure(None, f"{problem} {tests} tests"), ()))  #163 (line in Coconut source)


# Showing progress. What's still changing is kept below what's finished, if
#  it's going to a terminal.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ending)  #140 (line in Coconut source)


class _Display(_coconut.typing.NamedTuple("_Display", [("paint", 'Paint'), ("is_live", 'bool'), ("live", 'IORef[str]'), ("drawn_at", 'IORef[float]'), ("lock", 'T.Any')])):  #170 (line in Coconut source)
    """Where reports go."""  #171 (line in Coconut source)

    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('paint', 'is_live', 'live', 'drawn_at', 'lock')  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        paint: Paint  #170 (line in Coconut source)
        is_live: bool  #170 (line in Coconut source)
        live: IORef[str]  #170 (line in Coconut source)
        drawn_at: IORef[float]  #170 (line in Coconut source)
        lock: T.Any  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paint, is_live, live, drawn_at, lock,) = _coconut.data_field_getters(5)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)

    def draw(self, finished: _coconut.typing.Optional[str], live: _coconut.typing.Callable[[], str], is_urgent: bool=False) -> None:  #173 (line in Coconut source)
        """Prints something that's finished, and replaces what's live."""  #174 (line in Coconut source)
        with self.lock:  #175 (line in Coconut source)
            now = _time.monotonic()  #176 (line in Coconut source)
            if finished is None and not (self.is_live and (is_urgent or now - unIO(readIORef(self.drawn_at)) > 0.05)):  #177 (line in Coconut source)
                return  #178 (line in Coconut source)
            old = unIO(readIORef(self.live))  #179 (line in Coconut source)
            new = live() if self.is_live else ""  #180 (line in Coconut source)
            _sys.stdout.write("".join([  #181 (line in Coconut source)
                cursorUpLineCode(old.count("\n")) + clearFromCursorToScreenEndCode if old else "",  #182 (line in Coconut source)
                "" if finished is None else finished + "\n",  #183 (line in Coconut source)
                new]))  #184 (line in Coconut source)
            _sys.stdout.flush()  #186 (line in Coconut source)
            unIO(writeIORef(self.live, new))  #187 (line in Coconut source)
            unIO(writeIORef(self.drawn_at, now))  #188 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paint', 'is_live', 'live', 'drawn_at', 'lock'))  #188 (line in Coconut source)

def _new_display(color: bool) -> _Display:  #191 (line in Coconut source)
    return _Display(  #192 (line in Coconut source)
        paintColor if color else paintNothing, unIO(hSupportsANSI(_sys.stdout)), IORef(""), IORef(0.0),  #193 (line in Coconut source)
        _threading.Lock())  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_display)  #191 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def _lookup_bool(name: str) -> _coconut.typing.Optional[bool]:  #198 (line in Coconut source)
    return _coconut_tail_call_of({"0": False, "no": False, "false": False, "1": True, "yes": True, "true": True}.get)(_os.environ.get(name, ""))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup_bool)  #198 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def _detected_color() -> bool:  #202 (line in Coconut source)
    _coconut_where_chosen_0 = _lookup_bool("HEDGEHOG_COLOR")  #203 (line in Coconut source)


    if _coconut_where_chosen_0 is None:  #202 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(hSupportsANSI(_sys.stdout))  #202 (line in Coconut source)
    return _coconut_where_chosen_0  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detected_color)  #202 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def _detected_seed() -> Seed:  #206 (line in Coconut source)
    _coconut_match_to_1 = _os.environ.get("HEDGEHOG_SEED", "").split()  #207 (line in Coconut source)
    _coconut_match_check_1 = False  #207 (line in Coconut source)
    if TYPE_CHECKING:  #207 (line in Coconut source)
        _coconut_match_set_name_value = _coconut_sentinel  #207 (line in Coconut source)
        _coconut_match_set_name_gamma = _coconut_sentinel  #207 (line in Coconut source)
        value = _coconut_sentinel  #207 (line in Coconut source)
        gamma = _coconut_sentinel  #207 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_1) == 2):  #207 (line in Coconut source)
        _coconut_match_set_name_value = _coconut_match_to_1[0]  #207 (line in Coconut source)
        _coconut_match_set_name_gamma = _coconut_match_to_1[1]  #207 (line in Coconut source)
        _coconut_match_check_1 = True  #207 (line in Coconut source)
    if _coconut_match_check_1:  #207 (line in Coconut source)
        value = _coconut_match_set_name_value  #207 (line in Coconut source)
        gamma = _coconut_match_set_name_gamma  #207 (line in Coconut source)
    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_match_to_1, _coconut.str_like_types)):  #207 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [value, gamma] in _os.environ.get("HEDGEHOG_SEED", "").split():\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #207 (line in Coconut source)
    if _coconut_match_check_1:  #207 (line in Coconut source)
        if value.isdigit() and gamma.isdigit():  #208 (line in Coconut source)
            return _coconut_tail_call_of(Seed)(int(value), int(gamma))  #209 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(_Seed.random)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detected_seed)  #206 (line in Coconut source)


def _detected_workers() -> int:  #213 (line in Coconut source)
    _coconut_where_chosen_1 = _os.environ.get("HEDGEHOG_WORKERS", "")  #214 (line in Coconut source)


    return int(_coconut_where_chosen_1) if _coconut_where_chosen_1.isdigit() else _os.cpu_count() or 1  #213 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detected_workers)  #213 (line in Coconut source)


def _check_alone(size: Size, seed: Seed, prop: Property) -> Report[Result]:  #217 (line in Coconut source)
    """Runs a property on its own, and shows how it goes."""  #218 (line in Coconut source)
    display = _new_display(_detected_color())  #219 (line in Coconut source)
    report = unIO(checkReport(  #220 (line in Coconut source)
        prop.propertyConfig, size, seed, prop.propertyTest,  #221 (line in Coconut source)
        lambda progress: display.draw(None, lambda: renderProgress(display.paint, None, progress) + "\n")))  #222 (line in Coconut source)
    display.draw(renderResult(display.paint, None, report), const(""))  #224 (line in Coconut source)
    return report  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_alone)  #217 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def check(prop: Property) -> IO[bool]:  #228 (line in Coconut source)
    """
    check :: MonadIO m => Property -> m Bool
    -- runs a property's tests, reports how it went, and gives whether they passed
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _check_alone(0, _detected_seed(), prop).reportStatus == OK())  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #228 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def recheck(size: Size, seed: Seed, prop: Property) -> IO[Unit]:  #236 (line in Coconut source)
    """
    recheck :: MonadIO m => Size -> Seed -> Property -> m ()
    -- runs one test
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (const(()))(_check_alone(size, seed, withTests(1, prop))))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recheck)  #236 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def recheckAt(seed: Seed, skip: _coconut.typing.Union[Skip, str], prop: Property) -> IO[Unit]:  #244 (line in Coconut source)
    """
    recheckAt :: MonadIO m => Seed -> Skip -> Property -> m ()
    -- goes straight to a test, or a shrink of one: a failure's report ends
    --  with the call that does it again
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (const(()))(_check_alone(0, seed, withSkip(skip, prop))))  #250 (line in Coconut source)


# Groups:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recheckAt)  #244 (line in Coconut source)


class RunnerConfig(_coconut.typing.NamedTuple("RunnerConfig", [("runnerWorkers", '_coconut.typing.Optional[int]'), ("runnerColor", '_coconut.typing.Optional[bool]'), ("runnerSeed", '_coconut.typing.Optional[Seed]'), ("runnerVerbosity", '_coconut.typing.Optional[int]')])):  #256 (line in Coconut source)
    """
    data RunnerConfig = RunnerConfig
      { runnerWorkers :: Maybe WorkerCount, runnerColor :: Maybe UseColor
      , runnerSeed :: Maybe Seed, runnerVerbosity :: Maybe Verbosity }
    -- None goes by the environment: HEDGEHOG_WORKERS, HEDGEHOG_COLOR,
    --  HEDGEHOG_SEED (two numbers), and HEDGEHOG_VERBOSITY (0 to only
    --  show failures, or 1)
    """  #266 (line in Coconut source)


    __slots__ = ()  #256 (line in Coconut source)
    _coconut_is_data = True  #256 (line in Coconut source)
    __match_args__ = ('runnerWorkers', 'runnerColor', 'runnerSeed', 'runnerVerbosity')  #256 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #256 (line in Coconut source)
    def __eq__(self, other):  #256 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #256 (line in Coconut source)
    def __hash__(self):  #256 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        runnerWorkers: _coconut.typing.Optional[int]  #256 (line in Coconut source)
        runnerColor: _coconut.typing.Optional[bool]  #256 (line in Coconut source)
        runnerSeed: _coconut.typing.Optional[Seed]  #256 (line in Coconut source)
        runnerVerbosity: _coconut.typing.Optional[int]  #256 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #256 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #256 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #256 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #256 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #256 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runnerWorkers, runnerColor, runnerSeed, runnerVerbosity,) = _coconut.data_field_getters(4)  #256 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #256 (line in Coconut source)
    def __new__(cls,  #256 (line in Coconut source)
        runnerWorkers: _coconut.typing.Optional[int]=None, runnerColor: _coconut.typing.Optional[bool]=None, runnerSeed: _coconut.typing.Optional[Seed]=None, runnerVerbosity: _coconut.typing.Optional[int]=None):  #257 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (runnerWorkers, runnerColor, runnerSeed, runnerVerbosity))  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #256 (line in Coconut source)
        _field_defaults = {"runnerWorkers": __new__.__defaults__[0], "runnerColor": __new__.__defaults__[1], "runnerSeed": __new__.__defaults__[2], "runnerVerbosity": __new__.__defaults__[3]}  #256 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runnerWorkers', 'runnerColor', 'runnerSeed', 'runnerVerbosity'))  #256 (line in Coconut source)

@_coconut_tco  #269 (line in Coconut source)
def checkGroup(config: RunnerConfig, group: Group) -> IO[bool]:  #269 (line in Coconut source)
    """
    checkGroup :: MonadIO m => RunnerConfig -> Group -> m Bool
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _checked_group(config, group))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkGroup)  #269 (line in Coconut source)


def _checked_group(config: RunnerConfig, group: Group) -> bool:  #276 (line in Coconut source)
    color = _detected_color() if config.runnerColor is None else config.runnerColor  #277 (line in Coconut source)
    seed = _detected_seed() if config.runnerSeed is None else config.runnerSeed  #278 (line in Coconut source)
    workers = _detected_workers() if config.runnerWorkers is None else config.runnerWorkers  #279 (line in Coconut source)
    is_quiet = (  #280 (line in Coconut source)
        _os.environ.get("HEDGEHOG_VERBOSITY") == "0" if config.runnerVerbosity is None  #281 (line in Coconut source)
        else config.runnerVerbosity == 0)  #282 (line in Coconut source)
    display = _new_display(color)  #284 (line in Coconut source)
    summary = IORef(Summary(summaryWaiting=len(group.groupProperties)))  #285 (line in Coconut source)
    running: IORef[T.Dict[int, Report[Progress]]] = IORef({})  #286 (line in Coconut source)

    def live() -> str:  #288 (line in Coconut source)
        return "".join([*(  #288 (line in Coconut source)
                renderProgress(display.paint, group.groupProperties[i][0], progress) + "\n"  #290 (line in Coconut source)
                for i, progress in unIO(readIORef(running)).items()),  #291 (line in Coconut source)
            renderSummary(display.paint, unIO(readIORef(summary))) + "\n"])  #293 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(live, None, lambda: {"str": lambda: str})  #288 (line in Coconut source)


    def update(i: int, progress: Report[Progress]) -> None:  #296 (line in Coconut source)
        if display.is_live:  #297 (line in Coconut source)
            with display.lock:  #298 (line in Coconut source)
                unIO(modifyIORef(running, lambda d: {**d, i: progress}))  #299 (line in Coconut source)
            display.draw(None, live)  #300 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(update, None, lambda: {"int": lambda: int, "Report": lambda: Report, "Progress": lambda: Progress})  #296 (line in Coconut source)


    def changed(change: Summary) -> None:  #302 (line in Coconut source)
        with display.lock:  #303 (line in Coconut source)
            unIO(modifyIORef(summary, (lambda old: (mappend)(old, change))))  #304 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(changed, None, lambda: {"Summary": lambda: Summary})  #302 (line in Coconut source)


    def check_one(item: (_coconut.typing.Tuple[int, (_coconut.typing.Tuple[PropertyName, Property])])) -> Result:  #306 (line in Coconut source)
        i, (name, prop) = item  #307 (line in Coconut source)
        changed(Summary(summaryWaiting=-1, summaryRunning=1))  #308 (line in Coconut source)
        report = unIO(checkReport(prop.propertyConfig, 0, seed, prop.propertyTest, _coconut_partial(update, i)))  #309 (line in Coconut source)
        changed((mappend)(Summary(summaryRunning=-1), fromResult(report.reportStatus)))  #310 (line in Coconut source)
        with display.lock:  #311 (line in Coconut source)
            unIO(modifyIORef(running, lambda d: {k: v for k, v in d.items() if k != i}))  #312 (line in Coconut source)
        display.draw(  #313 (line in Coconut source)
            None if is_quiet and report.reportStatus == OK() else renderResult(display.paint, name, report), live, True)  #314 (line in Coconut source)
        return report.reportStatus  #316 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check_one, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "PropertyName": lambda: PropertyName, "Property": lambda: Property, "Result": lambda: Result})  #306 (line in Coconut source)


    _sys.stdout.write(f"━━━ {group.groupName} ━━━\n")  #318 (line in Coconut source)
    results = _map_with(workers, check_one, enumerate(group.groupProperties))  #319 (line in Coconut source)
    display.draw(renderSummary(display.paint, unIO(readIORef(summary))), const(""))  #320 (line in Coconut source)
    return all((result == OK() for result in results))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked_group)  #276 (line in Coconut source)


if TYPE_CHECKING:  #324 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #324 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #324 (line in Coconut source)
    def _map_with(workers: int, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> T.List[_coconut_typevar_B_0]:  #324 (line in Coconut source)
        """map, with this many threads."""  #324 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #324 (line in Coconut source)
else:  #324 (line in Coconut source)
    @_coconut_match_params('0 workers, func, xs', {"workers": 'int'})  #324 (line in Coconut source)
    def _map_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #324 (line in Coconut source)
        """map, with this many threads."""  #324 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #324 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #324 (line in Coconut source)

        if TYPE_CHECKING:  #324 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #324 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #324 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #324 (line in Coconut source)
        if not _coconut_match_check_2:  #327 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #327 (line in Coconut source)
            if TYPE_CHECKING:  #327 (line in Coconut source)
                _coconut_match_set_name_workers = _coconut_sentinel  #327 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #327 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #327 (line in Coconut source)
                workers = _coconut_sentinel  #327 (line in Coconut source)
                func = _coconut_sentinel  #327 (line in Coconut source)
                xs = _coconut_sentinel  #327 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("workers" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #327 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("workers")  #327 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #327 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #327 (line in Coconut source)
                _coconut_match_set_name_workers = _coconut_match_temp_1  #327 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2  #327 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_3  #327 (line in Coconut source)
                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                    _coconut_match_check_2 = True  #327 (line in Coconut source)
            if _coconut_match_check_2:  #327 (line in Coconut source)
                workers = _coconut_match_set_name_workers  #327 (line in Coconut source)
                func = _coconut_match_set_name_func  #327 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #327 (line in Coconut source)
                if workers <= 1:  #327 (line in Coconut source)

                    return [func(x) for x in xs]  #327 (line in Coconut source)
                else:  #327 (line in Coconut source)
                    _coconut_match_check_2 = False  #327 (line in Coconut source)

        if not _coconut_match_check_2:  #328 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #328 (line in Coconut source)
            if TYPE_CHECKING:  #328 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #328 (line in Coconut source)
                _coconut_match_set_name_workers = _coconut_sentinel  #328 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #328 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #328 (line in Coconut source)
                workers = _coconut_sentinel  #328 (line in Coconut source)
                func = _coconut_sentinel  #328 (line in Coconut source)
                xs = _coconut_sentinel  #328 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("workers" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #328 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("workers")  #328 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #328 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #328 (line in Coconut source)
                _coconut_match_set_name_workers = _coconut_match_temp_4  #328 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #328 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_6  #328 (line in Coconut source)
                if not _coconut_match_kwargs:  #328 (line in Coconut source)
                    _coconut_match_check_2 = True  #328 (line in Coconut source)
            if _coconut_match_check_2:  #328 (line in Coconut source)
                workers = _coconut_match_set_name_workers  #328 (line in Coconut source)
                func = _coconut_match_set_name_func  #328 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #328 (line in Coconut source)

                with thread_map.multiple_sequential_calls(max_workers=workers):  #329 (line in Coconut source)
                    return list(thread_map(func, xs))  #330 (line in Coconut source)



        if _coconut_match_check_2 is False:  #324 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_with[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #324 (line in Coconut source)




@_coconut_tco  #333 (line in Coconut source)
def checkSequential(group: Group) -> IO[bool]:  #333 (line in Coconut source)
    """
    checkSequential :: MonadIO m => Group -> m Bool
    -- checks one property at a time
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(checkGroup)(RunnerConfig(runnerWorkers=1), group)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkSequential)  #333 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def checkParallel(group: Group) -> IO[bool]:  #341 (line in Coconut source)
    """
    checkParallel :: MonadIO m => Group -> m Bool
    -- checks several properties at once, in threads. Python only runs one
    --  thread at a time (unless it's free-threaded), so this is for
    --  properties that spend their time waiting.
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(checkGroup)(RunnerConfig(), group)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkParallel)  #341 (line in Coconut source)


__all__ = [  #351 (line in Coconut source)
    "checkReport",  #352 (line in Coconut source)
    "check",  #353 (line in Coconut source)
    "recheck",  #354 (line in Coconut source)
    "recheckAt",  #355 (line in Coconut source)
    "RunnerConfig",  #356 (line in Coconut source)
    "checkGroup",  #357 (line in Coconut source)
    "checkSequential",  #358 (line in Coconut source)
    "checkParallel"]  #359 (line in Coconut source)
