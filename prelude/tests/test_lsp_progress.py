#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xef11098e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_lsp_progress.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Language.LSP's reports of progress and workspace folders, with a
server for each (those of Haskell's lsp-test, in func-test).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.foldable import mapM_  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #13 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #13 (line in Coconut source)
from prelude.Control.Concurrent.Extra import newBarrier  #14 (line in Coconut source)
from prelude.Control.Concurrent.Extra import signalBarrier  #14 (line in Coconut source)
from prelude.Control.Concurrent.Extra import waitBarrier  #14 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #15 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #15 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #15 (line in Coconut source)
from prelude.Control.Concurrent.Async import AsyncCancelled  #16 (line in Coconut source)
from prelude.Control.Exception import throwIO  #17 (line in Coconut source)
from prelude.Control.Exception import try_  #17 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #18 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Message")  # NOQA (every kind of message)  #19 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import *  # NOQA (every kind of message)  #19 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every kind of message)  #19 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Types")  # NOQA (every kind of parameters)  #20 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import *  # NOQA (every kind of parameters)  #20 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (every kind of parameters)  #20 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Common import parsed  #21 (line in Coconut source)
from prelude.Language.LSP.Server import Handlers  #22 (line in Coconut source)
from prelude.Language.LSP.Server import NotCancellable  #22 (line in Coconut source)
from prelude.Language.LSP.Server import ProgressAmount  #22 (line in Coconut source)
from prelude.Language.LSP.Server import ProgressCancelledException  #22 (line in Coconut source)
from prelude.Language.LSP.Server import ServerDefinition  #22 (line in Coconut source)
from prelude.Language.LSP.Server import defaultOptions  #22 (line in Coconut source)
from prelude.Language.LSP.Server import getWorkspaceFolders  #22 (line in Coconut source)
from prelude.Language.LSP.Server import notificationHandler  #22 (line in Coconut source)
from prelude.Language.LSP.Server import requestHandler  #22 (line in Coconut source)
from prelude.Language.LSP.Server import withProgress  #22 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Test")  # NOQA (the client)  #34 (line in Coconut source)
from prelude.Language.LSP.Test import *  # NOQA (the client)  #34 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (the client)  #34 (line in Coconut source)
from prelude.tests.lsp_helpers import in_session  #35 (line in Coconut source)

SOMETHING = CustomMethod("something")  #37 (line in Coconut source)
STEPS = ((25, "step1"), (50, "step2"), (75, "step3"))  #38 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def _definition(handlers: Handlers) -> ServerDefinition[T.Any]:  #41 (line in Coconut source)
    return _coconut_tail_call_of(ServerDefinition)(  #41 (line in Coconut source)
        staticHandlers=const(handlers),  #42 (line in Coconut source)
        defaultConfig=(),  #43 (line in Coconut source)
        configSection="demo",  #44 (line in Coconut source)
        parseConfig=lambda _old, _v: Right(()),  #45 (line in Coconut source)
        options=defaultOptions._replace(optSupportClientInitiatedProgress=True))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_definition)  #41 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _fork(action: T.Any) -> T.Any:  #50 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: forkIO(run(action)))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fork)  #50 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def _steps(token: T.Any, barriers: T.Any) -> T.Any:  #53 (line in Coconut source)
    """Reports a step each time that one of the barriers is opened."""  #54 (line in Coconut source)
    return _coconut_tail_call_of(_fork)(  #55 (line in Coconut source)
        withProgress(  #56 (line in Coconut source)
            "Doing something",  #57 (line in Coconut source)
            token,  #58 (line in Coconut source)
            NotCancellable(),  #59 (line in Coconut source)
            lambda update:  #60 (line in Coconut source)
            (seqM)(  #65 (line in Coconut source)
            mapM_(  #60 (line in Coconut source)
                lambda barrier_and_step:  #61 (line in Coconut source)
                (seqM)(  #62 (line in Coconut source)
                liftIO(waitBarrier(barrier_and_step[0])),  #61 (line in Coconut source)
                update(ProgressAmount(*map(Just, barrier_and_step[1])))),  #62 (line in Coconut source)
                list(zip(barriers, STEPS))),  #63 (line in Coconut source)
            liftIO(waitBarrier(barriers[3])))))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_steps)  #53 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _progress(tp: T.Any) -> Session[T.Any]:  #70 (line in Coconut source)
    """The next report, which has to be of a kind."""  #71 (line in Coconut source)
    return _coconut_tail_call_of(satisfyMaybe)(  #72 (line in Coconut source)
        lambda found: _report(tp, found.message)  #73 (line in Coconut source)
        if (isinstance)(found, FromServerMess) and found.method == SMethod_Progress  #74 (line in Coconut source)
        else nothing)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_progress)  #70 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _report(tp: T.Any, note: T.Any) -> Maybe[T.Any]:  #79 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(nothing), Just, parsed(tp, note.params.value))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #79 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _eventually(tp: T.Any) -> Session[T.Any]:  #83 (line in Coconut source)
    return _coconut_tail_call_of(skipManyTill)(anyMessage, _progress(tp))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_eventually)  #83 (line in Coconut source)


@do  #87 (line in Coconut source)
@_coconut_lazy_annotated  #88 (line in Coconut source)
async def _following(start: Session[T.Any], barriers: T.Any) -> Session[T.Any]:  #88 (line in Coconut source)
    await start  #89 (line in Coconut source)
    await _eventually(WorkDoneProgressBegin)  #90 (line in Coconut source)
    await liftIO(signalBarrier(barriers[0], ()))  #91 (line in Coconut source)
    first = await _progress(WorkDoneProgressReport)  #92 (line in Coconut source)
    await liftIO(signalBarrier(barriers[1], ()))  #93 (line in Coconut source)
    second = await _progress(WorkDoneProgressReport)  #94 (line in Coconut source)
    await liftIO(signalBarrier(barriers[2], ()))  #95 (line in Coconut source)
    third = await _progress(WorkDoneProgressReport)  #96 (line in Coconut source)
    await liftIO(signalBarrier(barriers[3], ()))  #97 (line in Coconut source)
    await _eventually(WorkDoneProgressEnd)  #98 (line in Coconut source)
    return pure([(r.percentage.x, r.message.x) for r in (first, second, third)])  #99 (line in Coconut source)



def _barriers() -> T.List[T.Any]:  #102 (line in Coconut source)
    return [unIO(newBarrier) for _ in range(4)]  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_barriers)  #102 (line in Coconut source)


def test_progress_that_the_server_starts():  #105 (line in Coconut source)
    barriers = _barriers()  #106 (line in Coconut source)
    assert in_session(  #107 (line in Coconut source)
        _following(sendRequest(SOMETHING, None), barriers),  #108 (line in Coconut source)
        definition=_definition(  #109 (line in Coconut source)
            requestHandler(SOMETHING, lambda _request, _respond: _steps(nothing, barriers)))  #110 (line in Coconut source)
        ) == list(STEPS)  #112 (line in Coconut source)



def test_progress_that_the_client_asks_for():  #115 (line in Coconut source)
    barriers = _barriers()  #116 (line in Coconut source)
    assert in_session(  #117 (line in Coconut source)
        _following(  #118 (line in Coconut source)
            sendRequest(  #119 (line in Coconut source)
                SMethod_TextDocumentCodeLens,  #120 (line in Coconut source)
                CodeLensParams(  #121 (line in Coconut source)
                    TextDocumentIdentifier(Uri(".")), workDoneToken=Just("hello"))),  #122 (line in Coconut source)
            barriers),  #125 (line in Coconut source)
        definition=_definition(  #127 (line in Coconut source)
            requestHandler(  #128 (line in Coconut source)
                SMethod_TextDocumentCodeLens,  #129 (line in Coconut source)
                lambda request, _respond: _steps(request.params.workDoneToken, barriers)))  #130 (line in Coconut source)
        ) == list(STEPS)  #133 (line in Coconut source)



@do  #136 (line in Coconut source)
@_coconut_lazy_annotated  #137 (line in Coconut source)
async def _cancelling() -> Session[T.Any]:  #137 (line in Coconut source)
    await sendRequest(SOMETHING, None)  #138 (line in Coconut source)
    asked = await skipManyTill(  #139 (line in Coconut source)
        anyMessage, message(SMethod_WindowWorkDoneProgressCreate))  #140 (line in Coconut source)
    await _eventually(WorkDoneProgressBegin)  #142 (line in Coconut source)
    await sendNotification(  #143 (line in Coconut source)
        SMethod_WindowWorkDoneProgressCancel,  #144 (line in Coconut source)
        WorkDoneProgressCancelParams(asked.params.token))  #145 (line in Coconut source)
    return _eventually(WorkDoneProgressEnd)  #147 (line in Coconut source)



def test_cancelled_progress():  #150 (line in Coconut source)
    ended = unIO(newEmptyMVar)  #151 (line in Coconut source)
    working = withProgress(  #152 (line in Coconut source)
        "Doing something",  #153 (line in Coconut source)
        nothing,  #154 (line in Coconut source)
        NotCancellable(),  #155 (line in Coconut source)
        lambda _update: liftIO(  #156 (line in Coconut source)
            (bind)(  #158 (line in Coconut source)
            try_(threadDelay(20000000), ProgressCancelledException),  #157 (line in Coconut source)
            (_coconut_partial(putMVar, ended)))))  #158 (line in Coconut source)
    in_session(  #161 (line in Coconut source)
        _cancelling(),  #162 (line in Coconut source)
        definition=_definition(  #163 (line in Coconut source)
            requestHandler(SOMETHING, lambda _request, _respond: _fork(working))))  #164 (line in Coconut source)
    assert (isinstance)(unIO(takeMVar(ended)).x, ProgressCancelledException)  #167 (line in Coconut source)



def test_progress_ends_if_its_thread_is_killed():  #170 (line in Coconut source)
    kill = unIO(newEmptyMVar)  #171 (line in Coconut source)
    working = withProgress(  #172 (line in Coconut source)
        "Doing something",  #173 (line in Coconut source)
        nothing,  #174 (line in Coconut source)
        NotCancellable(),  #175 (line in Coconut source)
        lambda _update: liftIO((seqM)(takeMVar(kill), throwIO(AsyncCancelled()))))  #176 (line in Coconut source)
    in_session(  #178 (line in Coconut source)
        (seqM)(  #181 (line in Coconut source)
        (seqM)(  #180 (line in Coconut source)
        _eventually(WorkDoneProgressBegin),  #179 (line in Coconut source)
        liftIO(putMVar(kill, ()))),  #180 (line in Coconut source)
        _eventually(WorkDoneProgressEnd)),  #181 (line in Coconut source)
        definition=_definition(  #182 (line in Coconut source)
            notificationHandler(SMethod_Initialized, lambda _note: _fork(working))))  #183 (line in Coconut source)



@_coconut_tco  #188 (line in Coconut source)
def _folder(name: str) -> WorkspaceFolder:  #188 (line in Coconut source)
    return _coconut_tail_call_of(WorkspaceFolder)(Uri(f"file:///{name}"), name)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folder)  #188 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def _change_folders(added: _coconut.typing.Sequence[str], removed: _coconut.typing.Sequence[str]) -> Session[T.Any]:  #191 (line in Coconut source)
    return _coconut_tail_call_of(sendNotification)(  #192 (line in Coconut source)
        SMethod_WorkspaceDidChangeWorkspaceFolders,  #193 (line in Coconut source)
        DidChangeWorkspaceFoldersParams(  #194 (line in Coconut source)
            WorkspaceFoldersChangeEvent(  #195 (line in Coconut source)
                [_folder(name) for name in added], [_folder(name) for name in removed])))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_folders)  #191 (line in Coconut source)


def test_workspace_folders():  #202 (line in Coconut source)
    seen = []  #203 (line in Coconut source)

    @_coconut_tco  #205 (line in Coconut source)
    def note(_note: T.Any) -> T.Any:  #205 (line in Coconut source)
        return _coconut_tail_call_of((bind))(getWorkspaceFolders, (lambda folders: liftIO(IO(lambda: seen.append({f.name for f in folders.x})))))  # NOQA (a log)  #206 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"T": lambda: T})  #205 (line in Coconut source)


    in_session(  #212 (line in Coconut source)
        (seqM)(_change_folders(["bar",], []), _change_folders(["baz",], ["bar",])),  #213 (line in Coconut source)
        defaultConfig._replace(initialWorkspaceFolders=Just([_folder("one"),])),  #214 (line in Coconut source)
        _definition(  #215 (line in Coconut source)
            (mappend)(notificationHandler(  #217 (line in Coconut source)
            SMethod_Initialized, note), notificationHandler(  #216 (line in Coconut source)
                SMethod_WorkspaceDidChangeWorkspaceFolders, note))))  #218 (line in Coconut source)
    assert seen == [{"one"}, {"one", "bar"}, {"one", "baz"}]  #222 (line in Coconut source)
