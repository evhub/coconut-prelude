#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x130e2d81

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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
import os as _os  #6 (line in Coconut source)
import sys as _sys  #7 (line in Coconut source)
import threading as _threading  #8 (line in Coconut source)
import time as _time  #9 (line in Coconut source)

from prelude.base.classes import mappend  #11 (line in Coconut source)
from prelude.base.windows import write_report  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.io import unIO  #13 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Data.IORef import IORef  #15 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #15 (line in Coconut source)
from prelude.Data.IORef import readIORef  #15 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #15 (line in Coconut source)
from prelude.Hedgehog.Internal import Seed as _Seed  #16 (line in Coconut source)
from prelude.Hedgehog.Internal.Program import Halted  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Program import Program  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Program import evaluate  #17 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Coverage  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import EarlyTermination  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Failure  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Group  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import NoConfidenceTermination  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Property  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import PropertyConfig  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import PropertyName  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import PropertyT  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Skip  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import SkipNothing  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import SkipToShrink  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import combineCoverage  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import confidenceFailure  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import confidenceSuccess  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import coverageSuccess  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import journalCoverage  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import toSkip  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import withSkip  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import withTests  #18 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Failed  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import GaveUp  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import OK  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Paint  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Progress  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Report  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Result  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Running  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Shrinking  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import Summary  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import fromResult  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import journalLogs  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import mkFailure  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import paintColor  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import paintNothing  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import renderProgress  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import renderResult  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Report import renderSummary  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import Seed  #52 (line in Coconut source)
from prelude.Hedgehog.Internal.Tree import Effect  #53 (line in Coconut source)
from prelude.Hedgehog.Internal.Tree import Node  #53 (line in Coconut source)
from prelude.Hedgehog.Internal.Tree import Step  #53 (line in Coconut source)
from prelude.Hedgehog.Range import Size  #54 (line in Coconut source)
from prelude.System.Console.ANSI import clearFromCursorToScreenEndCode  #55 (line in Coconut source)
from prelude.System.Console.ANSI import cursorUpLineCode  #55 (line in Coconut source)
from prelude.System.Console.ANSI import hSupportsANSI  #55 (line in Coconut source)


# Running one test. (These run in IO's place, as plain functions.)


@_coconut_tco  #65 (line in Coconut source)
def _forced(step: Step[T.Any]) -> _coconut.typing.Optional[Node[T.Any]]:  #65 (line in Coconut source)
    if (isinstance)(step, Effect):  #66 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(step.action)  #66 (line in Coconut source)
    return step  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forced)  #65 (line in Coconut source)


def _is_failure(node: _coconut.typing.Optional[Node[T.Any]]) -> bool:  #69 (line in Coconut source)
    return (node is not None and (isinstance)(node.value, Halted))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_failure)  #69 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def _run_retrying(retries: int, tree: _coconut.typing.Callable[[], Step[T.Any]]) -> _coconut.typing.Optional[Node[T.Any]]:  #74 (line in Coconut source)
    """Runs a test until it fails, up to so many more times."""  #75 (line in Coconut source)
    while True:  #74 (line in Coconut source)
        node = _forced(tree())  #76 (line in Coconut source)
        if retries <= 0 or _is_failure(node):  #78 (line in Coconut source)
            return node  #78 (line in Coconut source)
        try:  #78 (line in Coconut source)
            _coconut_tre_check_0 = _run_retrying is _coconut_recursive_func_0  #78 (line in Coconut source)
        except _coconut.NameError:  #78 (line in Coconut source)
            _coconut_tre_check_0 = False  #78 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #78 (line in Coconut source)
            (retries, tree,) = (retries - 1, tree,)  #78 (line in Coconut source)
            continue  #78 (line in Coconut source)
        else:  #78 (line in Coconut source)
            return _coconut_tail_call_of(_run_retrying)(retries - 1, tree)  #78 (line in Coconut source)
        return None  #74 (line in Coconut source)


_coconut_recursive_func_0 = _run_retrying  #74 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_retrying)  #74 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _smallest(  #82 (line in Coconut source)
    config: PropertyConfig,  #83 (line in Coconut source)
    update: _coconut.typing.Callable[[Progress], None],  #84 (line in Coconut source)
    path: T.Tuple[int, ...],  #85 (line in Coconut source)
    node: Node[T.Any]  #86 (line in Coconut source)
    ) -> Result:  #87 (line in Coconut source)
    """takeSmallest: goes to the first shrink that fails too, for as long as there is one."""  #88 (line in Coconut source)
    while True:  #82 (line in Coconut source)
        failed = mkFailure(len(path), path, None, node.value.failure, node.journal)  #89 (line in Coconut source)
        update(Shrinking(failed))  #90 (line in Coconut source)
        smaller = None if len(path) >= config.propertyShrinkLimit else next((  #91 (line in Coconut source)
                (i, child)  #93 (line in Coconut source)
                for i, tree in enumerate(node.children())  #94 (line in Coconut source)
                for child in [_run_retrying(config.propertyShrinkRetries, tree),]  #95 (line in Coconut source)
                if _is_failure(child)),  #96 (line in Coconut source)
            None)  #98 (line in Coconut source)
        if smaller is None:  #100 (line in Coconut source)
            return _coconut_tail_call_of(Failed)(failed)  #101 (line in Coconut source)
        i, child = smaller  #102 (line in Coconut source)
        try:  #103 (line in Coconut source)
            _coconut_tre_check_0 = _smallest is _coconut_recursive_func_1  #103 (line in Coconut source)
        except _coconut.NameError:  #103 (line in Coconut source)
            _coconut_tre_check_0 = False  #103 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #103 (line in Coconut source)
            (config, update, path, node,) = (config, update, path + (i,), T.cast(Node[T.Any], child),)  #103 (line in Coconut source)
            continue  #103 (line in Coconut source)
        else:  #103 (line in Coconut source)
            return _coconut_tail_call_of(_smallest)(config, update, path + (i,), T.cast(Node[T.Any], child))  #103 (line in Coconut source)
        return None  #82 (line in Coconut source)


_coconut_recursive_func_1 = _smallest  #82 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smallest)  #82 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _shrunk_to(  #106 (line in Coconut source)
    path: T.Tuple[int, ...],  #107 (line in Coconut source)
    left: T.Tuple[int, ...],  #108 (line in Coconut source)
    node: _coconut.typing.Optional[Node[T.Any]]  #109 (line in Coconut source)
    ) -> Result:  #110 (line in Coconut source)
    """skipToShrink: takes the shrinks in a path, without looking for others."""  #111 (line in Coconut source)
    while True:  #106 (line in Coconut source)
        if node is None:  #112 (line in Coconut source)
            return _coconut_tail_call_of(GaveUp)()  #113 (line in Coconut source)
        if not left:  #114 (line in Coconut source)
            if _is_failure(node):  #117 (line in Coconut source)
                return _coconut_tail_call_of(Failed)(mkFailure(len(path), path, None, node.value.failure, node.journal))  #116 (line in Coconut source)
            return _coconut_tail_call_of(OK)()  #118 (line in Coconut source)
        tree = next(iter(_coconut_iter_getitem(node.children(), _coconut.slice(left[0], None))), None)  #120 (line in Coconut source)
        if tree is None:  #121 (line in Coconut source)
            return _coconut_tail_call_of(GaveUp)()  #121 (line in Coconut source)
        try:  #121 (line in Coconut source)
            _coconut_tre_check_0 = _shrunk_to is _coconut_recursive_func_2  #121 (line in Coconut source)
        except _coconut.NameError:  #121 (line in Coconut source)
            _coconut_tre_check_0 = False  #121 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #121 (line in Coconut source)
            (path, left, node,) = (path, left[1:], _forced(tree()),)  #121 (line in Coconut source)
            continue  #121 (line in Coconut source)
        else:  #121 (line in Coconut source)
            return _coconut_tail_call_of(_shrunk_to)(path, left[1:], _forced(tree()))  #121 (line in Coconut source)
        return None  #106 (line in Coconut source)





_coconut_recursive_func_2 = _shrunk_to  #106 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrunk_to)  #106 (line in Coconut source)


# Running a property:
class _Run(_coconut.NamedTuple("_Run", [("config", 'PropertyConfig'), ("seed", 'Seed'), ("program", 'Program'), ("skip", 'Skip'), ("update", '_coconut.typing.Callable[[Report[Progress]], None]')])):  #127 (line in Coconut source)
    """What stays the same while a property runs."""  #134 (line in Coconut source)


    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('config', 'seed', 'program', 'skip', 'update')  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        config: PropertyConfig  #127 (line in Coconut source)
        seed: Seed  #127 (line in Coconut source)
        program: Program  #127 (line in Coconut source)
        skip: Skip  #127 (line in Coconut source)
        update: _coconut.typing.Callable[[Report[Progress]], None]  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (config, seed, program, skip, update,) = _coconut.data_field_getters(5)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('config', 'seed', 'program', 'skip', 'update'))  #127 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def checkReport(  #137 (line in Coconut source)
    config: PropertyConfig,  #138 (line in Coconut source)
    size: Size,  #139 (line in Coconut source)
    seed: Seed,  #140 (line in Coconut source)
    m: PropertyT[IO, T.Any],  #141 (line in Coconut source)
    update: _coconut.typing.Callable[[Report[Progress]], None]  #142 (line in Coconut source)
    ) -> IO[Report[Result]]:  #143 (line in Coconut source)
    """
    checkReport
        :: (MonadIO m, MonadCatch m)
        => PropertyConfig -> Size -> Seed -> PropertyT m () -> (Report Progress -> m ()) -> m (Report Result)
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _tests(  #149 (line in Coconut source)
        _Run(  #150 (line in Coconut source)
            config,  #151 (line in Coconut source)
            seed,  #152 (line in Coconut source)
            m.program,  #153 (line in Coconut source)
            _detected_skip() if config.propertySkip is None else config.propertySkip,  #154 (line in Coconut source)
            update),  #155 (line in Coconut source)
        0, 0, size, seed, {}))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkReport)  #137 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _detected_skip() -> Skip:  #161 (line in Coconut source)
    return _coconut_tail_call_of(toSkip)(_os.environ.get("HEDGEHOG_SKIP", ""))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detected_skip)  #161 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def _tests(  #164 (line in Coconut source)
    run: _Run,  #165 (line in Coconut source)
    tests: int,  #166 (line in Coconut source)
    discards: int,  #167 (line in Coconut source)
    size: Size,  #168 (line in Coconut source)
    seed: Seed,  #169 (line in Coconut source)
    coverage: Coverage[int]  #170 (line in Coconut source)
    ) -> Report[Result]:  #171 (line in Coconut source)
    """Runs the rest of a property's tests, after so many."""  #172 (line in Coconut source)
    while True:  #164 (line in Coconut source)
        run.update(Report(tests, discards, coverage, run.seed, Running()))  # NOQA (a shared report)  #173 (line in Coconut source)
        ending = _ending(run, tests, coverage)  #174 (line in Coconut source)
        if ending is not None:  #175 (line in Coconut source)
            return _coconut_tail_call_of(Report)(tests, discards, coverage, run.seed, ending)  #176 (line in Coconut source)
        if discards >= run.config.propertyDiscardLimit:  #177 (line in Coconut source)
            return _coconut_tail_call_of(Report)(tests, discards, coverage, run.seed, GaveUp())  #178 (line in Coconut source)
        s0, s1 = _Seed.split(seed)  #179 (line in Coconut source)
        now = size % 100  #180 (line in Coconut source)
        skipped_tests, skipped_discards = (  #181 (line in Coconut source)
            (0, 0) if (isinstance)(run.skip, SkipNothing) else run.skip[:2])  #182 (line in Coconut source)
        if skipped_tests > tests + 1:  #184 (line in Coconut source)
            try:  #185 (line in Coconut source)
                _coconut_tre_check_0 = _tests is _coconut_recursive_func_3  #185 (line in Coconut source)
            except _coconut.NameError:  #185 (line in Coconut source)
                _coconut_tre_check_0 = False  #185 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #185 (line in Coconut source)
                (run, tests, discards, size, seed, coverage,) = (run, tests + 1, discards, now + 1, s1, coverage,)  #185 (line in Coconut source)
                continue  #185 (line in Coconut source)
            else:  #185 (line in Coconut source)
                return _coconut_tail_call_of(_tests)(run, tests + 1, discards, now + 1, s1, coverage)  #185 (line in Coconut source)

        if skipped_discards > discards:  #186 (line in Coconut source)
            try:  #187 (line in Coconut source)
                _coconut_tre_check_0 = _tests is _coconut_recursive_func_3  #187 (line in Coconut source)
            except _coconut.NameError:  #187 (line in Coconut source)
                _coconut_tre_check_0 = False  #187 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #187 (line in Coconut source)
                (run, tests, discards, size, seed, coverage,) = (run, tests, discards + 1, now + 1, s1, coverage,)  #187 (line in Coconut source)
                continue  #187 (line in Coconut source)
            else:  #187 (line in Coconut source)
                return _coconut_tail_call_of(_tests)(run, tests, discards + 1, now + 1, s1, coverage)  #187 (line in Coconut source)

        node = _forced(evaluate(run.program, now, s0))  #188 (line in Coconut source)
        result = _outcome(  #189 (line in Coconut source)
            run, node, lambda status: Report(tests + 1, discards, coverage, run.seed, status))  #190 (line in Coconut source)
        if result is not None:  #192 (line in Coconut source)
            return _coconut_tail_call_of(Report)(tests + 1, discards, coverage, run.seed, result)  #193 (line in Coconut source)
        if node is None:  #194 (line in Coconut source)
            return _coconut_tail_call_of(_tests)(run, tests, discards + 1, now + 1, s1, coverage)  #195 (line in Coconut source)
        covered = combineCoverage(coverage, journalCoverage(journalLogs(node.journal)))  #196 (line in Coconut source)
        return _coconut_tail_call_of(_tests)(run, tests + 1, discards, now + 1, s1, covered)  #197 (line in Coconut source)
        return None  #164 (line in Coconut source)


_coconut_recursive_func_3 = _tests  #164 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tests)  #164 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def _outcome(  #200 (line in Coconut source)
    run: _Run,  #201 (line in Coconut source)
    node: _coconut.typing.Optional[Node[T.Any]],  #202 (line in Coconut source)
    report: _coconut.typing.Callable[[Progress], Report[Progress]]) -> _coconut.typing.Optional[Result]:  #203 (line in Coconut source)
    """How the property ends with this test, or None if it goes on."""  #205 (line in Coconut source)
    _coconut_match_to_0 = run.skip  #206 (line in Coconut source)
    _coconut_match_check_0 = False  #206 (line in Coconut source)
    if TYPE_CHECKING:  #206 (line in Coconut source)
        _coconut_match_set_name_path = _coconut.unmatched  #206 (line in Coconut source)
        path = _coconut.unmatched  #206 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, SkipToShrink if TYPE_CHECKING or _coconut_type(SkipToShrink) is _coconut_type else _coconut_checkable(SkipToShrink)):  #206 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, SkipToShrink, 'SkipToShrink', 3)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #206 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_0[2]  #206 (line in Coconut source)
            _coconut_match_check_0 = True  #206 (line in Coconut source)
    if _coconut_match_check_0:  #206 (line in Coconut source)
        path = _coconut_match_set_name_path  #206 (line in Coconut source)
    if _coconut_match_check_0:  #206 (line in Coconut source)
        return _coconut_tail_call_of(_shrunk_to)(path, path, node)  #207 (line in Coconut source)
    elif TYPE_CHECKING:  #207 (line in Coconut source)
        assert not _coconut.isinstance(run.skip, _coconut.unhandled_data_type(SkipToShrink, 3)[0] or SkipToShrink)  #207 (line in Coconut source)
    if node is not None and _is_failure(node):  #210 (line in Coconut source)
        return _coconut_tail_call_of(_smallest)(run.config, _coconut_base_compose(report, (run.update, 0, False)), (), node)  #209 (line in Coconut source)
    return None  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outcome)  #200 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def _ending(run: _Run, tests: int, coverage: Coverage[int]) -> _coconut.typing.Optional[Result]:  #215 (line in Coconut source)
    """How the property ends, if that's enough tests."""  #216 (line in Coconut source)
    criteria = run.config.propertyTerminationCriteria  #217 (line in Coconut source)
    confidence = criteria.confidence  #218 (line in Coconut source)
    # (only looked at once in a while, since each look is another chance of being wrong)
    is_checkpoint = confidence is not None and tests > 0 and tests % 100 == 0  #220 (line in Coconut source)
    reached = is_checkpoint and confidenceSuccess(tests, confidence or 1, coverage)  #221 (line in Coconut source)
    unreachable = is_checkpoint and confidenceFailure(tests, confidence or 1, coverage)  #222 (line in Coconut source)
    is_enough = (  #223 (line in Coconut source)
        tests >= 100 and (reached or unreachable)  #224 (line in Coconut source)
        if (isinstance)(criteria, EarlyTermination)  #225 (line in Coconut source)
        else tests >= criteria.tests)  #226 (line in Coconut source)
    if not is_enough:  #228 (line in Coconut source)
        return None  #229 (line in Coconut source)
    is_covered = coverageSuccess(tests, coverage)  #230 (line in Coconut source)
    is_ok = (  #231 (line in Coconut source)
        not (isinstance)(run.skip, SkipNothing)  #232 (line in Coconut source)
        or is_covered and ((isinstance)(criteria, NoConfidenceTermination) or reached))  #233 (line in Coconut source)
    problem = (  #235 (line in Coconut source)
        "Labels not sufficiently covered after"  #236 (line in Coconut source)
        if (isinstance)(criteria, NoConfidenceTermination)  #237 (line in Coconut source)
        else "Test coverage cannot be reached after")  #238 (line in Coconut source)
    if is_ok:  #242 (line in Coconut source)
        return _coconut_tail_call_of(OK)()  #241 (line in Coconut source)
    return _coconut_tail_call_of(Failed)(  #243 (line in Coconut source)
            mkFailure(0, (), coverage, Failure(None, f"{problem} {tests} tests"), ()))  #244 (line in Coconut source)


# Showing progress. What's still changing is kept below what's finished, if
#  it's going to a terminal.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ending)  #215 (line in Coconut source)


class _Display(_coconut.NamedTuple("_Display", [("paint", 'Paint'), ("is_live", 'bool'), ("live", 'IORef[str]'), ("drawn_at", 'IORef[float]'), ("lock", 'T.Any')])):  #253 (line in Coconut source)
    """Where reports go."""  #260 (line in Coconut source)

    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('paint', 'is_live', 'live', 'drawn_at', 'lock')  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        paint: Paint  #253 (line in Coconut source)
        is_live: bool  #253 (line in Coconut source)
        live: IORef[str]  #253 (line in Coconut source)
        drawn_at: IORef[float]  #253 (line in Coconut source)
        lock: T.Any  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paint, is_live, live, drawn_at, lock,) = _coconut.data_field_getters(5)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)

    def draw(self, finished: _coconut.typing.Optional[str], live: _coconut.typing.Callable[[], str], is_urgent: bool=False) -> None:  #262 (line in Coconut source)
        """Prints something that's finished, and replaces what's live."""  #263 (line in Coconut source)
        with self.lock:  #264 (line in Coconut source)
            now = _time.monotonic()  #265 (line in Coconut source)
            if finished is None and not (  #266 (line in Coconut source)
                self.is_live  #267 (line in Coconut source)
                and (is_urgent or now - unIO(readIORef(self.drawn_at)) > 0.05)):  #268 (line in Coconut source)
                return  #270 (line in Coconut source)
            old = unIO(readIORef(self.live))  #271 (line in Coconut source)
            new = live() if self.is_live else ""  #272 (line in Coconut source)
            write_report("".join([  #273 (line in Coconut source)
                cursorUpLineCode(  #274 (line in Coconut source)
                    old.count("\n")  #275 (line in Coconut source)
                ) + clearFromCursorToScreenEndCode if old else "",  #276 (line in Coconut source)
                "" if finished is None else finished + "\n",  #277 (line in Coconut source)
                new]))  #278 (line in Coconut source)
            _sys.stdout.flush()  #280 (line in Coconut source)
            unIO(writeIORef(self.live, new))  #281 (line in Coconut source)
            unIO(writeIORef(self.drawn_at, now))  #282 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paint', 'is_live', 'live', 'drawn_at', 'lock'))  #282 (line in Coconut source)

def _new_display(color: bool) -> _Display:  #285 (line in Coconut source)
    return _Display(  #286 (line in Coconut source)
        paintColor if color else paintNothing,  #287 (line in Coconut source)
        unIO(hSupportsANSI(_sys.stdout)),  #288 (line in Coconut source)
        IORef(""),  #289 (line in Coconut source)
        IORef(0.0),  #290 (line in Coconut source)
        _threading.Lock())  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_display)  #285 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def _lookup_bool(name: str) -> _coconut.typing.Optional[bool]:  #295 (line in Coconut source)
    return _coconut_tail_call_of({"0": False, "no": False, "false": False, "1": True, "yes": True, "true": True}.get)(  #296 (line in Coconut source)
        _os.environ.get(name, ""))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup_bool)  #295 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def _detected_color() -> bool:  #301 (line in Coconut source)
    _coconut_where_chosen_0 = _lookup_bool("HEDGEHOG_COLOR")  #304 (line in Coconut source)


    if _coconut_where_chosen_0 is None:  #302 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(hSupportsANSI(_sys.stdout))  #302 (line in Coconut source)
    return _coconut_where_chosen_0  #302 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detected_color)  #301 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def _detected_seed() -> Seed:  #307 (line in Coconut source)
    _coconut_match_to_1 = _os.environ.get("HEDGEHOG_SEED", "").split()  #308 (line in Coconut source)
    _coconut_match_check_1 = False  #308 (line in Coconut source)
    if TYPE_CHECKING:  #308 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_1,)))  #308 (line in Coconut source)
        _coconut_match_set_name_value = _coconut.unmatched  #308 (line in Coconut source)
        _coconut_match_set_name_gamma = _coconut.unmatched  #308 (line in Coconut source)
        value = _coconut.unmatched  #308 (line in Coconut source)
        gamma = _coconut.unmatched  #308 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_to_1) == 2):  #308 (line in Coconut source)
        _coconut_match_set_name_value = _coconut_match_to_1[0]  #308 (line in Coconut source)
        _coconut_match_set_name_gamma = _coconut_match_to_1[1]  #308 (line in Coconut source)
        _coconut_match_check_1 = True  #308 (line in Coconut source)
    if _coconut_match_check_1:  #308 (line in Coconut source)
        value = _coconut_match_set_name_value  #308 (line in Coconut source)
        gamma = _coconut_match_set_name_gamma  #308 (line in Coconut source)
    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_match_to_1, _coconut.str_like_types)):  #308 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [value, gamma] in _os.environ.get("HEDGEHOG_SEED", "").split():\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #308 (line in Coconut source)
    if _coconut_match_check_1:  #308 (line in Coconut source)
        if value.isdigit() and gamma.isdigit():  #309 (line in Coconut source)
            return _coconut_tail_call_of(Seed)(int(value), int(gamma))  #310 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(_Seed.random)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detected_seed)  #307 (line in Coconut source)


def _detected_workers() -> int:  #314 (line in Coconut source)
    _coconut_where_chosen_1 = _os.environ.get("HEDGEHOG_WORKERS", "")  #317 (line in Coconut source)


    return (int(_coconut_where_chosen_1) if _coconut_where_chosen_1.isdigit() else _os.cpu_count() or 1)  #315 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detected_workers)  #314 (line in Coconut source)


def _check_alone(size: Size, seed: Seed, prop: Property) -> Report[Result]:  #320 (line in Coconut source)
    """Runs a property on its own, and shows how it goes."""  #321 (line in Coconut source)
    display = _new_display(_detected_color())  #322 (line in Coconut source)
    report = unIO(checkReport(  #323 (line in Coconut source)
        prop.propertyConfig, size, seed, prop.propertyTest,  #324 (line in Coconut source)
        lambda progress: display.draw(  #325 (line in Coconut source)
            None, lambda: renderProgress(display.paint, None, progress) + "\n")))  #326 (line in Coconut source)
    display.draw(renderResult(display.paint, None, report), const(""))  #329 (line in Coconut source)
    return report  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_alone)  #320 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def check(prop: Property) -> IO[bool]:  #333 (line in Coconut source)
    """
    check :: MonadIO m => Property -> m Bool
    -- runs a property's tests, reports how it went, and gives whether they passed
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _check_alone(0, _detected_seed(), prop).reportStatus == OK())  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #333 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def recheck(size: Size, seed: Seed, prop: Property) -> IO[Unit]:  #341 (line in Coconut source)
    """
    recheck :: MonadIO m => Size -> Seed -> Property -> m ()
    -- runs one test
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (const(()))(_check_alone(size, seed, withTests(1, prop))))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recheck)  #341 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def recheckAt(seed: Seed, skip: _coconut.typing.Union[Skip, str], prop: Property) -> IO[Unit]:  #349 (line in Coconut source)
    """
    recheckAt :: MonadIO m => Seed -> Skip -> Property -> m ()
    -- goes straight to a test, or a shrink of one: a failure's report ends
    --  with the call that does it again
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (const(()))(_check_alone(0, seed, withSkip(skip, prop))))  #355 (line in Coconut source)


# Groups:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recheckAt)  #349 (line in Coconut source)


class RunnerConfig(_coconut.NamedTuple("RunnerConfig", [("runnerWorkers", '_coconut.typing.Optional[int]'), ("runnerColor", '_coconut.typing.Optional[bool]'), ("runnerSeed", '_coconut.typing.Optional[Seed]'), ("runnerVerbosity", '_coconut.typing.Optional[int]')])):  #361 (line in Coconut source)
    """
    data RunnerConfig = RunnerConfig
      { runnerWorkers :: Maybe WorkerCount, runnerColor :: Maybe UseColor
      , runnerSeed :: Maybe Seed, runnerVerbosity :: Maybe Verbosity }
    -- None goes by the environment: HEDGEHOG_WORKERS, HEDGEHOG_COLOR,
    --  HEDGEHOG_SEED (two numbers), and HEDGEHOG_VERBOSITY (0 to only
    --  show failures, or 1)
    """  #374 (line in Coconut source)


    __slots__ = ()  #361 (line in Coconut source)
    _coconut_is_data = True  #361 (line in Coconut source)
    __match_args__ = ('runnerWorkers', 'runnerColor', 'runnerSeed', 'runnerVerbosity')  #361 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #361 (line in Coconut source)
    def __eq__(self, other):  #361 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #361 (line in Coconut source)
    def __hash__(self):  #361 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #361 (line in Coconut source)
    if not TYPE_CHECKING:  #361 (line in Coconut source)
        runnerWorkers: _coconut.typing.Optional[int]  #361 (line in Coconut source)
        runnerColor: _coconut.typing.Optional[bool]  #361 (line in Coconut source)
        runnerSeed: _coconut.typing.Optional[Seed]  #361 (line in Coconut source)
        runnerVerbosity: _coconut.typing.Optional[int]  #361 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #361 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #361 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #361 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #361 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #361 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runnerWorkers, runnerColor, runnerSeed, runnerVerbosity,) = _coconut.data_field_getters(4)  #361 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #361 (line in Coconut source)
    def __new__(cls,  #361 (line in Coconut source)
        runnerWorkers: _coconut.typing.Optional[int]=None,  #362 (line in Coconut source)
        runnerColor: _coconut.typing.Optional[bool]=None,  #363 (line in Coconut source)
        runnerSeed: _coconut.typing.Optional[Seed]=None,  #364 (line in Coconut source)
        runnerVerbosity: _coconut.typing.Optional[int]=None):  #365 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (runnerWorkers, runnerColor, runnerSeed, runnerVerbosity))  #361 (line in Coconut source)
    if not TYPE_CHECKING:  #361 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #361 (line in Coconut source)
        _field_defaults = {"runnerWorkers": __new__.__defaults__[0], "runnerColor": __new__.__defaults__[1], "runnerSeed": __new__.__defaults__[2], "runnerVerbosity": __new__.__defaults__[3]}  #361 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runnerWorkers', 'runnerColor', 'runnerSeed', 'runnerVerbosity'))  #361 (line in Coconut source)

@_coconut_tco  #377 (line in Coconut source)
def checkGroup(config: RunnerConfig, group: Group) -> IO[bool]:  #377 (line in Coconut source)
    """
    checkGroup :: MonadIO m => RunnerConfig -> Group -> m Bool
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _checked_group(config, group))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkGroup)  #377 (line in Coconut source)


def _checked_group(config: RunnerConfig, group: Group) -> bool:  #384 (line in Coconut source)
    color = _detected_color() if config.runnerColor is None else config.runnerColor  #385 (line in Coconut source)
    seed = _detected_seed() if config.runnerSeed is None else config.runnerSeed  #386 (line in Coconut source)
    workers = (  #387 (line in Coconut source)
        _detected_workers() if config.runnerWorkers is None else config.runnerWorkers)  #388 (line in Coconut source)
    is_quiet = (  #390 (line in Coconut source)
        _os.environ.get("HEDGEHOG_VERBOSITY") == "0" if config.runnerVerbosity is None  #391 (line in Coconut source)
        else config.runnerVerbosity == 0)  #392 (line in Coconut source)
    display = _new_display(color)  #394 (line in Coconut source)
    summary = IORef(Summary(summaryWaiting=len(group.groupProperties)))  #395 (line in Coconut source)
    running: IORef[T.Dict[int, Report[Progress]]] = IORef({})  #396 (line in Coconut source)

    def live() -> str:  #398 (line in Coconut source)
        return "".join([*(  #398 (line in Coconut source)
                renderProgress(display.paint, group.groupProperties[i][0], progress) + "\n"  #400 (line in Coconut source)
                for i, progress in unIO(readIORef(running)).items()),  #401 (line in Coconut source)
            renderSummary(display.paint, unIO(readIORef(summary))) + "\n"])  #403 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(live, None, lambda: {"str": lambda: str})  #398 (line in Coconut source)


    def update(i: int, progress: Report[Progress]) -> None:  #406 (line in Coconut source)
        if display.is_live:  #407 (line in Coconut source)
            with display.lock:  #408 (line in Coconut source)
                unIO(modifyIORef(running, lambda d: {**d, i: progress}))  #409 (line in Coconut source)
            display.draw(None, live)  #410 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(update, None, lambda: {"int": lambda: int, "Report": lambda: Report, "Progress": lambda: Progress})  #406 (line in Coconut source)


    def changed(change: Summary) -> None:  #412 (line in Coconut source)
        with display.lock:  #413 (line in Coconut source)
            unIO(modifyIORef(summary, (lambda old: (mappend)(old, change))))  #414 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(changed, None, lambda: {"Summary": lambda: Summary})  #412 (line in Coconut source)


    def check_one(item: (_coconut.typing.Tuple[int, (_coconut.typing.Tuple[PropertyName, Property])])) -> Result:  #416 (line in Coconut source)
        i, (name, prop) = item  #417 (line in Coconut source)
        changed(Summary(summaryWaiting=-1, summaryRunning=1))  #418 (line in Coconut source)
        report = unIO(  #419 (line in Coconut source)
            checkReport(prop.propertyConfig, 0, seed, prop.propertyTest, _coconut_partial(update, i)))  #420 (line in Coconut source)
        changed((mappend)(Summary(summaryRunning=-1), fromResult(report.reportStatus)))  #422 (line in Coconut source)
        with display.lock:  #423 (line in Coconut source)
            unIO(modifyIORef(running, lambda d: {k: v for k, v in d.items() if k != i}))  #424 (line in Coconut source)
        display.draw(  #425 (line in Coconut source)
            None if is_quiet and report.reportStatus == OK() else renderResult(  #426 (line in Coconut source)
                display.paint, name, report),  #427 (line in Coconut source)
            live,  #429 (line in Coconut source)
            True)  #430 (line in Coconut source)
        return report.reportStatus  #432 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check_one, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "PropertyName": lambda: PropertyName, "Property": lambda: Property, "Result": lambda: Result})  #416 (line in Coconut source)


    write_report(f"━━━ {group.groupName} ━━━\n")  #434 (line in Coconut source)
    results = _map_with(workers, check_one, enumerate(group.groupProperties))  #435 (line in Coconut source)
    display.draw(renderSummary(display.paint, unIO(readIORef(summary))), const(""))  #436 (line in Coconut source)
    return all((result == OK() for result in results))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked_group)  #384 (line in Coconut source)


if TYPE_CHECKING:  #440 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #440 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #440 (line in Coconut source)
    def _map_with(workers: int, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> T.List[_coconut_typevar_B_0]:  #440 (line in Coconut source)
        """map, with this many threads."""  #440 (line in Coconut source)

        if workers <= 1:  #443 (line in Coconut source)
            return [func(x) for x in xs]  #443 (line in Coconut source)
        with thread_map.multiple_sequential_calls(max_workers=workers):  #445 (line in Coconut source)
            return list(thread_map(func, xs))  #446 (line in Coconut source)



        return None  #444 (line in Coconut source)
else:  #440 (line in Coconut source)
    @_coconut_match_params('0 workers, func, xs', {"workers": 'int'})  #440 (line in Coconut source)
    def _map_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #440 (line in Coconut source)
        """map, with this many threads."""  #440 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #440 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #440 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #440 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #440 (line in Coconut source)
        if not _coconut_match_check_2:  #443 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #443 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("workers" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #443 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("workers")  #443 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #443 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #443 (line in Coconut source)
                _coconut_match_set_name_workers = _coconut_match_temp_1  #443 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2  #443 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_3  #443 (line in Coconut source)
                if not _coconut_match_kwargs:  #443 (line in Coconut source)
                    _coconut_match_check_2 = True  #443 (line in Coconut source)
            if _coconut_match_check_2:  #443 (line in Coconut source)
                workers = _coconut_match_set_name_workers  #443 (line in Coconut source)
                func = _coconut_match_set_name_func  #443 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #443 (line in Coconut source)
                if workers <= 1:  #443 (line in Coconut source)

                    return [func(x) for x in xs]  #443 (line in Coconut source)
                else:  #443 (line in Coconut source)
                    _coconut_match_check_2 = False  #443 (line in Coconut source)

        if not _coconut_match_check_2:  #444 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #444 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("workers" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #444 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("workers")  #444 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #444 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #444 (line in Coconut source)
                _coconut_match_set_name_workers = _coconut_match_temp_4  #444 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #444 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_6  #444 (line in Coconut source)
                if not _coconut_match_kwargs:  #444 (line in Coconut source)
                    _coconut_match_check_2 = True  #444 (line in Coconut source)
            if _coconut_match_check_2:  #444 (line in Coconut source)
                workers = _coconut_match_set_name_workers  #444 (line in Coconut source)
                func = _coconut_match_set_name_func  #444 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #444 (line in Coconut source)

                with thread_map.multiple_sequential_calls(max_workers=workers):  #445 (line in Coconut source)
                    return list(thread_map(func, xs))  #446 (line in Coconut source)



        if _coconut_match_check_2 is False:  #440 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_with[A, B]', _coconut_match_args, _coconut_match_kwargs)  #440 (line in Coconut source)




@_coconut_tco  #449 (line in Coconut source)
def checkSequential(group: Group) -> IO[bool]:  #449 (line in Coconut source)
    """
    checkSequential :: MonadIO m => Group -> m Bool
    -- checks one property at a time
    """  #453 (line in Coconut source)
    return _coconut_tail_call_of(checkGroup)(RunnerConfig(runnerWorkers=1), group)  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkSequential)  #449 (line in Coconut source)


@_coconut_tco  #457 (line in Coconut source)
def checkParallel(group: Group) -> IO[bool]:  #457 (line in Coconut source)
    """
    checkParallel :: MonadIO m => Group -> m Bool
    -- checks several properties at once, in threads. Python only runs one
    --  thread at a time (unless it's free-threaded), so this is for
    --  properties that spend their time waiting.
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(checkGroup)(RunnerConfig(), group)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkParallel)  #457 (line in Coconut source)


__all__ = [  #467 (line in Coconut source)
    "checkReport",  #468 (line in Coconut source)
    "check",  #469 (line in Coconut source)
    "recheck",  #470 (line in Coconut source)
    "recheckAt",  #471 (line in Coconut source)
    "RunnerConfig",  #472 (line in Coconut source)
    "checkGroup",  #473 (line in Coconut source)
    "checkSequential",  #474 (line in Coconut source)
    "checkParallel"]  #475 (line in Coconut source)
