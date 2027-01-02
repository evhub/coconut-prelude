#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa26b9eef

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/lsp_helpers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A language server that answers everything with the same few things, for the
tests of Language.LSP (the DummyServer of Haskell's lsp-test).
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



import os  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from tempfile import TemporaryDirectory  #8 (line in Coconut source)

from prelude.base.classes import asActionOf  #10 (line in Coconut source)
from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import liftIO  #10 (line in Coconut source)
from prelude.base.classes import mconcat  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.classes import seqM  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.foldable import mapM_  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.io import unIO  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #15 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #15 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryReadMVar  #16 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #17 (line in Coconut source)
from prelude.Control.Monad.Reader import ReaderT  #18 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #18 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #18 (line in Coconut source)
from prelude.Data.Aeson import Value  #19 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #19 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #20 (line in Coconut source)
from prelude.Language.LSP.LogAction import noLogging  #21 (line in Coconut source)
from prelude.Language.LSP.Protocol.Capabilities import fullLatestClientCaps  #22 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Message")  # NOQA (every kind of message)  #23 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import *  # NOQA (every kind of message)  #23 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every kind of message)  #23 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Types")  # NOQA (every kind of result)  #24 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import *  # NOQA (every kind of result)  #24 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (every kind of result)  #24 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Common import parsed  #25 (line in Coconut source)
from prelude.Language.LSP.Server import Handlers  #26 (line in Coconut source)
from prelude.Language.LSP.Server import Iso  #26 (line in Coconut source)
from prelude.Language.LSP.Server import RegistrationToken  #26 (line in Coconut source)
from prelude.Language.LSP.Server import ServerDefinition  #26 (line in Coconut source)
from prelude.Language.LSP.Server import defaultOptions  #26 (line in Coconut source)
from prelude.Language.LSP.Server import getConfig  #26 (line in Coconut source)
from prelude.Language.LSP.Server import notificationHandler  #26 (line in Coconut source)
from prelude.Language.LSP.Server import registerCapability  #26 (line in Coconut source)
from prelude.Language.LSP.Server import requestHandler  #26 (line in Coconut source)
from prelude.Language.LSP.Server import runLspT  #26 (line in Coconut source)
from prelude.Language.LSP.Server import runServerWithHandles  #26 (line in Coconut source)
from prelude.Language.LSP.Server import sendNotification  #26 (line in Coconut source)
from prelude.Language.LSP.Server import sendRequest  #26 (line in Coconut source)
from prelude.Language.LSP.Server import unregisterCapability  #26 (line in Coconut source)
from prelude.typevars import TypeForm  #42 (line in Coconut source)
from prelude.Language.LSP.Test import SessionConfig  #43 (line in Coconut source)
from prelude.Language.LSP.Test import defaultConfig  #43 (line in Coconut source)
from prelude.Language.LSP.Test import runSessionWithHandles  #43 (line in Coconut source)

SIMPLE = "module Main where\n\nmain :: IO ()\nmain = putStrLn \"hi\"\n"  #49 (line in Coconut source)
MAIN = "main :: IO Int\nmain = return (42)\n"  #50 (line in Coconut source)

if TYPE_CHECKING:  #52 (line in Coconut source)
    _Tokens = _coconut.TypeAliasType("_Tokens", 'MVar[RegistrationToken]')  # type: _coconut.typing.TypeAlias  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    _Tokens = _coconut_type_alias('_Tokens', 'MVar[RegistrationToken]', _coconut.globals())  #52 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def known(tp: TypeForm[_coconut_typevar_A_0], v: Value) -> _coconut_typevar_A_0:  #55 (line in Coconut source)
    """What's in some JSON that is surely right."""  #56 (line in Coconut source)
    return _coconut_tail_call_of(either)(error, ident, parsed(tp, v))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(known)  #55 (line in Coconut source)


def _answering(result: T.Any) -> _coconut.typing.Callable[[T.Any, T.Any], T.Any]:  #60 (line in Coconut source)
    """A handler that always answers with the same."""  #61 (line in Coconut source)
    return lambda _request, respond: respond(Right(result))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answering)  #60 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _log(message: str) -> T.Any:  #65 (line in Coconut source)
    return _coconut_tail_call_of(sendNotification)(  #66 (line in Coconut source)
        SMethod_WindowLogMessage, LogMessageParams(MessageType.Log, message))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log)  #65 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _warn_later(uri: Uri) -> T.Any:  #71 (line in Coconut source)
    """Finds a problem in a document, after a little while."""  #72 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(  #73 (line in Coconut source)
        lambda run: forkIO(  #74 (line in Coconut source)
            (seqM)(  #76 (line in Coconut source)
            threadDelay(30000),  #75 (line in Coconut source)
            run(  #76 (line in Coconut source)
                sendNotification(  #77 (line in Coconut source)
                    SMethod_TextDocumentPublishDiagnostics,  #78 (line in Coconut source)
                    PublishDiagnosticsParams(  #79 (line in Coconut source)
                        uri, [  #80 (line in Coconut source)
                            Diagnostic(  #82 (line in Coconut source)
                                mkRange(0, 0, 0, 1),  #83 (line in Coconut source)
                                "Here's a warning",  #84 (line in Coconut source)
                                severity=Just(DiagnosticSeverity.Warning),  #85 (line in Coconut source)
                                code=Just(42),  #86 (line in Coconut source)
                                source=Just("dummy-server")),]))))))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_warn_later)  #71 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def _watch(pattern: str, token: _Tokens) -> T.Any:  #97 (line in Coconut source)
    return _coconut_tail_call_of((bind))(registerCapability(  #98 (line in Coconut source)
        noLogging,  #99 (line in Coconut source)
        SMethod_WorkspaceDidChangeWatchedFiles,  #100 (line in Coconut source)
        DidChangeWatchedFilesRegistrationOptions(  #101 (line in Coconut source)
            [FileSystemWatcher(pattern, Just(WatchKind.Create)),]),  #102 (line in Coconut source)
        lambda _note: _log("got workspace/didChangeWatchedFiles")),  #104 (line in Coconut source)
        (lambda found: liftIO(putMVar(token, found.x))))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_watch)  #97 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _unwatch(token: _Tokens) -> T.Any:  #108 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(tryReadMVar(token)), (lambda found: unregisterCapability(found.x)))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwatch)  #108 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _opened(note: TNotificationMessage[DidOpenTextDocumentParams]) -> T.Any:  #112 (line in Coconut source)
    _coconut_where_uri_0 = note.params.textDocument.uri  #133 (line in Coconut source)
    _coconut_where_path_0 = fromJust(uriToFilePath(_coconut_where_uri_0))  #134 (line in Coconut source)


    return _coconut_tail_call_of((bind))(ask,  #113 (line in Coconut source)
        (lambda tokens: mapM_(  #114 (line in Coconut source)
            ident, [  #115 (line in Coconut source)
                *([_warn_later(_coconut_where_uri_0),] if _coconut_where_path_0.endswith(".hs") else []), *(  #117 (line in Coconut source)
                    [_watch("*.watch", tokens[0]),] if  #119 (line in Coconut source)
                    _coconut_where_path_0.endswith(".register")  #120 (line in Coconut source)
                    else []), *(  #121 (line in Coconut source)
                    [_watch(os.path.join(os.path.dirname(_coconut_where_path_0), "*.watch"), tokens[1]),] if  #124 (line in Coconut source)
                    _coconut_where_path_0.endswith(".register.abs")  #125 (line in Coconut source)
                    else []),  #126 (line in Coconut source)
                *([_unwatch(tokens[0]),] if _coconut_where_path_0.endswith(".unregister") else []),  #128 (line in Coconut source)
                *([_unwatch(tokens[1]),] if _coconut_where_path_0.endswith(".unregister.abs") else [])])))  #129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opened)  #112 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def _execute(request: TRequestMessage[ExecuteCommandParams], respond: T.Any) -> T.Any:  #137 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(respond(Right(None)), sendRequest(  #138 (line in Coconut source)
        SMethod_WorkspaceApplyEdit,  #139 (line in Coconut source)
        ApplyWorkspaceEditParams(  #140 (line in Coconut source)
            _EDITS[request.params.command](fromJust(request.params.arguments)[0]),  #141 (line in Coconut source)
            Just("Howdy edit")),  #142 (line in Coconut source)
        lambda _result: pure(())))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_execute)  #137 (line in Coconut source)


_HOWDY = TextEdit(mkRange(0, 0, 0, 5), "howdy")  #148 (line in Coconut source)
_EDITS: T.Dict[str, _coconut.typing.Callable[[T.Any], WorkspaceEdit]] = {  #149 (line in Coconut source)
    "doAnEdit": lambda doc: WorkspaceEdit(  #150 (line in Coconut source)
        changes=Just(frozendict({known(Uri, doc): [_HOWDY,]}))),  #151 (line in Coconut source)
    "doAVersionedEdit": lambda doc: WorkspaceEdit(  #153 (line in Coconut source)
        documentChanges=Just([  #154 (line in Coconut source)
                TextDocumentEdit(  #156 (line in Coconut source)
                    known(OptionalVersionedTextDocumentIdentifier, doc), [_HOWDY,]),]))}  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _actions(request: TRequestMessage[CodeActionParams], respond: T.Any) -> T.Any:  #165 (line in Coconut source)
    return _coconut_tail_call_of(respond)(  #166 (line in Coconut source)
        Right([  #167 (line in Coconut source)
                CodeAction(  #169 (line in Coconut source)
                    "Delete this",  #170 (line in Coconut source)
                    diagnostics=Just([d,]),  #171 (line in Coconut source)
                    command=Just(Command("", "deleteThis")))  #172 (line in Coconut source)
                for d in request.params.context.diagnostics]))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_actions)  #165 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _prepared(  #180 (line in Coconut source)
    request: TRequestMessage[CallHierarchyPrepareParams],  #181 (line in Coconut source)
    respond: T.Any  #182 (line in Coconut source)
    ) -> T.Any:  #183 (line in Coconut source)
    return _coconut_tail_call_of(respond)(  #184 (line in Coconut source)
        Right(  #185 (line in Coconut source)
            None  #186 (line in Coconut source)
            if request.params.position == Position(0, 0)  #187 (line in Coconut source)
            else [  #188 (line in Coconut source)
                CallHierarchyItem(  #189 (line in Coconut source)
                    "foo",  #190 (line in Coconut source)
                    SymbolKind.Method,  #191 (line in Coconut source)
                    Uri(""),  #192 (line in Coconut source)
                    mkRange(2, 3, 4, 5),  #193 (line in Coconut source)
                    mkRange(2, 3, 4, 5)),]))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prepared)  #180 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def _tokens(_request: T.Any, respond: T.Any) -> T.Any:  #201 (line in Coconut source)
    return _coconut_tail_call_of(respond)(  #202 (line in Coconut source)
        either(  #203 (line in Coconut source)
            lambda problem: Left(TResponseError(ErrorCodes.InternalError, problem)),  #204 (line in Coconut source)
            Right,  #205 (line in Coconut source)
            makeSemanticTokens(  #206 (line in Coconut source)
                defaultSemanticTokensLegend,  #207 (line in Coconut source)
                [SemanticTokenAbsolute(0, 1, 2, SemanticTokenTypes.Type, []),])))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #201 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def _hints(request: TRequestMessage[InlayHintParams], respond: T.Any) -> T.Any:  #214 (line in Coconut source)
    return _coconut_tail_call_of(respond)(  #215 (line in Coconut source)
        Right([  #216 (line in Coconut source)
                InlayHint(  #218 (line in Coconut source)
                    request.params.range_.end,  #219 (line in Coconut source)
                    ":: Text",  #220 (line in Coconut source)
                    data=Just(toJSON(request.params.range_.start))),]))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hints)  #214 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def _resolved(request: TRequestMessage[InlayHint], respond: T.Any) -> T.Any:  #228 (line in Coconut source)
    _coconut_where_start_0 = known(Position, fromJust(request.params.data))  #236 (line in Coconut source)


    return _coconut_tail_call_of(respond)(  #229 (line in Coconut source)
        Right(  #230 (line in Coconut source)
            request.params._replace(  #231 (line in Coconut source)
                data=nothing, tooltip=Just(f"start at {_coconut_where_start_0.line},{_coconut_where_start_0.character}"))))  #232 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #228 (line in Coconut source)


HANDLERS: Handlers = mconcat([  #239 (line in Coconut source)
        notificationHandler(SMethod_Initialized, lambda _note: _log("initialized")),  #241 (line in Coconut source)
        requestHandler(  #242 (line in Coconut source)
            SMethod_CustomMethod("getConfig"),  #243 (line in Coconut source)
            lambda _request, respond: (bind)(getConfig, (lambda c: respond(Right(toJSON(c)))))),  #244 (line in Coconut source)
        requestHandler(  #246 (line in Coconut source)
            SMethod_TextDocumentHover, _answering(Hover(mkPlainText("hello")))),  #247 (line in Coconut source)
        requestHandler(SMethod_TextDocumentSignatureHelp, _answering(SignatureHelp([]))),  #249 (line in Coconut source)
        requestHandler(  #250 (line in Coconut source)
            SMethod_TextDocumentDocumentSymbol,  #251 (line in Coconut source)
            _answering([  #252 (line in Coconut source)
                    DocumentSymbol(  #254 (line in Coconut source)
                        "foo",  #255 (line in Coconut source)
                        SymbolKind.Object,  #256 (line in Coconut source)
                        mkRange(0, 0, 3, 6),  #257 (line in Coconut source)
                        mkRange(0, 0, 3, 6)),])),  #258 (line in Coconut source)
        notificationHandler(SMethod_TextDocumentDidOpen, _opened),  #263 (line in Coconut source)
        notificationHandler(  #264 (line in Coconut source)
            SMethod_TextDocumentDidChange,  #265 (line in Coconut source)
            lambda note: sendNotification(  #266 (line in Coconut source)
                SMethod_CustomMethod("custom/textDocument/didChange"),  #267 (line in Coconut source)
                toJSON(note.params))),  #268 (line in Coconut source)
        requestHandler(SMethod_WorkspaceExecuteCommand, _execute),  #271 (line in Coconut source)
        requestHandler(SMethod_TextDocumentCodeAction, _actions),  #272 (line in Coconut source)
        requestHandler(  #273 (line in Coconut source)
            SMethod_TextDocumentCompletion,  #274 (line in Coconut source)
            _answering(CompletionList(True, [CompletionItem("foo"),]))),  #275 (line in Coconut source)
        requestHandler(SMethod_TextDocumentPrepareCallHierarchy, _prepared),  #277 (line in Coconut source)
        requestHandler(  #278 (line in Coconut source)
            SMethod_CallHierarchyIncomingCalls,  #279 (line in Coconut source)
            lambda request, respond: respond(  #280 (line in Coconut source)
                Right([  #281 (line in Coconut source)
                        CallHierarchyIncomingCall(  #283 (line in Coconut source)
                            request.params.item, [mkRange(2, 3, 4, 5),]),]))),  #284 (line in Coconut source)
        requestHandler(  #290 (line in Coconut source)
            SMethod_CallHierarchyOutgoingCalls,  #291 (line in Coconut source)
            lambda request, respond: respond(  #292 (line in Coconut source)
                Right([  #293 (line in Coconut source)
                        CallHierarchyOutgoingCall(  #295 (line in Coconut source)
                            request.params.item, [mkRange(4, 5, 2, 3),]),]))),  #296 (line in Coconut source)
        requestHandler(SMethod_TextDocumentSemanticTokensFull, _tokens),  #302 (line in Coconut source)
        requestHandler(SMethod_TextDocumentInlayHint, _hints),  #303 (line in Coconut source)
        requestHandler(SMethod_InlayHintResolve, _resolved)])  #304 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #239 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def _interpreted(found: T.Any) -> Iso:  #309 (line in Coconut source)
    """Handlers can also be in a monad over LspM."""  #310 (line in Coconut source)
    _coconut_where_env_0, _coconut_where_tokens_0 = found  #312 (line in Coconut source)


    return _coconut_tail_call_of(Iso)(lambda m: runLspT(_coconut_where_env_0, runReaderT((asActionOf)(m, _READER), _coconut_where_tokens_0)), liftIO)  #311 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interpreted)  #309 (line in Coconut source)


_READER = ReaderT.__pure__(None)  #315 (line in Coconut source)


@do  #318 (line in Coconut source)
@_coconut_lazy_annotated  #319 (line in Coconut source)
async def _starting(env: T.Any, _request: T.Any) -> IO[T.Any]:  #319 (line in Coconut source)
    return pure(Right((env, (await newEmptyMVar, await newEmptyMVar))))  #320 (line in Coconut source)



DUMMY: ServerDefinition[int] = ServerDefinition(  #323 (line in Coconut source)
    staticHandlers=const(HANDLERS),  #324 (line in Coconut source)
    defaultConfig=1,  #325 (line in Coconut source)
    configSection="dummy",  #326 (line in Coconut source)
    parseConfig=lambda _old, v: parsed(int, v),  #327 (line in Coconut source)
    doInitialize=_starting,  #328 (line in Coconut source)
    interpretHandler=_interpreted,  #329 (line in Coconut source)
    options=defaultOptions._replace(  #330 (line in Coconut source)
        optExecuteCommandCommands=Just(["doAnEdit", "doAVersionedEdit"])))  #331 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #323 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #336 (line in Coconut source)

def serving(  #336 (line in Coconut source)
    definition: ServerDefinition[T.Any],  #337 (line in Coconut source)
    client: _coconut.typing.Callable[[T.Any, T.Any], IO[_coconut_typevar_A_1]]) -> _coconut_typevar_A_1:  #338 (line in Coconut source)
    """Runs a client, given the input and output of a server in this process."""  #340 (line in Coconut source)
    to_read, to_write = os.pipe()  #341 (line in Coconut source)
    from_read, from_write = os.pipe()  #342 (line in Coconut source)
    with open(to_read, "rb") as hin, open(to_write, "wb") as server_in:  #343 (line in Coconut source)
        with open(from_read, "rb") as server_out, open(from_write, "wb") as hout:  #344 (line in Coconut source)
            unIO(  #345 (line in Coconut source)
                forkIO(  #346 (line in Coconut source)
                    runServerWithHandles(noLogging, noLogging, hin, hout, definition)))  #347 (line in Coconut source)
            return unIO(client(server_in, server_out))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serving)  #336 (line in Coconut source)


def in_session(  #353 (line in Coconut source)
    session: T.Any,  #354 (line in Coconut source)
    config: SessionConfig=defaultConfig._replace(messageTimeout=20),  #355 (line in Coconut source)
    definition: ServerDefinition[T.Any]=DUMMY,  #356 (line in Coconut source)
    caps: ClientCapabilities=fullLatestClientCaps  #357 (line in Coconut source)
    ) -> T.Any:  #358 (line in Coconut source)
    """Runs a session with the dummy server, in a directory with a few files."""  #359 (line in Coconut source)
    with TemporaryDirectory() as root:  #360 (line in Coconut source)
        consume(  #361 (line in Coconut source)
            (_write(os.path.join(root, name), text)  #362 (line in Coconut source)
            for name, text in {"simple.hs": SIMPLE, "Main.hs": MAIN}.items()))  #363 (line in Coconut source)
        return serving(  #365 (line in Coconut source)
            definition,  #366 (line in Coconut source)
            lambda server_in, server_out: runSessionWithHandles(  #367 (line in Coconut source)
                server_in, server_out, config, caps, root, session))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_session)  #353 (line in Coconut source)


def _write(path: str, text: str) -> None:  #373 (line in Coconut source)
    with open(path, "w", encoding="utf-8", newline="") as file:  #374 (line in Coconut source)
        file.write(text)  #375 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #373 (line in Coconut source)
