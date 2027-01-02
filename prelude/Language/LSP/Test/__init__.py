#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7c2b6f5a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Language/LSP/Test/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Test: testing a language server the way an editor uses it (the
lsp-test package). A Session is a script: it opens and changes documents, asks
the server for things, and waits for messages. The combinators that parsers
have, such as skipManyTill and many, work on it.

@do
async def hovers() -> Session[None]:
    doc = await openDoc("Main.py", LanguageKind.Python)
    found = await getHover(doc, Position(1, 2))
    return liftIO(IO(() => print(found)))

unIO(runSession("my-server --stdio", fullLatestClientCaps, "tests/data", hovers()))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import os as _os  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.classes import seqM  #19 (line in Coconut source)
from prelude.base.do_notation import do  #20 (line in Coconut source)
from prelude.base.foldable import mapM_  #21 (line in Coconut source)
from prelude.base.foldable import traverse  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.base.types import either  #23 (line in Coconut source)
from prelude.base.types import error  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #35 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #36 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #36 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #36 (line in Coconut source)
from prelude.Control.Exception import throwIO  #37 (line in Coconut source)
from prelude.Control.Monad import forever  #38 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Control.Monad.Combinators")  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Monad.Combinators import *  # NOQA (re-exported)  #39 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Monad.Combinators import manyTill_  #40 (line in Coconut source)
from prelude.Control.Monad.Combinators import skipManyTill  #40 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #41 (line in Coconut source)
from prelude.Data.ByteString import hGetLine  #42 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #43 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #43 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Message")  # NOQA (every kind of message)  #44 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import *  # NOQA (every kind of message)  #44 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (every kind of message)  #44 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Types")  # NOQA (every kind of parameters)  #45 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import *  # NOQA (every kind of parameters)  #45 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (every kind of parameters)  #45 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Common import encoded  #46 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Test.Exceptions")  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Language.LSP.Test.Exceptions import *  # NOQA (re-exported)  #47 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (re-exported)  #47 (line in Coconut source)
from prelude.Language.LSP.Test.Exceptions import IllegalInitSequenceMessage  #48 (line in Coconut source)
from prelude.Language.LSP.Test.Exceptions import IncorrectApplyEditRequest  #48 (line in Coconut source)
from prelude.Language.LSP.Test.Exceptions import UnexpectedDiagnostics  #48 (line in Coconut source)
from prelude.Language.LSP.Test.Exceptions import UnexpectedResponseError  #48 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Test.Parsing")  # NOQA (re-exported)  #54 (line in Coconut source)
from prelude.Language.LSP.Test.Parsing import *  # NOQA (re-exported)  #54 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (re-exported)  #54 (line in Coconut source)
from prelude.Language.LSP.Test.Parsing import anyMessage  #55 (line in Coconut source)
from prelude.Language.LSP.Test.Parsing import message  #55 (line in Coconut source)
from prelude.Language.LSP.Test.Parsing import responseForId  #55 (line in Coconut source)
from prelude.Language.LSP.Test.Session import satisfyMaybe  # NOQA (re-exported)  #56 (line in Coconut source)
from prelude.Language.LSP.Test.Session import withTimeout  # NOQA (re-exported)  #56 (line in Coconut source)
from prelude.Language.LSP.Test.Session import Session  #57 (line in Coconut source)
from prelude.Language.LSP.Test.Session import SessionConfig  #57 (line in Coconut source)
from prelude.Language.LSP.Test.Session import applyWorkspaceEdit  #57 (line in Coconut source)
from prelude.Language.LSP.Test.Session import changingVFS  #57 (line in Coconut source)
from prelude.Language.LSP.Test.Session import defaultConfig  #57 (line in Coconut source)
from prelude.Language.LSP.Test.Session import documentChangeUri  #57 (line in Coconut source)
from prelude.Language.LSP.Test.Session import gets  #57 (line in Coconut source)
from prelude.Language.LSP.Test.Session import liftSession  #57 (line in Coconut source)
from prelude.Language.LSP.Test.Session import modifyState  #57 (line in Coconut source)
from prelude.Language.LSP.Test.Session import runSession_  #57 (line in Coconut source)
from prelude.Language.LSP.Test.Session import sendMessage  #57 (line in Coconut source)
from prelude.Language.LSP.Test.Session import withContext  #57 (line in Coconut source)
from prelude.Language.LSP.VFS import VirtualFile  #71 (line in Coconut source)
from prelude.Language.LSP.VFS import changeFromClientVFS  #71 (line in Coconut source)
from prelude.Language.LSP.VFS import closeVFS  #71 (line in Coconut source)
from prelude.Language.LSP.VFS import openVFS  #71 (line in Coconut source)
from prelude.System.Directory import canonicalizePath  #77 (line in Coconut source)
from prelude.System.FilePath import isAbsolute  #78 (line in Coconut source)
from prelude.System.FilePath import _coconut_op_U3c_U2f_U3e  #78 (line in Coconut source)
from prelude.System.FilePath.Glob import match as _glob_match  #79 (line in Coconut source)
from prelude.System.Process import CreatePipe  #80 (line in Coconut source)
from prelude.System.Process import CreateProcess  #80 (line in Coconut source)
from prelude.System.Process import ProcessHandle  #80 (line in Coconut source)
from prelude.System.Process import proc  #80 (line in Coconut source)
from prelude.System.Process import withCreateProcess  #80 (line in Coconut source)

# Running


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def runSession(  #91 (line in Coconut source)
    serverExe: str,  #92 (line in Coconut source)
    caps: ClientCapabilities,  #93 (line in Coconut source)
    rootDir: str,  #94 (line in Coconut source)
    session: Session[_coconut_typevar_A_0]  #95 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #96 (line in Coconut source)
    """
    runSession :: String -> ClientCapabilities -> FilePath -> Session a -> IO a
    -- starts a server by its command, and runs the session in a directory
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(runSessionWithConfig)(defaultConfig, serverExe, caps, rootDir, session)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSession)  #91 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def runSessionWithConfig(  #104 (line in Coconut source)
    config: SessionConfig,  #105 (line in Coconut source)
    serverExe: str,  #106 (line in Coconut source)
    caps: ClientCapabilities,  #107 (line in Coconut source)
    rootDir: str,  #108 (line in Coconut source)
    session: Session[_coconut_typevar_A_1]  #109 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_1]:  #110 (line in Coconut source)
    """
    runSessionWithConfig :: SessionConfig -> String -> ClientCapabilities -> FilePath -> Session a -> IO a
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(runSessionWithConfigCustomProcess)(ident, config, serverExe, caps, rootDir, session)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSessionWithConfig)  #104 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def runSessionWithConfigCustomProcess(  #117 (line in Coconut source)
    modifyCreateProcess: _coconut.typing.Callable[[CreateProcess], CreateProcess],  #118 (line in Coconut source)
    config: SessionConfig,  #119 (line in Coconut source)
    serverExe: str,  #120 (line in Coconut source)
    caps: ClientCapabilities,  #121 (line in Coconut source)
    rootDir: str,  #122 (line in Coconut source)
    session: Session[_coconut_typevar_A_2]  #123 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_2]:  #124 (line in Coconut source)
    """
    runSessionWithConfigCustomProcess :: (CreateProcess -> CreateProcess) -> SessionConfig -> String -> ClientCapabilities -> FilePath -> Session a -> IO a
    """  #127 (line in Coconut source)
    _coconut_where_command_0, *_coconut_where_args_0 = serverExe.split()  #145 (line in Coconut source)


    return _coconut_tail_call_of(withCreateProcess)(  #128 (line in Coconut source)
        modifyCreateProcess(proc(_coconut_where_command_0, _coconut_where_args_0))._replace(  #129 (line in Coconut source)
            std_in=CreatePipe(), std_out=CreatePipe(), std_err=CreatePipe()),  #130 (line in Coconut source)
        lambda serverIn, serverOut, serverErr, process: withAsync(  #132 (line in Coconut source)
            _forwarding(_overridden(config).logStdErr, fromJust(serverErr)),  #133 (line in Coconut source)
            lambda _: runSessionWithHandles_(  #134 (line in Coconut source)
                Just(process),  #135 (line in Coconut source)
                fromJust(serverIn),  #136 (line in Coconut source)
                fromJust(serverOut),  #137 (line in Coconut source)
                config,  #138 (line in Coconut source)
                caps,  #139 (line in Coconut source)
                rootDir,  #140 (line in Coconut source)
                session)))  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSessionWithConfigCustomProcess)  #117 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _forwarding(shown: bool, handle: T.Any) -> IO[T.Any]:  #148 (line in Coconut source)
    """Reads what the server writes to stderr, and prints it if that's wanted."""  #149 (line in Coconut source)
    return _coconut_tail_call_of(forever)(  #150 (line in Coconut source)
        (bind)  #151 (line in Coconut source)
        (  #150 (line in Coconut source)
        hGetLine(handle),  #151 (line in Coconut source)
            (lambda line: IO(lambda: print(line.decode(errors="replace")) if shown else None))))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forwarding)  #148 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def runSessionWithHandles(  #157 (line in Coconut source)
    serverIn: T.Any,  #158 (line in Coconut source)
    serverOut: T.Any,  #159 (line in Coconut source)
    config: SessionConfig,  #160 (line in Coconut source)
    caps: ClientCapabilities,  #161 (line in Coconut source)
    rootDir: str,  #162 (line in Coconut source)
    session: Session[_coconut_typevar_A_3]  #163 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #164 (line in Coconut source)
    """
    runSessionWithHandles :: Handle -> Handle -> SessionConfig -> ClientCapabilities -> FilePath -> Session a -> IO a
    -- with a server that's running already, given its input and output
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(runSessionWithHandles_)(  #169 (line in Coconut source)
        nothing, serverIn, serverOut, config, caps, rootDir, session)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSessionWithHandles)  #157 (line in Coconut source)


@do  #174 (line in Coconut source)
@_coconut_lazy_annotated  #175 (line in Coconut source)
async def runSessionWithHandles_(  #175 (line in Coconut source)
    process: Maybe[ProcessHandle],  #176 (line in Coconut source)
    serverIn: T.Any,  #177 (line in Coconut source)
    serverOut: T.Any,  #178 (line in Coconut source)
    config: SessionConfig,  #179 (line in Coconut source)
    caps: ClientCapabilities,  #180 (line in Coconut source)
    rootDir: str,  #181 (line in Coconut source)
    session: Session[T.Any]  #182 (line in Coconut source)
    ) -> IO[T.Any]:  #183 (line in Coconut source)
    """
    runSessionWithHandles' :: Maybe ProcessHandle -> Handle -> Handle -> SessionConfig -> ClientCapabilities -> FilePath -> Session a -> IO a
    """  #186 (line in Coconut source)
    root = await canonicalizePath(rootDir)  #187 (line in Coconut source)
    return runSession_(  #188 (line in Coconut source)
        serverIn,  #189 (line in Coconut source)
        serverOut,  #190 (line in Coconut source)
        process,  #191 (line in Coconut source)
        _overridden(config),  #192 (line in Coconut source)
        caps,  #193 (line in Coconut source)
        rootDir,  #194 (line in Coconut source)
        (seqM)(request_(SMethod_Shutdown, None), sendNotification(SMethod_Exit, None)),  #195 (line in Coconut source)
        (seqM)(  #207 (line in Coconut source)
        _initialized(  #196 (line in Coconut source)
            InitializeParams(  #197 (line in Coconut source)
                _os.getpid(),  #198 (line in Coconut source)
                filePathToUri(root),  #199 (line in Coconut source)
                caps,  #200 (line in Coconut source)
                clientInfo=Just(ClientInfo("lsp-test")),  #201 (line in Coconut source)
                rootPath=Just(root),  #202 (line in Coconut source)
                initializationOptions=Just(encoded(config.lspConfig)),  #203 (line in Coconut source)
                trace=Just(TraceValue.Off),  #204 (line in Coconut source)
                workspaceFolders=config.initialWorkspaceFolders)),  #205 (line in Coconut source)
        session))  #207 (line in Coconut source)



@_coconut_tco  #211 (line in Coconut source)
def _overridden(config: SessionConfig) -> SessionConfig:  #211 (line in Coconut source)
    """The configuration, where environment variables go first."""  #212 (line in Coconut source)
    return _coconut_tail_call_of(config._replace)(  #213 (line in Coconut source)
        logMessages=_flag("LSP_TEST_LOG_MESSAGES", config.logMessages),  #214 (line in Coconut source)
        logStdErr=_flag("LSP_TEST_LOG_STDERR", config.logStdErr))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_overridden)  #211 (line in Coconut source)


def _flag(name: str, default: bool) -> bool:  #219 (line in Coconut source)
    return _os.environ.get(name, "1" if default else "0") != "0"  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flag)  #219 (line in Coconut source)


@do  #223 (line in Coconut source)
@_coconut_lazy_annotated  #224 (line in Coconut source)
async def _initialized(params: InitializeParams) -> Session[T.Any]:  #224 (line in Coconut source)
    """Says hello. What the server sends before its answer comes up again after it."""  #225 (line in Coconut source)
    i = await sendRequest(SMethod_Initialize, params)  #226 (line in Coconut source)
    between, answer = await manyTill_(anyMessage, responseForId(SMethod_Initialize, i))  #227 (line in Coconut source)
    await liftSession(  #228 (line in Coconut source)
        either(  #229 (line in Coconut source)
            lambda problem: IO(  #230 (line in Coconut source)
                lambda: print(f"Error while initializing: {problem.message}")),  #231 (line in Coconut source)
            const(pure(())),  #233 (line in Coconut source)
            answer.result))  #234 (line in Coconut source)
    await withContext(lambda context: putMVar(context.initRsp, answer))  #237 (line in Coconut source)
    await sendNotification(SMethod_Initialized, InitializedParams())  #238 (line in Coconut source)
    await mapM_(_check_early, between)  #239 (line in Coconut source)
    return modifyState(  #240 (line in Coconut source)
        lambda state: state._replace(  #241 (line in Coconut source)
            received=(*between, *state.received[state.position:]), position=0))  #242 (line in Coconut source)



@_coconut_tco  #247 (line in Coconut source)
def _check_early(early: FromServerMessage[T.Any]) -> Session[T.Any]:  #247 (line in Coconut source)
    return _coconut_tail_call_of(liftSession)(  #248 (line in Coconut source)
        pure(())  #249 (line in Coconut source)
        if (isinstance)(early, FromServerMess)  #250 (line in Coconut source)
        and early.method  #251 (line in Coconut source)
        in (  #252 (line in Coconut source)
            SMethod_WindowShowMessage,  #253 (line in Coconut source)
            SMethod_WindowLogMessage,  #254 (line in Coconut source)
            SMethod_TelemetryEvent,  #255 (line in Coconut source)
            SMethod_WindowShowMessageRequest)  #256 (line in Coconut source)
        else throwIO(IllegalInitSequenceMessage(early)))  #258 (line in Coconut source)


#: initializeResponse :: Session (TResponseMessage Method_Initialize)
#: -- what the server said about itself
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_early)  #247 (line in Coconut source)


initializeResponse: Session[TResponseMessage[InitializeResult]] = withContext(  #264 (line in Coconut source)
    _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.initRsp) if TYPE_CHECKING else _coconut.operator.attrgetter("initRsp")), (readMVar, 0, False)))  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)

# Sending


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #271 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def sendRequest(m: _coconut.typing.Union[Request[_coconut_typevar_P_0, T.Any], CustomMethod], params: _coconut_typevar_P_0) -> Session[LspId]:  #271 (line in Coconut source)
    """
    sendRequest :: SClientMethod m -> MessageParams m -> Session (LspId m)
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of((bind))(gets(((lambda _coconut_obj: _coconut_obj.curReqId) if TYPE_CHECKING else _coconut.operator.attrgetter("curReqId"))),  #275 (line in Coconut source)
        (lambda i: (seqM)((seqM)((seqM)(modifyState(_coconut.operator.methodcaller("_replace", curReqId=i + 1)),  #276 (line in Coconut source)
        withContext(  #277 (line in Coconut source)
            lambda context: modifyMVar(  #278 (line in Coconut source)
                context.requestMap,  #279 (line in Coconut source)
                lambda requests: pure((frozendict({**requests, i: m}), ()))))),  #280 (line in Coconut source)
        sendMessage(TRequestMessage(i, m, params))),  #283 (line in Coconut source)
        pure(i))))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendRequest)  #271 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #288 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #288 (line in Coconut source)

@_coconut_tco  #295 (line in Coconut source)
def request(  #288 (line in Coconut source)
    m: _coconut.typing.Union[Request[_coconut_typevar_P_1, _coconut_typevar_R_0], CustomMethod],  #289 (line in Coconut source)
    params:  #290 (line in Coconut source)
    _coconut_typevar_P_1) -> Session[TResponseMessage[_coconut_typevar_R_0]]:  #291 (line in Coconut source)
    """
    request :: SClientMethod m -> MessageParams m -> Session (TResponseMessage m)
    -- sends a request, and waits for the answer
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest(m, params).__bind__)(  #296 (line in Coconut source)
        lambda i: skipManyTill(anyMessage, responseForId(m, i)))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(request)  #288 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #301 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def request_(m: _coconut.typing.Union[Request[_coconut_typevar_P_2, T.Any], CustomMethod], params: _coconut_typevar_P_2) -> Session[Unit]:  #301 (line in Coconut source)
    """
    request_ :: SClientMethod m -> MessageParams m -> Session ()
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(request(m, params).__fmap__)(const(()))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(request_)  #301 (line in Coconut source)


_VFS_CHANGES: T.Mapping[str, _coconut.typing.Callable[[T.Any, T.Any], T.Any]] = {  #308 (line in Coconut source)
    SMethod_TextDocumentDidOpen.method: openVFS,  #309 (line in Coconut source)
    SMethod_TextDocumentDidClose.method: closeVFS,  #310 (line in Coconut source)
    SMethod_TextDocumentDidChange.method: changeFromClientVFS}  #311 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #308 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #321 (line in Coconut source)
def sendNotification(  #315 (line in Coconut source)
    m: _coconut.typing.Union[Notification[_coconut_typevar_P_3], CustomMethod],  #316 (line in Coconut source)
    params:  #317 (line in Coconut source)
    _coconut_typevar_P_3) -> Session[T.Any]:  #318 (line in Coconut source)
    """
    sendNotification :: SClientMethod m -> MessageParams m -> Session ()
    """  #321 (line in Coconut source)
    _coconut_where_change_0 = _VFS_CHANGES.get(m.method)  #327 (line in Coconut source)


    return _coconut_tail_call_of((seqM))((  #322 (line in Coconut source)
        pure(())  #323 (line in Coconut source)
        if _coconut_where_change_0 is None  #324 (line in Coconut source)
        else modifyState(changingVFS(_coconut_where_change_0, params))),  #325 (line in Coconut source)
        sendMessage(TNotificationMessage(m, params)))  #326 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendNotification)  #315 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def sendResponse(answer: TResponseMessage[T.Any]) -> Session[T.Any]:  #330 (line in Coconut source)
    """
    sendResponse :: TResponseMessage m -> Session ()
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(sendMessage)(answer)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendResponse)  #330 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #337 (line in Coconut source)

@_coconut_tco  #340 (line in Coconut source)
def getResponseResult(response: TResponseMessage[_coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #337 (line in Coconut source)
    """
    getResponseResult :: TResponseMessage m -> MessageResult m
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #341 (line in Coconut source)
        lambda problem: (_coconut_raise)(UnexpectedResponseError(response.id_, problem)),  #342 (line in Coconut source)
        ident,  #343 (line in Coconut source)
        response.result)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponseResult)  #337 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #348 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #348 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def _ask(m: Request[_coconut_typevar_P_4, _coconut_typevar_R_2], params: _coconut_typevar_P_4) -> Session[_coconut_typevar_R_2]:  #348 (line in Coconut source)
    """Sends a request, and gives its result, or throws what was wrong."""  #349 (line in Coconut source)
    return _coconut_tail_call_of(request(m, params).__fmap__)(getResponseResult)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ask)  #348 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def _ask_all(m: Request[T.Any, T.Any], params: T.Any) -> Session[T.Any]:  #353 (line in Coconut source)
    """The same, with an empty list if there's no result."""  #354 (line in Coconut source)
    return _coconut_tail_call_of(_ask(m, params).__fmap__)(lambda found: ([] if found is None else found))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ask_all)  #353 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def _resolving(m: Request[T.Any, T.Any], xs: _coconut.typing.Sequence[T.Any]) -> Session[T.Any]:  #358 (line in Coconut source)
    """Asks for the rest of those things that have data to do so with."""  #359 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(lambda x: _ask(m, x) if (isinstance)(x.data, Just) else pure(x), xs)  #360 (line in Coconut source)


# Settings


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolving)  #358 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def setIgnoringLogNotifications(ignoring: bool) -> Session[Unit]:  #366 (line in Coconut source)
    """
    setIgnoringLogNotifications :: Bool -> Session ()
    """  #369 (line in Coconut source)
    return _coconut_tail_call_of(modifyState)(_coconut.operator.methodcaller("_replace", ignoringLogNotifications=ignoring))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setIgnoringLogNotifications)  #366 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def setIgnoringConfigurationRequests(ignoring: bool) -> Session[Unit]:  #373 (line in Coconut source)
    """
    setIgnoringConfigurationRequests :: Bool -> Session ()
    """  #376 (line in Coconut source)
    return _coconut_tail_call_of(modifyState)(_coconut.operator.methodcaller("_replace", ignoringConfigurationRequests=ignoring))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setIgnoringConfigurationRequests)  #373 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def setIgnoringRegistrationRequests(ignoring: bool) -> Session[Unit]:  #380 (line in Coconut source)
    """
    setIgnoringRegistrationRequests :: Bool -> Session ()
    """  #383 (line in Coconut source)
    return _coconut_tail_call_of(modifyState)(_coconut.operator.methodcaller("_replace", ignoringRegistrationRequests=ignoring))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setIgnoringRegistrationRequests)  #380 (line in Coconut source)


if TYPE_CHECKING:  #387 (line in Coconut source)
    _Config = _coconut.TypeAliasType("_Config", 'T.Mapping[str, T.Any]')  # type: _coconut.typing.TypeAlias  #387 (line in Coconut source)
else:  #387 (line in Coconut source)
    _Config = _coconut_type_alias('_Config', 'T.Mapping[str, T.Any]', _coconut.globals())  #387 (line in Coconut source)



@do  #390 (line in Coconut source)
@_coconut_lazy_annotated  #391 (line in Coconut source)
async def modifyConfig(func: _coconut.typing.Callable[[_Config], _Config]) -> Session[T.Any]:  #391 (line in Coconut source)
    """
    modifyConfig :: (Object -> Object) -> Session ()
    -- changes the settings, and tells the server about those that it registered for
    """  #395 (line in Coconut source)
    config = func(await gets(((lambda _coconut_obj: _coconut_obj.curLspConfig) if TYPE_CHECKING else _coconut.operator.attrgetter("curLspConfig"))))  #396 (line in Coconut source)
    await modifyState(_coconut.operator.methodcaller("_replace", curLspConfig=config))  #397 (line in Coconut source)
    sections = _wanted_sections(await getRegisteredCapabilities)  #398 (line in Coconut source)
    return sendNotification(  #399 (line in Coconut source)
        SMethod_WorkspaceDidChangeConfiguration,  #400 (line in Coconut source)
        DidChangeConfigurationParams(  #401 (line in Coconut source)
            toJSON(  #402 (line in Coconut source)
                frozendict(config)  #403 (line in Coconut source)
                if sections is None  #404 (line in Coconut source)
                else frozendict({k: v for k, v in config.items() if k in sections}))))  #405 (line in Coconut source)



def _wanted_sections(registered: _coconut.typing.Sequence[TRegistration]) -> _coconut.typing.Optional[_coconut.typing.Sequence[str]]:  #411 (line in Coconut source)
    _coconut_where_found_0 = [  #413 (line in Coconut source)
        [section.x,] if (isinstance)(section.x, str) else section.x  #414 (line in Coconut source)
        for r in registered  #415 (line in Coconut source)
        if r.method == SMethod_WorkspaceDidChangeConfiguration  #416 (line in Coconut source)
        for section in [r.registerOptions.__bind__(((lambda _coconut_obj: _coconut_obj.section) if TYPE_CHECKING else _coconut.operator.attrgetter("section"))),] if  #417 (line in Coconut source)
        (isinstance)(section, Just)]  #418 (line in Coconut source)


    return _coconut_where_found_0[0] if _coconut_where_found_0 else None  #412 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanted_sections)  #411 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def setConfig(config: _Config) -> Session[T.Any]:  #422 (line in Coconut source)
    """
    setConfig :: Object -> Session ()
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(modifyConfig)(const(config))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setConfig)  #422 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def modifyConfigSection(section: str, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Session[T.Any]:  #429 (line in Coconut source)
    """
    modifyConfigSection :: String -> (Value -> Value) -> Session ()
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(modifyConfig)(  #433 (line in Coconut source)
        lambda config: frozendict({**config, section: func(config[section])})  #434 (line in Coconut source)
        if section in config  #435 (line in Coconut source)
        else config)  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyConfigSection)  #429 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def setConfigSection(section: str, value: T.Any) -> Session[T.Any]:  #440 (line in Coconut source)
    """
    setConfigSection :: String -> Value -> Session ()
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(modifyConfig)(lambda config: frozendict({**config, section: value}))  #444 (line in Coconut source)


#: getRegisteredCapabilities :: Session [SomeRegistration]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setConfigSection)  #440 (line in Coconut source)


getRegisteredCapabilities: Session[_coconut.typing.Sequence[TRegistration]] = gets(  #448 (line in Coconut source)
    lambda state: [  #449 (line in Coconut source)
        r.x  #450 (line in Coconut source)
        for r in map(toSomeRegistration, state.curDynCaps.values())  #451 (line in Coconut source)
        if (isinstance)(r, Just)])  #452 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #448 (line in Coconut source)


# Documents


@_coconut_tco  #460 (line in Coconut source)
def _path(file: str) -> Session[str]:  #460 (line in Coconut source)
    return _coconut_tail_call_of(withContext)(lambda context: pure((_coconut_op_U3c_U2f_U3e)(context.rootDir, file)))  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path)  #460 (line in Coconut source)


@do  #464 (line in Coconut source)
@_coconut_lazy_annotated  #465 (line in Coconut source)
async def createDoc(  #465 (line in Coconut source)
    file: str,  #466 (line in Coconut source)
    languageId: _coconut.typing.Union[LanguageKind, str],  #467 (line in Coconut source)
    contents: str  #468 (line in Coconut source)
    ) -> Session[TextDocumentIdentifier]:  #469 (line in Coconut source)
    """
    createDoc :: FilePath -> LanguageKind -> Text -> Session TextDocumentIdentifier
    -- opens a document that isn't a file yet, and tells the server if it
    --  watches for such files
    """  #474 (line in Coconut source)
    path = await _path(file)  #475 (line in Coconut source)
    caps: ClientCapabilities = await withContext(  #476 (line in Coconut source)
        lambda context: pure(context.sessionCapabilities))  #477 (line in Coconut source)
    watching = (  #479 (line in Coconut source)
        caps.workspace.__bind__(((lambda _coconut_obj: _coconut_obj.didChangeWatchedFiles) if TYPE_CHECKING else _coconut.operator.attrgetter("didChangeWatchedFiles"))).__bind__(((lambda _coconut_obj: _coconut_obj.dynamicRegistration) if TYPE_CHECKING else _coconut.operator.attrgetter("dynamicRegistration")))  #480 (line in Coconut source)
        == Just(True))  #481 (line in Coconut source)
    registered = await getRegisteredCapabilities  #483 (line in Coconut source)
    if watching and any((_watches(file, path, r) for r in registered)):  #484 (line in Coconut source)
        await sendNotification(  #485 (line in Coconut source)
            SMethod_WorkspaceDidChangeWatchedFiles,  #486 (line in Coconut source)
            DidChangeWatchedFilesParams(  #487 (line in Coconut source)
                [FileEvent(filePathToUri(path), FileChangeType.Created),]))  #488 (line in Coconut source)
    return _open_with(file, languageId, contents)  #491 (line in Coconut source)



@_coconut_tco  #494 (line in Coconut source)
def _watches(file: str, path: str, r: TRegistration) -> bool:  #494 (line in Coconut source)
    if TYPE_CHECKING:  #495 (line in Coconut source)
        return r.method == SMethod_WorkspaceDidChangeWatchedFiles and any(  #495 (line in Coconut source)
            (_glob_match(pattern, path if isAbsolute(pattern) else file)  #496 (line in Coconut source)
            for watcher in maybe((), ((lambda _coconut_obj: _coconut_obj.watchers) if TYPE_CHECKING else _coconut.operator.attrgetter("watchers")), r.registerOptions)  #497 (line in Coconut source)
            for pattern in [watcher.globPattern,] if  #498 (line in Coconut source)
            (isinstance)(pattern, str)  #499 (line in Coconut source)
            if int(fromMaybe(WatchKind.Create, watcher.kind)) & WatchKind.Create))  #500 (line in Coconut source)
    else:  #495 (line in Coconut source)
        _coconut_tail_operand_0 = r.method == SMethod_WorkspaceDidChangeWatchedFiles  #495 (line in Coconut source)
        if not _coconut_tail_operand_0:  #495 (line in Coconut source)
            return _coconut_tail_operand_0  #495 (line in Coconut source)
        return _coconut_tail_call_of(any)(  #495 (line in Coconut source)
            (_glob_match(pattern, path if isAbsolute(pattern) else file)  #496 (line in Coconut source)
            for watcher in maybe((), ((lambda _coconut_obj: _coconut_obj.watchers) if TYPE_CHECKING else _coconut.operator.attrgetter("watchers")), r.registerOptions)  #497 (line in Coconut source)
            for pattern in [watcher.globPattern,] if  #498 (line in Coconut source)
            (isinstance)(pattern, str)  #499 (line in Coconut source)
            if int(fromMaybe(WatchKind.Create, watcher.kind)) & WatchKind.Create))  #500 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_watches)  #494 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def openDoc(  #504 (line in Coconut source)
    file: str,  #505 (line in Coconut source)
    languageId: _coconut.typing.Union[LanguageKind, str]  #506 (line in Coconut source)
    ) -> Session[TextDocumentIdentifier]:  #507 (line in Coconut source)
    """
    openDoc :: FilePath -> LanguageKind -> Session TextDocumentIdentifier
    -- opens a file in the session's directory
    """  #511 (line in Coconut source)
    return _coconut_tail_call_of(_path(file).__bind__)(  #512 (line in Coconut source)
        lambda path: liftSession(IO(lambda: _read_text(path))).__bind__(  #513 (line in Coconut source)
            _coconut_partial(_open_with, file, languageId)))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openDoc)  #504 (line in Coconut source)


def _read_text(path: str) -> str:  #519 (line in Coconut source)
    with open(path, encoding="utf-8", newline="") as file:  #520 (line in Coconut source)
        return file.read()  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_text)  #519 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def _open_with(  #524 (line in Coconut source)
    file: str,  #525 (line in Coconut source)
    languageId: _coconut.typing.Union[LanguageKind, str],  #526 (line in Coconut source)
    contents: str  #527 (line in Coconut source)
    ) -> Session[TextDocumentIdentifier]:  #528 (line in Coconut source)
    return _coconut_tail_call_of(getDocUri(file).__bind__)(  #529 (line in Coconut source)
        lambda uri: sendNotification(  #530 (line in Coconut source)
            SMethod_TextDocumentDidOpen,  #531 (line in Coconut source)
            DidOpenTextDocumentParams(TextDocumentItem(uri, languageId, 0, contents))  #532 (line in Coconut source)
        ).__fmap__(const(TextDocumentIdentifier(uri))))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_with)  #524 (line in Coconut source)


@_coconut_tco  #537 (line in Coconut source)
def closeDoc(doc: TextDocumentIdentifier) -> Session[T.Any]:  #537 (line in Coconut source)
    """
    closeDoc :: TextDocumentIdentifier -> Session ()
    """  #540 (line in Coconut source)
    return _coconut_tail_call_of(sendNotification)(  #541 (line in Coconut source)
        SMethod_TextDocumentDidClose,  #542 (line in Coconut source)
        DidCloseTextDocumentParams(TextDocumentIdentifier(doc.uri)))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeDoc)  #537 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def changeDoc(  #547 (line in Coconut source)
    doc: TextDocumentIdentifier,  #548 (line in Coconut source)
    changes: _coconut.typing.Sequence[TextDocumentContentChangeEvent]  #549 (line in Coconut source)
    ) -> Session[T.Any]:  #550 (line in Coconut source)
    """
    changeDoc :: TextDocumentIdentifier -> [TextDocumentContentChangeEvent] -> Session ()
    """  #553 (line in Coconut source)
    return _coconut_tail_call_of(getVersionedDoc(doc).__bind__)(  #554 (line in Coconut source)
        lambda known: sendNotification(  #555 (line in Coconut source)
            SMethod_TextDocumentDidChange,  #556 (line in Coconut source)
            DidChangeTextDocumentParams(  #557 (line in Coconut source)
                known._replace(version=known.version + 1), changes)))  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changeDoc)  #547 (line in Coconut source)


@_coconut_tco  #564 (line in Coconut source)
def getDocUri(file: str) -> Session[Uri]:  #564 (line in Coconut source)
    """
    getDocUri :: FilePath -> Session Uri
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of(_path(file).__fmap__)(filePathToUri)  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDocUri)  #564 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def _open_file(doc: TextDocumentIdentifier) -> Session[_coconut.typing.Optional[VirtualFile]]:  #571 (line in Coconut source)
    return _coconut_tail_call_of(gets(lambda state: state.vfs.vfsMap.get(toNormalizedUri(doc.uri))).__fmap__)(  #572 (line in Coconut source)
        lambda file: file if (isinstance)(file, VirtualFile) else None)  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_file)  #571 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def getVersionedDoc(  #577 (line in Coconut source)
    doc: TextDocumentIdentifier  #578 (line in Coconut source)
    ) -> Session[VersionedTextDocumentIdentifier]:  #579 (line in Coconut source)
    """
    getVersionedDoc :: TextDocumentIdentifier -> Session VersionedTextDocumentIdentifier
    """  #582 (line in Coconut source)
    return _coconut_tail_call_of(_open_file(doc).__fmap__)(  #583 (line in Coconut source)
        lambda file: VersionedTextDocumentIdentifier(  #584 (line in Coconut source)
            doc.uri, 0 if file is None else file.lsp_version))  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getVersionedDoc)  #577 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def documentContents(doc: TextDocumentIdentifier) -> Session[str]:  #590 (line in Coconut source)
    """
    documentContents :: TextDocumentIdentifier -> Session Text
    """  #593 (line in Coconut source)
    return _coconut_tail_call_of(_open_file(doc).__fmap__)(  #594 (line in Coconut source)
        lambda file: error(f"documentContents: {doc.uri.getUri} isn't open")  #595 (line in Coconut source)
        if file is None  #596 (line in Coconut source)
        else file.file_text)  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(documentContents)  #590 (line in Coconut source)


@_coconut_tco  #601 (line in Coconut source)
def getDocumentEdit(doc: TextDocumentIdentifier) -> Session[str]:  #601 (line in Coconut source)
    """
    getDocumentEdit :: TextDocumentIdentifier -> Session Text
    -- what a document is after the next message, in which the server changes it
    """  #605 (line in Coconut source)
    return _coconut_tail_call_of(message(SMethod_WorkspaceApplyEdit).__bind__)(  #606 (line in Coconut source)
        lambda found: documentContents(doc)  #607 (line in Coconut source)
        if doc.uri in (fmap)(  #608 (line in Coconut source)
            documentChangeUri,  #609 (line in Coconut source)
        fromMaybe((), found.params.edit.documentChanges))  #608 (line in Coconut source)
        or doc.uri in fromMaybe(_coconut_frozendict(), found.params.edit.changes)  #611 (line in Coconut source)
        else liftSession(throwIO(IncorrectApplyEditRequest(str(found)))))  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDocumentEdit)  #601 (line in Coconut source)


@_coconut_tco  #616 (line in Coconut source)
def _edit_by_hand(edit: WorkspaceEdit) -> Session[T.Any]:  #616 (line in Coconut source)
    """Makes changes as if the server had asked for them."""  #617 (line in Coconut source)
    return _coconut_tail_call_of(withContext)(_coconut_complex_partial(applyWorkspaceEdit, {1: ApplyWorkspaceEditParams(edit)}, 2, ()))  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edit_by_hand)  #616 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def _edit_document(doc: TextDocumentIdentifier, edits: _coconut.typing.Sequence[TextEdit]) -> Session[T.Any]:  #621 (line in Coconut source)
    return _coconut_tail_call_of(_edit_by_hand)(WorkspaceEdit(changes=Just(frozendict({doc.uri: edits}))))  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edit_document)  #621 (line in Coconut source)


@do  #625 (line in Coconut source)
@_coconut_lazy_annotated  #626 (line in Coconut source)
async def applyEdit(  #626 (line in Coconut source)
    doc: TextDocumentIdentifier,  #627 (line in Coconut source)
    edit: TextEdit  #628 (line in Coconut source)
    ) -> Session[VersionedTextDocumentIdentifier]:  #629 (line in Coconut source)
    """
    applyEdit :: TextDocumentIdentifier -> TextEdit -> Session VersionedTextDocumentIdentifier
    -- changes a document, and gives its new version
    """  #633 (line in Coconut source)
    known = await getVersionedDoc(doc)  #634 (line in Coconut source)
    caps: ClientCapabilities = await withContext(  #635 (line in Coconut source)
        lambda context: pure(context.sessionCapabilities))  #636 (line in Coconut source)
    if caps.workspace.__bind__(((lambda _coconut_obj: _coconut_obj.workspaceEdit) if TYPE_CHECKING else _coconut.operator.attrgetter("workspaceEdit"))).__bind__(((lambda _coconut_obj: _coconut_obj.documentChanges) if TYPE_CHECKING else _coconut.operator.attrgetter("documentChanges"))) == Just(True):  #638 (line in Coconut source)
        await _edit_by_hand(  #639 (line in Coconut source)
            WorkspaceEdit(  #640 (line in Coconut source)
                documentChanges=Just([  #641 (line in Coconut source)
                        TextDocumentEdit(  #643 (line in Coconut source)
                            OptionalVersionedTextDocumentIdentifier(*known), [edit,]),])))  #644 (line in Coconut source)
    else:  #650 (line in Coconut source)
        await _edit_document(doc, [edit,])  #651 (line in Coconut source)
    return getVersionedDoc(doc)  #652 (line in Coconut source)



@_coconut_tco  #655 (line in Coconut source)
def formatDoc(  #655 (line in Coconut source)
    doc: TextDocumentIdentifier,  #656 (line in Coconut source)
    options: FormattingOptions  #657 (line in Coconut source)
    ) -> Session[T.Any]:  #658 (line in Coconut source)
    """
    formatDoc :: TextDocumentIdentifier -> FormattingOptions -> Session ()
    """  #661 (line in Coconut source)
    return _coconut_tail_call_of(_ask_all(  #662 (line in Coconut source)
        SMethod_TextDocumentFormatting, DocumentFormattingParams(doc, options)  #663 (line in Coconut source)
        ).__bind__)(_coconut_partial(_edit_document, doc))  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatDoc)  #655 (line in Coconut source)


@_coconut_tco  #667 (line in Coconut source)
def formatRange(  #667 (line in Coconut source)
    doc: TextDocumentIdentifier,  #668 (line in Coconut source)
    options: FormattingOptions,  #669 (line in Coconut source)
    within: Range  #670 (line in Coconut source)
    ) -> Session[T.Any]:  #671 (line in Coconut source)
    """
    formatRange :: TextDocumentIdentifier -> FormattingOptions -> Range -> Session ()
    """  #674 (line in Coconut source)
    return _coconut_tail_call_of(_ask_all(  #675 (line in Coconut source)
        SMethod_TextDocumentRangeFormatting,  #676 (line in Coconut source)
        DocumentRangeFormattingParams(doc, within, options)  #677 (line in Coconut source)
        ).__bind__)(_coconut_partial(_edit_document, doc))  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatRange)  #667 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def rename(doc: TextDocumentIdentifier, p: Position, newName: str) -> Session[T.Any]:  #681 (line in Coconut source)
    """
    rename :: TextDocumentIdentifier -> Position -> String -> Session ()
    """  #684 (line in Coconut source)
    return _coconut_tail_call_of(_ask(SMethod_TextDocumentRename, RenameParams(doc, p, newName)).__bind__)(  #685 (line in Coconut source)
        lambda edit: pure(()) if edit is None else _edit_by_hand(edit))  #686 (line in Coconut source)


# Diagnostics


#: waitForDiagnostics :: Session [Diagnostic]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(rename)  #681 (line in Coconut source)


waitForDiagnostics: Session[_coconut.typing.Sequence[Diagnostic]] = skipManyTill(  #694 (line in Coconut source)
    anyMessage, message(SMethod_TextDocumentPublishDiagnostics)  #695 (line in Coconut source)
    ).__fmap__(((lambda _coconut_obj: _coconut_obj.params.diagnostics) if TYPE_CHECKING else _coconut.operator.attrgetter("params.diagnostics")))  #696 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #694 (line in Coconut source)


@_coconut_tco  #699 (line in Coconut source)
def waitForDiagnosticsSource(source: str) -> Session[_coconut.typing.Sequence[Diagnostic]]:  #699 (line in Coconut source)
    """
    waitForDiagnosticsSource :: String -> Session [Diagnostic]
    -- waits for some that are from a source, and leaves out the others
    """  #703 (line in Coconut source)
    return _coconut_tail_call_of(waitForDiagnostics.__fmap__(  #704 (line in Coconut source)
        lambda found: [d for d in found if d.source == Just(source)]  #705 (line in Coconut source)
        ).__bind__)(lambda found: pure(found) if found else waitForDiagnosticsSource(source))  #706 (line in Coconut source)


#: noDiagnostics :: Session ()
#: -- the next message has to say that there aren't any (anymore)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitForDiagnosticsSource)  #699 (line in Coconut source)


noDiagnostics: Session[T.Any] = message(  #711 (line in Coconut source)
    SMethod_TextDocumentPublishDiagnostics  #712 (line in Coconut source)
    ).__bind__(  #713 (line in Coconut source)
    lambda found: liftSession(  #714 (line in Coconut source)
        throwIO(UnexpectedDiagnostics()) if found.params.diagnostics else pure(())))  #715 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #711 (line in Coconut source)


@_coconut_tco  #720 (line in Coconut source)
def getCurrentDiagnostics(doc: TextDocumentIdentifier) -> Session[_coconut.typing.Sequence[Diagnostic]]:  #720 (line in Coconut source)
    """
    getCurrentDiagnostics :: TextDocumentIdentifier -> Session [Diagnostic]
    """  #723 (line in Coconut source)
    return _coconut_tail_call_of(gets)(lambda state: state.curDiagnostics.get(toNormalizedUri(doc.uri), ()))  #724 (line in Coconut source)


#: getIncompleteProgressSessions :: Session (Set ProgressToken)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCurrentDiagnostics)  #720 (line in Coconut source)


getIncompleteProgressSessions: Session[T.FrozenSet[ProgressToken]] = gets(  #728 (line in Coconut source)
    ((lambda _coconut_obj: _coconut_obj.curProgressSessions) if TYPE_CHECKING else _coconut.operator.attrgetter("curProgressSessions")))  #729 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #728 (line in Coconut source)

# Code actions


@_coconut_tco  #735 (line in Coconut source)
def _code_actions(  #735 (line in Coconut source)
    doc: TextDocumentIdentifier,  #736 (line in Coconut source)
    within: Range,  #737 (line in Coconut source)
    diagnostics: _coconut.typing.Sequence[Diagnostic]  #738 (line in Coconut source)
    ) -> Session[_coconut.typing.Sequence[(_coconut.Union[Command, CodeAction])]]:  #739 (line in Coconut source)
    return _coconut_tail_call_of(_ask_all)(  #740 (line in Coconut source)
        SMethod_TextDocumentCodeAction,  #741 (line in Coconut source)
        CodeActionParams(doc, within, CodeActionContext(diagnostics)))  #742 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_code_actions)  #735 (line in Coconut source)


@_coconut_tco  #746 (line in Coconut source)
def getCodeActions(  #746 (line in Coconut source)
    doc: TextDocumentIdentifier,  #747 (line in Coconut source)
    within: Range  #748 (line in Coconut source)
    ) -> Session[_coconut.typing.Sequence[(_coconut.Union[Command, CodeAction])]]:  #749 (line in Coconut source)
    """
    getCodeActions :: TextDocumentIdentifier -> Range -> Session [Command |? CodeAction]
    -- what can be done about a range, and the problems that are there
    """  #753 (line in Coconut source)
    return _coconut_tail_call_of(getCurrentDiagnostics(doc).__bind__)(  #754 (line in Coconut source)
        lambda found: _code_actions(  #755 (line in Coconut source)
            doc,  #756 (line in Coconut source)
            within, [  #757 (line in Coconut source)
                d  #759 (line in Coconut source)
                for d in found  #760 (line in Coconut source)
                if d.range_.start <= within.start <= d.range_.end  #761 (line in Coconut source)
                or d.range_.start <= within.end <= d.range_.end]))  #762 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCodeActions)  #746 (line in Coconut source)


@_coconut_tco  #768 (line in Coconut source)
def getAndResolveCodeActions(  #768 (line in Coconut source)
    doc: TextDocumentIdentifier,  #769 (line in Coconut source)
    within: Range  #770 (line in Coconut source)
    ) -> Session[_coconut.typing.Sequence[(_coconut.Union[Command, CodeAction])]]:  #771 (line in Coconut source)
    """
    getAndResolveCodeActions :: TextDocumentIdentifier -> Range -> Session [Command |? CodeAction]
    """  #774 (line in Coconut source)
    return _coconut_tail_call_of(getCodeActions(doc, within).__bind__)(  #775 (line in Coconut source)
        lambda found: traverse(  #776 (line in Coconut source)
            lambda action: resolveCodeAction(action)  #777 (line in Coconut source)
            if (isinstance)(action, CodeAction) and (isinstance)(action.data, Just)  #778 (line in Coconut source)
            else pure(action),  #779 (line in Coconut source)
            found))  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAndResolveCodeActions)  #768 (line in Coconut source)


@_coconut_tco  #785 (line in Coconut source)
def getAllCodeActions(  #785 (line in Coconut source)
    doc: TextDocumentIdentifier  #786 (line in Coconut source)
    ) -> Session[_coconut.typing.Sequence[(_coconut.Union[Command, CodeAction])]]:  #787 (line in Coconut source)
    """
    getAllCodeActions :: TextDocumentIdentifier -> Session [Command |? CodeAction]
    -- what can be done about each problem
    """  #791 (line in Coconut source)
    return _coconut_tail_call_of(getCurrentDiagnostics(doc).__bind__(  #792 (line in Coconut source)
        lambda found: traverse(lambda d: _code_actions(doc, d.range_, found), found)  #793 (line in Coconut source)
        ).__fmap__)(_coconut_base_compose(flatten, (list, 0, False)))  #794 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAllCodeActions)  #785 (line in Coconut source)


@_coconut_tco  #797 (line in Coconut source)
def resolveCodeAction(action: CodeAction) -> Session[CodeAction]:  #797 (line in Coconut source)
    """
    resolveCodeAction :: CodeAction -> Session CodeAction
    """  #800 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(SMethod_CodeActionResolve, action)  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveCodeAction)  #797 (line in Coconut source)


@_coconut_tco  #804 (line in Coconut source)
def executeCommand(command: Command) -> Session[T.Any]:  #804 (line in Coconut source)
    """
    executeCommand :: Command -> Session ()
    """  #807 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest(  #808 (line in Coconut source)
        SMethod_WorkspaceExecuteCommand,  #809 (line in Coconut source)
        ExecuteCommandParams(command.command, arguments=command.arguments)  #810 (line in Coconut source)
        ).__fmap__)(const(()))  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(executeCommand)  #804 (line in Coconut source)


@_coconut_tco  #814 (line in Coconut source)
def executeCodeAction(action: CodeAction) -> Session[T.Any]:  #814 (line in Coconut source)
    """
    executeCodeAction :: CodeAction -> Session ()
    -- makes its changes, and then has the server execute its command
    """  #818 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(maybe(pure(()), _edit_by_hand, action.edit), maybe(  #819 (line in Coconut source)
        Session.__pure__(()), executeCommand, action.command))  #820 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(executeCodeAction)  #814 (line in Coconut source)


@_coconut_tco  #824 (line in Coconut source)
def resolveAndExecuteCodeAction(action: CodeAction) -> Session[T.Any]:  #824 (line in Coconut source)
    """
    resolveAndExecuteCodeAction :: CodeAction -> Session ()
    """  #827 (line in Coconut source)
    if (isinstance)(action.data, Just):  #830 (line in Coconut source)
        return _coconut_tail_call_of(resolveCodeAction(action).__bind__)(executeCodeAction)  #829 (line in Coconut source)
    return _coconut_tail_call_of(executeCodeAction)(action)  #830 (line in Coconut source)


# Asking about places


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveAndExecuteCodeAction)  #824 (line in Coconut source)


@_coconut_tco  #838 (line in Coconut source)
def getCompletions(  #838 (line in Coconut source)
    doc: TextDocumentIdentifier,  #839 (line in Coconut source)
    p: Position  #840 (line in Coconut source)
    ) -> Session[_coconut.typing.Sequence[CompletionItem]]:  #841 (line in Coconut source)
    """
    getCompletions :: TextDocumentIdentifier -> Position -> Session [CompletionItem]
    """  #844 (line in Coconut source)
    return _coconut_tail_call_of(_ask_all(SMethod_TextDocumentCompletion, CompletionParams(doc, p)).__fmap__)(  #845 (line in Coconut source)
        lambda found: found.items if (isinstance)(found, CompletionList) else found)  #846 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCompletions)  #838 (line in Coconut source)


@_coconut_tco  #850 (line in Coconut source)
def getAndResolveCompletions(  #850 (line in Coconut source)
    doc: TextDocumentIdentifier,  #851 (line in Coconut source)
    p: Position  #852 (line in Coconut source)
    ) -> Session[_coconut.typing.Sequence[CompletionItem]]:  #853 (line in Coconut source)
    """
    getAndResolveCompletions :: TextDocumentIdentifier -> Position -> Session [CompletionItem]
    """  #856 (line in Coconut source)
    return _coconut_tail_call_of(getCompletions(doc, p).__bind__)(_coconut_partial(_resolving, SMethod_CompletionItemResolve))  #857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAndResolveCompletions)  #850 (line in Coconut source)


@_coconut_tco  #860 (line in Coconut source)
def resolveCompletion(item: CompletionItem) -> Session[CompletionItem]:  #860 (line in Coconut source)
    """
    resolveCompletion :: CompletionItem -> Session CompletionItem
    """  #863 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(SMethod_CompletionItemResolve, item)  #864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveCompletion)  #860 (line in Coconut source)


@_coconut_tco  #867 (line in Coconut source)
def getReferences(  #867 (line in Coconut source)
    doc: TextDocumentIdentifier,  #868 (line in Coconut source)
    p: Position,  #869 (line in Coconut source)
    withDeclaration: bool  #870 (line in Coconut source)
    ) -> Session[_coconut.typing.Sequence[Location]]:  #871 (line in Coconut source)
    """
    getReferences :: TextDocumentIdentifier -> Position -> Bool -> Session [Location]
    """  #874 (line in Coconut source)
    return _coconut_tail_call_of(_ask_all)(  #875 (line in Coconut source)
        SMethod_TextDocumentReferences,  #876 (line in Coconut source)
        ReferenceParams(doc, p, ReferenceContext(withDeclaration)))  #877 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getReferences)  #867 (line in Coconut source)


@_coconut_tco  #881 (line in Coconut source)
def getDeclarations(  #881 (line in Coconut source)
    doc: TextDocumentIdentifier,  #882 (line in Coconut source)
    p: Position  #883 (line in Coconut source)
    ) -> Session[_coconut.Union[Declaration, _coconut.typing.Sequence[DeclarationLink], None]]:  #884 (line in Coconut source)
    """
    getDeclarations :: TextDocumentIdentifier -> Position -> Session (Declaration |? [DeclarationLink] |? Null)
    """  #887 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(SMethod_TextDocumentDeclaration, DeclarationParams(doc, p))  #888 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDeclarations)  #881 (line in Coconut source)


@_coconut_tco  #891 (line in Coconut source)
def getDefinitions(  #891 (line in Coconut source)
    doc: TextDocumentIdentifier,  #892 (line in Coconut source)
    p: Position  #893 (line in Coconut source)
    ) -> Session[_coconut.Union[Definition, _coconut.typing.Sequence[DefinitionLink], None]]:  #894 (line in Coconut source)
    """
    getDefinitions :: TextDocumentIdentifier -> Position -> Session (Definition |? [DefinitionLink] |? Null)
    """  #897 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(SMethod_TextDocumentDefinition, DefinitionParams(doc, p))  #898 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDefinitions)  #891 (line in Coconut source)


@_coconut_tco  #901 (line in Coconut source)
def getTypeDefinitions(  #901 (line in Coconut source)
    doc: TextDocumentIdentifier,  #902 (line in Coconut source)
    p: Position  #903 (line in Coconut source)
    ) -> Session[_coconut.Union[Definition, _coconut.typing.Sequence[DefinitionLink], None]]:  #904 (line in Coconut source)
    """
    getTypeDefinitions :: TextDocumentIdentifier -> Position -> Session (Definition |? [DefinitionLink] |? Null)
    """  #907 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(SMethod_TextDocumentTypeDefinition, TypeDefinitionParams(doc, p))  #908 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTypeDefinitions)  #901 (line in Coconut source)


@_coconut_tco  #911 (line in Coconut source)
def getImplementations(  #911 (line in Coconut source)
    doc: TextDocumentIdentifier,  #912 (line in Coconut source)
    p: Position  #913 (line in Coconut source)
    ) -> Session[_coconut.Union[Definition, _coconut.typing.Sequence[DefinitionLink], None]]:  #914 (line in Coconut source)
    """
    getImplementations :: TextDocumentIdentifier -> Position -> Session (Definition |? [DefinitionLink] |? Null)
    """  #917 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(SMethod_TextDocumentImplementation, ImplementationParams(doc, p))  #918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getImplementations)  #911 (line in Coconut source)


@_coconut_tco  #921 (line in Coconut source)
def getHover(doc: TextDocumentIdentifier, p: Position) -> Session[_coconut.typing.Optional[Hover]]:  #921 (line in Coconut source)
    """
    getHover :: TextDocumentIdentifier -> Position -> Session (Maybe Hover)
    """  #924 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(SMethod_TextDocumentHover, HoverParams(doc, p))  #925 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getHover)  #921 (line in Coconut source)


@_coconut_tco  #928 (line in Coconut source)
def getSignatureHelp(  #928 (line in Coconut source)
    doc: TextDocumentIdentifier,  #929 (line in Coconut source)
    p: Position,  #930 (line in Coconut source)
    context: Maybe[SignatureHelpContext]=nothing  #931 (line in Coconut source)
    ) -> Session[_coconut.typing.Optional[SignatureHelp]]:  #932 (line in Coconut source)
    """
    getSignatureHelp :: TextDocumentIdentifier -> Position -> Maybe SignatureHelpContext -> Session (Maybe SignatureHelp)
    """  #935 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(  #936 (line in Coconut source)
        SMethod_TextDocumentSignatureHelp,  #937 (line in Coconut source)
        SignatureHelpParams(doc, p, context=context))  #938 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSignatureHelp)  #928 (line in Coconut source)


@_coconut_tco  #942 (line in Coconut source)
def getHighlights(  #942 (line in Coconut source)
    doc: TextDocumentIdentifier,  #943 (line in Coconut source)
    p: Position  #944 (line in Coconut source)
    ) -> Session[_coconut.typing.Sequence[DocumentHighlight]]:  #945 (line in Coconut source)
    """
    getHighlights :: TextDocumentIdentifier -> Position -> Session [DocumentHighlight]
    """  #948 (line in Coconut source)
    return _coconut_tail_call_of(_ask_all)(  #949 (line in Coconut source)
        SMethod_TextDocumentDocumentHighlight, DocumentHighlightParams(doc, p))  #950 (line in Coconut source)


# Asking about documents


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getHighlights)  #942 (line in Coconut source)


@_coconut_tco  #957 (line in Coconut source)
def getDocumentSymbols(  #957 (line in Coconut source)
    doc: TextDocumentIdentifier  #958 (line in Coconut source)
    ) -> Session[Either[_coconut.typing.Sequence[SymbolInformation], _coconut.typing.Sequence[DocumentSymbol]]]:  #959 (line in Coconut source)
    """
    getDocumentSymbols :: TextDocumentIdentifier -> Session (Either [SymbolInformation] [DocumentSymbol])
    """  #962 (line in Coconut source)
    return _coconut_tail_call_of(_ask_all(  #963 (line in Coconut source)
        SMethod_TextDocumentDocumentSymbol, DocumentSymbolParams(doc)  #964 (line in Coconut source)
        ).__fmap__)(  #965 (line in Coconut source)
        lambda found: Left(found)  #966 (line in Coconut source)
        if found and (isinstance)(found[0], SymbolInformation)  #967 (line in Coconut source)
        else Right(found))  #968 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDocumentSymbols)  #957 (line in Coconut source)


@_coconut_tco  #972 (line in Coconut source)
def getCodeLenses(doc: TextDocumentIdentifier) -> Session[_coconut.typing.Sequence[CodeLens]]:  #972 (line in Coconut source)
    """
    getCodeLenses :: TextDocumentIdentifier -> Session [CodeLens]
    """  #975 (line in Coconut source)
    return _coconut_tail_call_of(_ask_all)(SMethod_TextDocumentCodeLens, CodeLensParams(doc))  #976 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCodeLenses)  #972 (line in Coconut source)


@_coconut_tco  #979 (line in Coconut source)
def getAndResolveCodeLenses(doc: TextDocumentIdentifier) -> Session[_coconut.typing.Sequence[CodeLens]]:  #979 (line in Coconut source)
    """
    getAndResolveCodeLenses :: TextDocumentIdentifier -> Session [CodeLens]
    """  #982 (line in Coconut source)
    return _coconut_tail_call_of(getCodeLenses(doc).__bind__)(_coconut_partial(_resolving, SMethod_CodeLensResolve))  #983 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAndResolveCodeLenses)  #979 (line in Coconut source)


@_coconut_tco  #986 (line in Coconut source)
def resolveCodeLens(codeLens: CodeLens) -> Session[CodeLens]:  #986 (line in Coconut source)
    """
    resolveCodeLens :: CodeLens -> Session CodeLens
    """  #989 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(SMethod_CodeLensResolve, codeLens)  #990 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveCodeLens)  #986 (line in Coconut source)


@_coconut_tco  #993 (line in Coconut source)
def getInlayHints(doc: TextDocumentIdentifier, within: Range) -> Session[_coconut.typing.Sequence[InlayHint]]:  #993 (line in Coconut source)
    """
    getInlayHints :: TextDocumentIdentifier -> Range -> Session [InlayHint]
    """  #996 (line in Coconut source)
    return _coconut_tail_call_of(_ask_all)(SMethod_TextDocumentInlayHint, InlayHintParams(doc, within))  #997 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getInlayHints)  #993 (line in Coconut source)


@_coconut_tco  #1000 (line in Coconut source)
def getAndResolveInlayHints(  #1000 (line in Coconut source)
    doc: TextDocumentIdentifier,  #1001 (line in Coconut source)
    within: Range  #1002 (line in Coconut source)
    ) -> Session[_coconut.typing.Sequence[InlayHint]]:  #1003 (line in Coconut source)
    """
    getAndResolveInlayHints :: TextDocumentIdentifier -> Range -> Session [InlayHint]
    """  #1006 (line in Coconut source)
    return _coconut_tail_call_of(getInlayHints(doc, within).__bind__)(_coconut_partial(_resolving, SMethod_InlayHintResolve))  #1007 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAndResolveInlayHints)  #1000 (line in Coconut source)


@_coconut_tco  #1010 (line in Coconut source)
def resolveInlayHint(hint: InlayHint) -> Session[InlayHint]:  #1010 (line in Coconut source)
    """
    resolveInlayHint :: InlayHint -> Session InlayHint
    """  #1013 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(SMethod_InlayHintResolve, hint)  #1014 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveInlayHint)  #1010 (line in Coconut source)


@_coconut_tco  #1017 (line in Coconut source)
def prepareCallHierarchy(  #1017 (line in Coconut source)
    params: CallHierarchyPrepareParams  #1018 (line in Coconut source)
    ) -> Session[_coconut.typing.Sequence[CallHierarchyItem]]:  #1019 (line in Coconut source)
    """
    prepareCallHierarchy :: CallHierarchyPrepareParams -> Session [CallHierarchyItem]
    """  #1022 (line in Coconut source)
    return _coconut_tail_call_of(_ask_all)(SMethod_TextDocumentPrepareCallHierarchy, params)  #1023 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepareCallHierarchy)  #1017 (line in Coconut source)


@_coconut_tco  #1026 (line in Coconut source)
def incomingCalls(  #1026 (line in Coconut source)
    params: CallHierarchyIncomingCallsParams  #1027 (line in Coconut source)
    ) -> Session[_coconut.typing.Sequence[CallHierarchyIncomingCall]]:  #1028 (line in Coconut source)
    """
    incomingCalls :: CallHierarchyIncomingCallsParams -> Session [CallHierarchyIncomingCall]
    """  #1031 (line in Coconut source)
    return _coconut_tail_call_of(_ask_all)(SMethod_CallHierarchyIncomingCalls, params)  #1032 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incomingCalls)  #1026 (line in Coconut source)


@_coconut_tco  #1035 (line in Coconut source)
def outgoingCalls(  #1035 (line in Coconut source)
    params: CallHierarchyOutgoingCallsParams  #1036 (line in Coconut source)
    ) -> Session[_coconut.typing.Sequence[CallHierarchyOutgoingCall]]:  #1037 (line in Coconut source)
    """
    outgoingCalls :: CallHierarchyOutgoingCallsParams -> Session [CallHierarchyOutgoingCall]
    """  #1040 (line in Coconut source)
    return _coconut_tail_call_of(_ask_all)(SMethod_CallHierarchyOutgoingCalls, params)  #1041 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outgoingCalls)  #1035 (line in Coconut source)


@_coconut_tco  #1044 (line in Coconut source)
def getSemanticTokens(doc: TextDocumentIdentifier) -> Session[_coconut.typing.Optional[SemanticTokens]]:  #1044 (line in Coconut source)
    """
    getSemanticTokens :: TextDocumentIdentifier -> Session (SemanticTokens |? Null)
    """  #1047 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(SMethod_TextDocumentSemanticTokensFull, SemanticTokensParams(doc))  #1048 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSemanticTokens)  #1044 (line in Coconut source)


@_coconut_tco  #1051 (line in Coconut source)
def getWorkspaceSymbols(  #1051 (line in Coconut source)
    query: str  #1052 (line in Coconut source)
    ) -> Session[_coconut.Union[_coconut.typing.Sequence[SymbolInformation], _coconut.typing.Sequence[WorkspaceSymbol], None]]:  #1053 (line in Coconut source)
    """
    getWorkspaceSymbols :: Text -> Session ([SymbolInformation] |? ([WorkspaceSymbol] |? Null))
    """  #1056 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(SMethod_WorkspaceSymbol, WorkspaceSymbolParams(query))  #1057 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getWorkspaceSymbols)  #1051 (line in Coconut source)


@_coconut_tco  #1060 (line in Coconut source)
def resolveWorkspaceSymbols(symbol: WorkspaceSymbol) -> Session[WorkspaceSymbol]:  #1060 (line in Coconut source)
    """
    resolveWorkspaceSymbols :: WorkspaceSymbol -> Session WorkspaceSymbol
    """  #1063 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(SMethod_WorkspaceSymbolResolve, symbol)  #1064 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveWorkspaceSymbols)  #1060 (line in Coconut source)


__all__ = [  #1067 (line in Coconut source)
    "anyMessage",  #1068 (line in Coconut source)
    "anyNotification",  #1069 (line in Coconut source)
    "anyRequest",  #1070 (line in Coconut source)
    "anyResponse",  #1071 (line in Coconut source)
    "anySessionException",  #1072 (line in Coconut source)
    "applyEdit",  #1073 (line in Coconut source)
    "between",  #1074 (line in Coconut source)
    "changeDoc",  #1075 (line in Coconut source)
    "choice",  #1076 (line in Coconut source)
    "closeDoc",  #1077 (line in Coconut source)
    "configurationRequest",  #1078 (line in Coconut source)
    "count",  #1079 (line in Coconut source)
    "count_",  #1080 (line in Coconut source)
    "createDoc",  #1081 (line in Coconut source)
    "customNotification",  #1082 (line in Coconut source)
    "customRequest",  #1083 (line in Coconut source)
    "defaultConfig",  #1084 (line in Coconut source)
    "documentContents",  #1085 (line in Coconut source)
    "eitherP",  #1086 (line in Coconut source)
    "empty",  #1087 (line in Coconut source)
    "endBy",  #1088 (line in Coconut source)
    "endBy1",  #1089 (line in Coconut source)
    "executeCodeAction",  #1090 (line in Coconut source)
    "executeCommand",  #1091 (line in Coconut source)
    "formatDoc",  #1092 (line in Coconut source)
    "formatRange",  #1093 (line in Coconut source)
    "getAllCodeActions",  #1094 (line in Coconut source)
    "getAndResolveCodeActions",  #1095 (line in Coconut source)
    "getAndResolveCodeLenses",  #1096 (line in Coconut source)
    "getAndResolveCompletions",  #1097 (line in Coconut source)
    "getAndResolveInlayHints",  #1098 (line in Coconut source)
    "getCodeActions",  #1099 (line in Coconut source)
    "getCodeLenses",  #1100 (line in Coconut source)
    "getCompletions",  #1101 (line in Coconut source)
    "getCurrentDiagnostics",  #1102 (line in Coconut source)
    "getDeclarations",  #1103 (line in Coconut source)
    "getDefinitions",  #1104 (line in Coconut source)
    "getDocumentEdit",  #1105 (line in Coconut source)
    "getDocumentSymbols",  #1106 (line in Coconut source)
    "getDocUri",  #1107 (line in Coconut source)
    "getHighlights",  #1108 (line in Coconut source)
    "getHover",  #1109 (line in Coconut source)
    "getImplementations",  #1110 (line in Coconut source)
    "getIncompleteProgressSessions",  #1111 (line in Coconut source)
    "getInlayHints",  #1112 (line in Coconut source)
    "getReferences",  #1113 (line in Coconut source)
    "getRegisteredCapabilities",  #1114 (line in Coconut source)
    "getResponseResult",  #1115 (line in Coconut source)
    "getSemanticTokens",  #1116 (line in Coconut source)
    "getSignatureHelp",  #1117 (line in Coconut source)
    "getTypeDefinitions",  #1118 (line in Coconut source)
    "getVersionedDoc",  #1119 (line in Coconut source)
    "getWorkspaceSymbols",  #1120 (line in Coconut source)
    "IllegalInitSequenceMessage",  #1121 (line in Coconut source)
    "incomingCalls",  #1122 (line in Coconut source)
    "IncorrectApplyEditRequest",  #1123 (line in Coconut source)
    "initializeResponse",  #1124 (line in Coconut source)
    "loggingNotification",  #1125 (line in Coconut source)
    "loggingOrConfiguration",  #1126 (line in Coconut source)
    "many",  #1127 (line in Coconut source)
    "manyTill",  #1128 (line in Coconut source)
    "manyTill_",  #1129 (line in Coconut source)
    "message",  #1130 (line in Coconut source)
    "MessageSendError",  #1131 (line in Coconut source)
    "modifyConfig",  #1132 (line in Coconut source)
    "modifyConfigSection",  #1133 (line in Coconut source)
    "NoContentLengthHeader",  #1134 (line in Coconut source)
    "noDiagnostics",  #1135 (line in Coconut source)
    "openDoc",  #1136 (line in Coconut source)
    "option",  #1137 (line in Coconut source)
    "optional",  #1138 (line in Coconut source)
    "outgoingCalls",  #1139 (line in Coconut source)
    "prepareCallHierarchy",  #1140 (line in Coconut source)
    "publishDiagnosticsNotification",  #1141 (line in Coconut source)
    "rename",  #1142 (line in Coconut source)
    "request",  #1143 (line in Coconut source)
    "request_",  #1144 (line in Coconut source)
    "resolveAndExecuteCodeAction",  #1145 (line in Coconut source)
    "resolveCodeAction",  #1146 (line in Coconut source)
    "resolveCodeLens",  #1147 (line in Coconut source)
    "resolveCompletion",  #1148 (line in Coconut source)
    "resolveInlayHint",  #1149 (line in Coconut source)
    "resolveWorkspaceSymbols",  #1150 (line in Coconut source)
    "response",  #1151 (line in Coconut source)
    "responseForId",  #1152 (line in Coconut source)
    "runSession",  #1153 (line in Coconut source)
    "runSessionWithConfig",  #1154 (line in Coconut source)
    "runSessionWithConfigCustomProcess",  #1155 (line in Coconut source)
    "runSessionWithHandles",  #1156 (line in Coconut source)
    "runSessionWithHandles_",  #1157 (line in Coconut source)
    "satisfy",  #1158 (line in Coconut source)
    "satisfyMaybe",  #1159 (line in Coconut source)
    "sendNotification",  #1160 (line in Coconut source)
    "sendRequest",  #1161 (line in Coconut source)
    "sendResponse",  #1162 (line in Coconut source)
    "sepBy",  #1163 (line in Coconut source)
    "sepBy1",  #1164 (line in Coconut source)
    "sepEndBy",  #1165 (line in Coconut source)
    "sepEndBy1",  #1166 (line in Coconut source)
    "Session",  #1167 (line in Coconut source)
    "SessionConfig",  #1168 (line in Coconut source)
    "SessionException",  #1169 (line in Coconut source)
    "setConfig",  #1170 (line in Coconut source)
    "setConfigSection",  #1171 (line in Coconut source)
    "setIgnoringConfigurationRequests",  #1172 (line in Coconut source)
    "setIgnoringLogNotifications",  #1173 (line in Coconut source)
    "setIgnoringRegistrationRequests",  #1174 (line in Coconut source)
    "skipCount",  #1175 (line in Coconut source)
    "skipMany",  #1176 (line in Coconut source)
    "skipManyTill",  #1177 (line in Coconut source)
    "skipSome",  #1178 (line in Coconut source)
    "skipSomeTill",  #1179 (line in Coconut source)
    "some",  #1180 (line in Coconut source)
    "someTill",  #1181 (line in Coconut source)
    "someTill_",  #1182 (line in Coconut source)
    "Timeout",  #1183 (line in Coconut source)
    "UnexpectedDiagnostics",  #1184 (line in Coconut source)
    "UnexpectedMessage",  #1185 (line in Coconut source)
    "UnexpectedResponseError",  #1186 (line in Coconut source)
    "UnexpectedServerTermination",  #1187 (line in Coconut source)
    "waitForDiagnostics",  #1188 (line in Coconut source)
    "waitForDiagnosticsSource",  #1189 (line in Coconut source)
    "withTimeout"]  #1190 (line in Coconut source)
