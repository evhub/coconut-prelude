#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2805805f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/LSP/Test/Session.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Test.Session: an editor that does what a script says. A Session
is an action that sends messages to a server, and parses those that come back:
if it finds another one than it wants, an alternative can have a look at it.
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



import time as _time  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.classes import seqM  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.foldable import mapM_  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #27 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  #28 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #28 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #28 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #28 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #29 (line in Coconut source)
from prelude.Control.Exception import finally_  #35 (line in Coconut source)
from prelude.Control.Exception import onException  #35 (line in Coconut source)
from prelude.Control.Exception import throwIO  #35 (line in Coconut source)
from prelude.Control.Exception import try_  #35 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #36 (line in Coconut source)
from prelude.Control.Monad.Reader import ReaderT  #37 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #37 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #37 (line in Coconut source)
from prelude.Data.Aeson import Value  #38 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #38 (line in Coconut source)
from prelude.Data.Aeson import encode  #38 (line in Coconut source)
from prelude.Data.Aeson import encodePretty  #38 (line in Coconut source)
from prelude.Data.ByteString import hGet  #39 (line in Coconut source)
from prelude.Data.ByteString import hGetLine  #39 (line in Coconut source)
from prelude.Data.ByteString import hPut  #39 (line in Coconut source)
from prelude.Data.IORef import IORef  #40 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #40 (line in Coconut source)
from prelude.Data.IORef import newIORef  #40 (line in Coconut source)
from prelude.Data.IORef import readIORef  #40 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #40 (line in Coconut source)
from prelude.Data.List import groupBy  #41 (line in Coconut source)
from prelude.Control.Lens.Fold import preview  #42 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #43 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #43 (line in Coconut source)
from prelude.Data.Maybe import fromMaybeNone  #43 (line in Coconut source)
from prelude.Data.Maybe import isJust  #43 (line in Coconut source)
from prelude.Language.LSP.LogAction import Severity  #44 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Message")  # NOQA (every kind of message)  #45 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import *  # NOQA (every kind of message)  #45 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every kind of message)  #45 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Types")  # NOQA (every kind of parameters)  #46 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import *  # NOQA (every kind of parameters)  #46 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (every kind of parameters)  #46 (line in Coconut source)
from prelude.Language.LSP.Server.Control import prependHeader  #47 (line in Coconut source)
from prelude.Language.LSP.Test.Exceptions import MessageSendError  #48 (line in Coconut source)
from prelude.Language.LSP.Test.Exceptions import NoContentLengthHeader  #48 (line in Coconut source)
from prelude.Language.LSP.Test.Exceptions import SessionException  #48 (line in Coconut source)
from prelude.Language.LSP.Test.Exceptions import Timeout  #48 (line in Coconut source)
from prelude.Language.LSP.Test.Exceptions import UnexpectedMessage  #48 (line in Coconut source)
from prelude.Language.LSP.Test.Exceptions import UnexpectedServerTermination  #48 (line in Coconut source)
from prelude.Language.LSP.VFS import VFS  #56 (line in Coconut source)
from prelude.Language.LSP.VFS import VirtualFile  #56 (line in Coconut source)
from prelude.Language.LSP.VFS import changeFromServerVFS  #56 (line in Coconut source)
from prelude.Language.LSP.VFS import emptyVFS  #56 (line in Coconut source)
from prelude.Language.LSP.VFS import openVFS  #56 (line in Coconut source)
from prelude.System.Console.ANSI import Cyan  #63 (line in Coconut source)
from prelude.System.Console.ANSI import Dull  #63 (line in Coconut source)
from prelude.System.Console.ANSI import Foreground  #63 (line in Coconut source)
from prelude.System.Console.ANSI import Magenta  #63 (line in Coconut source)
from prelude.System.Console.ANSI import Reset  #63 (line in Coconut source)
from prelude.System.Console.ANSI import SetColor  #63 (line in Coconut source)
from prelude.System.Console.ANSI import setSGRCode  #63 (line in Coconut source)
from prelude.System.Directory import canonicalizePath  #72 (line in Coconut source)
from prelude.System.IO import hFlush  #73 (line in Coconut source)
from prelude.System.Process import ProcessHandle  #74 (line in Coconut source)
from prelude.System.Process import cleanupProcess  #74 (line in Coconut source)
from prelude.System.Process import waitForProcess  #74 (line in Coconut source)
from prelude.System.Timeout import timeout  #75 (line in Coconut source)


class SessionConfig(_coconut.NamedTuple("SessionConfig", [("messageTimeout", 'float'), ("logStdErr", 'bool'), ("logMessages", 'bool'), ("logColor", 'bool'), ("lspConfig", 'T.Mapping[str, T.Any]'), ("ignoreLogNotifications", 'bool'), ("ignoreConfigurationRequests", 'bool'), ("ignoreRegistrationRequests", 'bool'), ("initialWorkspaceFolders", 'Maybe[_coconut.typing.Sequence[WorkspaceFolder]]')])):  #78 (line in Coconut source)
    """
    data SessionConfig = SessionConfig { ... }
    -- how many seconds to wait for a message, what to print, the settings of
    --  the server, and which of its messages are only answered
    """  #93 (line in Coconut source)

    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('messageTimeout', 'logStdErr', 'logMessages', 'logColor', 'lspConfig', 'ignoreLogNotifications', 'ignoreConfigurationRequests', 'ignoreRegistrationRequests', 'initialWorkspaceFolders')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        messageTimeout: float  #78 (line in Coconut source)
        logStdErr: bool  #78 (line in Coconut source)
        logMessages: bool  #78 (line in Coconut source)
        logColor: bool  #78 (line in Coconut source)
        lspConfig: T.Mapping[str, T.Any]  #78 (line in Coconut source)
        ignoreLogNotifications: bool  #78 (line in Coconut source)
        ignoreConfigurationRequests: bool  #78 (line in Coconut source)
        ignoreRegistrationRequests: bool  #78 (line in Coconut source)
        initialWorkspaceFolders: Maybe[_coconut.typing.Sequence[WorkspaceFolder]]  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (messageTimeout, logStdErr, logMessages, logColor, lspConfig, ignoreLogNotifications, ignoreConfigurationRequests, ignoreRegistrationRequests, initialWorkspaceFolders,) = _coconut.data_field_getters(9)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    def __new__(cls,  #78 (line in Coconut source)
        messageTimeout: float=60,  #79 (line in Coconut source)
        logStdErr: bool=False,  #80 (line in Coconut source)
        logMessages: bool=False,  #81 (line in Coconut source)
        logColor: bool=True,  #82 (line in Coconut source)
        lspConfig: T.Mapping[str, T.Any]=_coconut_frozendict(),  #83 (line in Coconut source)
        ignoreLogNotifications: bool=True,  #84 (line in Coconut source)
        ignoreConfigurationRequests: bool=True,  #85 (line in Coconut source)
        ignoreRegistrationRequests: bool=True,  #86 (line in Coconut source)
        initialWorkspaceFolders: Maybe[_coconut.typing.Sequence[WorkspaceFolder]]=nothing):  #87 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (messageTimeout, logStdErr, logMessages, logColor, lspConfig, ignoreLogNotifications, ignoreConfigurationRequests, ignoreRegistrationRequests, initialWorkspaceFolders))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #78 (line in Coconut source)
        _field_defaults = {"messageTimeout": __new__.__defaults__[0], "logStdErr": __new__.__defaults__[1], "logMessages": __new__.__defaults__[2], "logColor": __new__.__defaults__[3], "lspConfig": __new__.__defaults__[4], "ignoreLogNotifications": __new__.__defaults__[5], "ignoreConfigurationRequests": __new__.__defaults__[6], "ignoreRegistrationRequests": __new__.__defaults__[7], "initialWorkspaceFolders": __new__.__defaults__[8]}  #78 (line in Coconut source)

    @staticmethod  #95 (line in Coconut source)
    def __def__() -> SessionConfig:  #96 (line in Coconut source)
        return SessionConfig()  #96 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('messageTimeout', 'logStdErr', 'logMessages', 'logColor', 'lspConfig', 'ignoreLogNotifications', 'ignoreConfigurationRequests', 'ignoreRegistrationRequests', 'initialWorkspaceFolders'))  #96 (line in Coconut source)

defaultConfig = SessionConfig()  #99 (line in Coconut source)


class SessionState(_coconut.NamedTuple("SessionState", [("curReqId", 'int'), ("vfs", 'VFS'), ("curDiagnostics", 'T.Mapping[NormalizedUri, _coconut.typing.Sequence[Diagnostic]]'), ("deadline", 'Maybe[float]'), ("lastReceivedMessage", 'Maybe[FromServerMessage[T.Any]]'), ("curDynCaps", 'T.Mapping[str, Registration]'), ("curLspConfig", 'T.Mapping[str, T.Any]'), ("curProgressSessions", 'T.FrozenSet[ProgressToken]'), ("ignoringLogNotifications", 'bool'), ("ignoringConfigurationRequests", 'bool'), ("ignoringRegistrationRequests", 'bool'), ("received", 'T.Tuple[FromServerMessage[T.Any], ...]'), ("position", 'int')])):  #102 (line in Coconut source)
    """
    data SessionState = SessionState { ... }
    -- received has every message so far, of which the session has parsed those
    --  before the position
    """  #121 (line in Coconut source)


    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('curReqId', 'vfs', 'curDiagnostics', 'deadline', 'lastReceivedMessage', 'curDynCaps', 'curLspConfig', 'curProgressSessions', 'ignoringLogNotifications', 'ignoringConfigurationRequests', 'ignoringRegistrationRequests', 'received', 'position')  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        curReqId: int  #102 (line in Coconut source)
        vfs: VFS  #102 (line in Coconut source)
        curDiagnostics: T.Mapping[NormalizedUri, _coconut.typing.Sequence[Diagnostic]]  #102 (line in Coconut source)
        deadline: Maybe[float]  #102 (line in Coconut source)
        lastReceivedMessage: Maybe[FromServerMessage[T.Any]]  #102 (line in Coconut source)
        curDynCaps: T.Mapping[str, Registration]  #102 (line in Coconut source)
        curLspConfig: T.Mapping[str, T.Any]  #102 (line in Coconut source)
        curProgressSessions: T.FrozenSet[ProgressToken]  #102 (line in Coconut source)
        ignoringLogNotifications: bool  #102 (line in Coconut source)
        ignoringConfigurationRequests: bool  #102 (line in Coconut source)
        ignoringRegistrationRequests: bool  #102 (line in Coconut source)
        received: T.Tuple[FromServerMessage[T.Any], ...]  #102 (line in Coconut source)
        position: int  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (curReqId, vfs, curDiagnostics, deadline, lastReceivedMessage, curDynCaps, curLspConfig, curProgressSessions, ignoringLogNotifications, ignoringConfigurationRequests, ignoringRegistrationRequests, received, position,) = _coconut.data_field_getters(13)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
    def __new__(cls,  #102 (line in Coconut source)
        curReqId: int=0,  #103 (line in Coconut source)
        vfs: VFS=emptyVFS,  #104 (line in Coconut source)
        curDiagnostics: T.Mapping[NormalizedUri, _coconut.typing.Sequence[Diagnostic]]=_coconut_frozendict(),  #105 (line in Coconut source)
        deadline: Maybe[float]=nothing,  #106 (line in Coconut source)
        lastReceivedMessage: Maybe[FromServerMessage[T.Any]]=nothing,  #107 (line in Coconut source)
        curDynCaps: T.Mapping[str, Registration]=_coconut_frozendict(),  #108 (line in Coconut source)
        curLspConfig: T.Mapping[str, T.Any]=_coconut_frozendict(),  #109 (line in Coconut source)
        curProgressSessions: T.FrozenSet[ProgressToken]=_coconut.frozenset(),  #110 (line in Coconut source)
        ignoringLogNotifications: bool=True,  #111 (line in Coconut source)
        ignoringConfigurationRequests: bool=True,  #112 (line in Coconut source)
        ignoringRegistrationRequests: bool=True,  #113 (line in Coconut source)
        received: T.Tuple[FromServerMessage[T.Any], ...]=(),  #114 (line in Coconut source)
        position: int=0):  #115 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (curReqId, vfs, curDiagnostics, deadline, lastReceivedMessage, curDynCaps, curLspConfig, curProgressSessions, ignoringLogNotifications, ignoringConfigurationRequests, ignoringRegistrationRequests, received, position))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12]}  #102 (line in Coconut source)
        _field_defaults = {"curReqId": __new__.__defaults__[0], "vfs": __new__.__defaults__[1], "curDiagnostics": __new__.__defaults__[2], "deadline": __new__.__defaults__[3], "lastReceivedMessage": __new__.__defaults__[4], "curDynCaps": __new__.__defaults__[5], "curLspConfig": __new__.__defaults__[6], "curProgressSessions": __new__.__defaults__[7], "ignoringLogNotifications": __new__.__defaults__[8], "ignoringConfigurationRequests": __new__.__defaults__[9], "ignoringRegistrationRequests": __new__.__defaults__[10], "received": __new__.__defaults__[11], "position": __new__.__defaults__[12]}  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('curReqId', 'vfs', 'curDiagnostics', 'deadline', 'lastReceivedMessage', 'curDynCaps', 'curLspConfig', 'curProgressSessions', 'ignoringLogNotifications', 'ignoringConfigurationRequests', 'ignoringRegistrationRequests', 'received', 'position'))  #102 (line in Coconut source)

if TYPE_CHECKING:  #124 (line in Coconut source)
    _Method = _coconut.TypeAliasType("_Method", '_coconut.typing.Union[Request[T.Any, T.Any], CustomMethod]')  # type: _coconut.typing.TypeAlias  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    _Method = _coconut_type_alias('_Method', '_coconut.typing.Union[Request[T.Any, T.Any], CustomMethod]', _coconut.globals())  #124 (line in Coconut source)

if TYPE_CHECKING:  #125 (line in Coconut source)
    _Arrived = _coconut.TypeAliasType("_Arrived", 'Either[BaseException, FromServerMessage[_Method]]')  # type: _coconut.typing.TypeAlias  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    _Arrived = _coconut_type_alias('_Arrived', 'Either[BaseException, FromServerMessage[_Method]]', _coconut.globals())  #125 (line in Coconut source)



class SessionContext(_coconut.NamedTuple("SessionContext", [("serverIn", 'T.Any'), ("rootDir", 'str'), ("messageChan", 'Chan[_Arrived]'), ("requestMap", 'MVar[T.Mapping[LspId, _Method]]'), ("initRsp", 'MVar[TResponseMessage[InitializeResult]]'), ("config", 'SessionConfig'), ("sessionCapabilities", 'ClientCapabilities'), ("state", 'IORef[SessionState]')])):  #128 (line in Coconut source)
    """
    data SessionContext = SessionContext { ... }
    """  #140 (line in Coconut source)


    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('serverIn', 'rootDir', 'messageChan', 'requestMap', 'initRsp', 'config', 'sessionCapabilities', 'state')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        serverIn: T.Any  #128 (line in Coconut source)
        rootDir: str  #128 (line in Coconut source)
        messageChan: Chan[_Arrived]  #128 (line in Coconut source)
        requestMap: MVar[T.Mapping[LspId, _Method]]  #128 (line in Coconut source)
        initRsp: MVar[TResponseMessage[InitializeResult]]  #128 (line in Coconut source)
        config: SessionConfig  #128 (line in Coconut source)
        sessionCapabilities: ClientCapabilities  #128 (line in Coconut source)
        state: IORef[SessionState]  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (serverIn, rootDir, messageChan, requestMap, initRsp, config, sessionCapabilities, state,) = _coconut.data_field_getters(8)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('serverIn', 'rootDir', 'messageChan', 'requestMap', 'initRsp', 'config', 'sessionCapabilities', 'state'))  #128 (line in Coconut source)

class _Mismatch(Exception):  #143 (line in Coconut source)
    """A message wasn't what was wanted, which another alternative may like."""  #144 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #147 (line in Coconut source)
if TYPE_CHECKING:  #147 (line in Coconut source)
    class _coconut_data_fields_Session(_coconut.typing.Tuple['ReaderT[SessionContext, IO, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #147 (line in Coconut source)
        __match_args__ = ('unSession',)  #147 (line in Coconut source)
        def __new__(cls, unSession: 'ReaderT[SessionContext, IO, _coconut_typevar_A_0]'):  #147 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def unSession(self) -> 'ReaderT[SessionContext, IO, _coconut_typevar_A_0]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    class _coconut_data_fields_Session(_coconut.NamedTuple("Session", [("unSession", 'ReaderT[SessionContext, IO, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #147 (line in Coconut source)
        __slots__ = ()  #147 (line in Coconut source)
class Session(_coconut_data_fields_Session[_coconut_typevar_A_0], MonadNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #147 (line in Coconut source)
    """
    newtype Session a = Session (ConduitParser FromServerMessage (StateT SessionState (ReaderT SessionContext IO)) a)
    -- an Alternative, which goes on with the second one if the first one finds
    --  a message that it doesn't want, and a MonadIO. Failing throws an
    --  UnexpectedMessage
    """  #153 (line in Coconut source)

    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('unSession',)  #147 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #147 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #147 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        unSession: ReaderT[SessionContext, IO, _coconut_typevar_A_0]  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSession,) = _coconut.data_field_getters(1)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #147 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #147 (line in Coconut source)
        __iter_getitem__ = None  #147 (line in Coconut source)

    @classmethod  #155 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def __empty__(cls) -> T.Any:  #156 (line in Coconut source)
        return _coconut_tail_call_of(_throwing)(_Mismatch(""))  #156 (line in Coconut source)


    @_coconut_tco  #158 (line in Coconut source)
    def __alt__(self, other: T.Any) -> T.Any:  #158 (line in Coconut source)
        return _coconut_tail_call_of(withContext)(  #159 (line in Coconut source)
            lambda context: (bind)(readIORef(context.state),  #160 (line in Coconut source)
                (lambda before: _rescued(  #161 (line in Coconut source)
                    _Mismatch,  #162 (line in Coconut source)
                    lambda _:  #163 (line in Coconut source)
                    (seqM)(  #166 (line in Coconut source)
                    modifyIORef(  #163 (line in Coconut source)
                        context.state, _coconut.operator.methodcaller("_replace", position=before.position)),  #164 (line in Coconut source)
                    runIn(context, other)),  #166 (line in Coconut source)
                    runIn(context, self)))))  #167 (line in Coconut source)


    @classmethod  #172 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def __fail__(cls, msg: str) -> T.Any:  #173 (line in Coconut source)
        return _coconut_tail_call_of((bind))(gets(((lambda _coconut_obj: _coconut_obj.lastReceivedMessage) if TYPE_CHECKING else _coconut.operator.attrgetter("lastReceivedMessage"))),  #174 (line in Coconut source)
            (lambda last: _throwing(UnexpectedMessage(msg, fromMaybeNone(last)))))  #175 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSession',))  #174 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def _rescued(  #179 (line in Coconut source)
    tp: T.Any,  #180 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], IO[T.Any]],  #181 (line in Coconut source)
    action: IO[T.Any]  #182 (line in Coconut source)
    ) -> IO[T.Any]:  #183 (line in Coconut source)
    """Goes on with the handler after an exception of some type (or some types)."""  #184 (line in Coconut source)
    return _coconut_tail_call_of((bind))(try_(action, tp), _coconut_partial(either, handler, IO.__pure__))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rescued)  #179 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def _throwing(exc: Exception) -> Session[T.Any]:  #188 (line in Coconut source)
    return _coconut_tail_call_of(liftSession)(throwIO(exc))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throwing)  #188 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def liftSession(io: IO[_coconut_typevar_A_1]) -> Session[_coconut_typevar_A_1]:  #191 (line in Coconut source)
    return _coconut_tail_call_of(Session.__liftIO__)(io)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftSession)  #191 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def runIn(context: SessionContext, session: T.Any) -> IO[T.Any]:  #194 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(Session.resolve(session).unSession, context)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIn)  #194 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def withContext(func: _coconut.typing.Callable[[SessionContext], IO[T.Any]]) -> Session[T.Any]:  #198 (line in Coconut source)
    return _coconut_tail_call_of(Session(T.cast(T.Any, asks(ident))).__bind__)(_coconut_base_compose(func, (liftSession, 0, False)))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withContext)  #198 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def gets(func: _coconut.typing.Callable[[SessionState], _coconut_typevar_B_0]) -> Session[_coconut_typevar_B_0]:  #202 (line in Coconut source)
    return _coconut_tail_call_of(withContext)(lambda context: readIORef(context.state).__fmap__(func))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gets)  #202 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def modifyState(func: _coconut.typing.Callable[[SessionState], SessionState]) -> Session[Unit]:  #206 (line in Coconut source)
    return _coconut_tail_call_of(withContext)(lambda context: modifyIORef(context.state, func))  #207 (line in Coconut source)


# Receiving


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyState)  #206 (line in Coconut source)


@do  #213 (line in Coconut source)
@_coconut_lazy_annotated  #214 (line in Coconut source)
async def _receive(context: SessionContext) -> IO[FromServerMessage[T.Any]]:  #214 (line in Coconut source)
    """The next message: one that was given back, or one from the server."""  #215 (line in Coconut source)
    state = await readIORef(context.state)  #216 (line in Coconut source)
    if state.position < len(state.received):  #217 (line in Coconut source)
        await writeIORef(context.state, state._replace(position=state.position + 1))  #218 (line in Coconut source)
        return pure(state.received[state.position])  #219 (line in Coconut source)
    arrived = await timeout(  #220 (line in Coconut source)
        max(  #221 (line in Coconut source)
            0,  #222 (line in Coconut source)
            int(1000000  #223 (line in Coconut source)
                * maybe(  #225 (line in Coconut source)
                    context.config.messageTimeout,  #226 (line in Coconut source)
                    (_coconut_complex_partial(_coconut_minus, {1: _time.monotonic()}, 2, ())),  #227 (line in Coconut source)
                    state.deadline))),  #228 (line in Coconut source)
        readChan(context.messageChan))  #232 (line in Coconut source)
    return _arrived(context, arrived)  #234 (line in Coconut source)



if TYPE_CHECKING:  #237 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    def _arrived(context: SessionContext, arrived: Maybe[_Arrived]) -> IO[FromServerMessage[T.Any]]:  #237 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #237 (line in Coconut source)
            if _coconut.isinstance(arrived, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(arrived, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #237 (line in Coconut source)
                pass  #237 (line in Coconut source)
            else:  #237 (line in Coconut source)
                _coconut.match_must_be_total(arrived)  #237 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #242 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #242 (line in Coconut source)
        if _coconut.is_instance(arrived, _coconut_case_instance_0):  #242 (line in Coconut source)
            return (bind)(readIORef(context.state),  #242 (line in Coconut source)
                (lambda state: throwIO(Timeout(state.lastReceivedMessage))))  #243 (line in Coconut source)
        if _coconut.isinstance(arrived, Just) and _coconut.bool():  #245 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(arrived))[0]  #245 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Left)  #245 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_0))[0]  #245 (line in Coconut source)
            return throwIO(exc)  #245 (line in Coconut source)
        if _coconut.isinstance(arrived, Just) and _coconut.bool():  #246 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(arrived))[0]  #246 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Right)  #246 (line in Coconut source)
            message = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_1))[0]  #246 (line in Coconut source)
            return (bind)(readIORef(context.state),  #246 (line in Coconut source)
                (lambda state:  #247 (line in Coconut source)
                (seqM)(  #257 (line in Coconut source)
                (seqM)(  #249 (line in Coconut source)
                (seqM)(  #248 (line in Coconut source)
                updateState(context, message),  #247 (line in Coconut source)
                _answer(context, message)), (  #248 (line in Coconut source)
                    pure(())  #250 (line in Coconut source)
                    if _ignored(state, message)  #251 (line in Coconut source)
                    else modifyIORef(  #252 (line in Coconut source)
                        context.state,  #253 (line in Coconut source)
                        lambda now: now._replace(received=(*now.received, message))))),  #254 (line in Coconut source)
                _receive(context))))  #257 (line in Coconut source)
        if _coconut.isinstance(arrived, Just):  #259 (line in Coconut source)
            other = _coconut_sentinel  #259 (line in Coconut source)
            return error(f"_arrived: {other}")  #259 (line in Coconut source)


        raise _coconut.NotImplementedError  #237 (line in Coconut source)
else:  #237 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    @_coconut_match_params('2 context, arrived', {"context": 'SessionContext', "arrived": 'Maybe[_Arrived]', "return": 'IO[FromServerMessage[T.Any]]'})  #237 (line in Coconut source)
    def _arrived(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #237 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #237 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #237 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #237 (line in Coconut source)
        if not TYPE_CHECKING:  #237 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #237 (line in Coconut source)
        if not _coconut_match_check_0:  #242 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #242 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[0]  #242 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #242 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #242 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #242 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #242 (line in Coconut source)
                        if not _coconut_match_kwargs:  #242 (line in Coconut source)
                            _coconut_match_check_0 = True  #242 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #242 (line in Coconut source)
                        _coconut_match_check_0 = None  #242 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Nothing, 'Nothing', 0, ())  #242 (line in Coconut source)
            if _coconut_match_check_0:  #242 (line in Coconut source)
                context = _coconut_match_set_name_context  #242 (line in Coconut source)

                return _coconut_tail_call_of((bind))(readIORef(context.state),  #242 (line in Coconut source)
                    (lambda state: throwIO(Timeout(state.lastReceivedMessage))))  #243 (line in Coconut source)

        if not _coconut_match_check_0:  #245 (line in Coconut source)
            if not TYPE_CHECKING:  #245 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #245 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #245 (line in Coconut source)
                if _coconut_match_args_len == 2:  #245 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #245 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #245 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #245 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_0[0]  #245 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #245 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                                if _coconut_match_temp_5 is not None:  #245 (line in Coconut source)
                                    _coconut_match_set_name_exc = _coconut_match_temp_5[0]  #245 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #245 (line in Coconut source)
                                        _coconut_match_check_0 = True  #245 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #245 (line in Coconut source)
                                    _coconut_match_check_0 = None  #245 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_4, Left, 'Left', 1, ())  #245 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #245 (line in Coconut source)
                            _coconut_match_check_0 = None  #245 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #245 (line in Coconut source)
                if _coconut_match_check_0:  #245 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #245 (line in Coconut source)

                    return _coconut_tail_call_of(throwIO)(exc)  #245 (line in Coconut source)

        if not _coconut_match_check_0:  #246 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #246 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #246 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_args[0]  #246 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #246 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #246 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #246 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #246 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[0]  #246 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_8, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #246 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                                if _coconut_match_temp_9 is not None:  #246 (line in Coconut source)
                                    _coconut_match_set_name_message = _coconut_match_temp_9[0]  #246 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #246 (line in Coconut source)
                                        _coconut_match_check_0 = True  #246 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #246 (line in Coconut source)
                                    _coconut_match_check_0 = None  #246 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_8, Right, 'Right', 1, ())  #246 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #246 (line in Coconut source)
                            _coconut_match_check_0 = None  #246 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #246 (line in Coconut source)
                if _coconut_match_check_0:  #246 (line in Coconut source)
                    context = _coconut_match_set_name_context  #246 (line in Coconut source)
                    message = _coconut_match_set_name_message  #246 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(readIORef(context.state),  #246 (line in Coconut source)
                        (lambda state:  #247 (line in Coconut source)
                        (seqM)(  #257 (line in Coconut source)
                        (seqM)(  #249 (line in Coconut source)
                        (seqM)(  #248 (line in Coconut source)
                        updateState(context, message),  #247 (line in Coconut source)
                        _answer(context, message)), (  #248 (line in Coconut source)
                            pure(())  #250 (line in Coconut source)
                            if _ignored(state, message)  #251 (line in Coconut source)
                            else modifyIORef(  #252 (line in Coconut source)
                                context.state,  #253 (line in Coconut source)
                                lambda now: now._replace(received=(*now.received, message))))),  #254 (line in Coconut source)
                        _receive(context))))  #257 (line in Coconut source)

        if not _coconut_match_check_0:  #259 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #259 (line in Coconut source)
                if _coconut_match_args_len == 2:  #259 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #259 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #259 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #259 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #259 (line in Coconut source)
                            _coconut_match_set_name_other = _coconut_match_temp_11[0]  #259 (line in Coconut source)
                            if not _coconut_match_kwargs:  #259 (line in Coconut source)
                                _coconut_match_check_0 = True  #259 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #259 (line in Coconut source)
                            _coconut_match_check_0 = None  #259 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_10, Just, 'Just', 1, ())  #259 (line in Coconut source)
                if _coconut_match_check_0:  #259 (line in Coconut source)
                    other = _coconut_match_set_name_other  #259 (line in Coconut source)

                    return _coconut_tail_call_of(error)(f"_arrived: {other}")  #259 (line in Coconut source)



        if not _coconut_match_check_0:  #237 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arrived', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #237 (line in Coconut source)




if TYPE_CHECKING:  #262 (line in Coconut source)
    def _ignored(state: SessionState, message: FromServerMessage[T.Any]) -> bool:  #262 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, FromServerMess, 'FromServerMess', 2)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        if _coconut.isinstance(message, FromServerMess):  #264 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(message))[0]  #264 (line in Coconut source)
            return ((state.ignoringLogNotifications  #266 (line in Coconut source)
                    and m  #267 (line in Coconut source)
                    in (  #268 (line in Coconut source)
                        SMethod_WindowShowMessage,  #269 (line in Coconut source)
                        SMethod_WindowLogMessage,  #270 (line in Coconut source)
                        SMethod_WindowShowDocument))  #271 (line in Coconut source)
                or (  #274 (line in Coconut source)
                    state.ignoringConfigurationRequests and m == SMethod_WorkspaceConfiguration)  #275 (line in Coconut source)
                or (  #277 (line in Coconut source)
                    state.ignoringRegistrationRequests  #278 (line in Coconut source)
                    and m  #279 (line in Coconut source)
                    in (SMethod_ClientRegisterCapability, SMethod_ClientUnregisterCapability)))  #280 (line in Coconut source)
        return False  #283 (line in Coconut source)


else:  #262 (line in Coconut source)
    @_coconut_match_params('2 state, message', {"state": 'SessionState', "message": 'FromServerMessage[T.Any]', "return": 'bool'})  #262 (line in Coconut source)
    def _ignored(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #262 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #262 (line in Coconut source)
        if not _coconut_match_check_1:  #264 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #264 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #264 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, FromServerMess if TYPE_CHECKING or _coconut_type(FromServerMess) is _coconut_type else _coconut_checkable(FromServerMess)):  #264 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, FromServerMess, 'FromServerMess', 2)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #264 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_13[0]  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_1 = True  #264 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #264 (line in Coconut source)
                        _coconut_match_check_1 = None  #264 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, FromServerMess, 'FromServerMess', 2, ())  #264 (line in Coconut source)
            if _coconut_match_check_1:  #264 (line in Coconut source)
                state = _coconut_match_set_name_state  #264 (line in Coconut source)
                m = _coconut_match_set_name_m  #264 (line in Coconut source)

                return ((state.ignoringLogNotifications  #266 (line in Coconut source)
                        and m  #267 (line in Coconut source)
                        in (  #268 (line in Coconut source)
                            SMethod_WindowShowMessage,  #269 (line in Coconut source)
                            SMethod_WindowLogMessage,  #270 (line in Coconut source)
                            SMethod_WindowShowDocument))  #271 (line in Coconut source)
                    or (  #274 (line in Coconut source)
                        state.ignoringConfigurationRequests and m == SMethod_WorkspaceConfiguration)  #275 (line in Coconut source)
                    or (  #277 (line in Coconut source)
                        state.ignoringRegistrationRequests  #278 (line in Coconut source)
                        and m  #279 (line in Coconut source)
                        in (SMethod_ClientRegisterCapability, SMethod_ClientUnregisterCapability)))  #280 (line in Coconut source)

        if not _coconut_match_check_1:  #283 (line in Coconut source)
            if _coconut_match_args_len == 2:  #283 (line in Coconut source)
                if not _coconut_match_kwargs:  #283 (line in Coconut source)
                    _coconut_match_check_1 = True  #283 (line in Coconut source)
            if _coconut_match_check_1:  #283 (line in Coconut source)

                return False  #283 (line in Coconut source)



        if not _coconut_match_check_1:  #262 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ignored', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #262 (line in Coconut source)




if TYPE_CHECKING:  #286 (line in Coconut source)
    @_coconut_tco  #286 (line in Coconut source)
    def _answer(context: SessionContext, message: FromServerMessage[T.Any]) -> IO[T.Any]:  #286 (line in Coconut source)
        """Answers what an editor would answer without asking anybody."""  #286 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, FromServerMess, 'FromServerMess', 2)  # type: _coconut_matched_fields  #289 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, FromServerMess, 'FromServerMess', 2)  # type: _coconut_matched_fields  #291 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, FromServerMess, 'FromServerMess', 2)  # type: _coconut_matched_fields  #293 (line in Coconut source)
        _coconut_case_item_2 = message  #289 (line in Coconut source)
        if _coconut.bool():  #289 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, FromServerMess)  #289 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_2))[0]  #289 (line in Coconut source)
            _coconut_case_request_0 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_2))[1]  #289 (line in Coconut source)
            return _respond(context, _coconut_case_request_0, Right(None))  #290 (line in Coconut source)
        _coconut_case_item_4 = message  #291 (line in Coconut source)
        if _coconut.bool():  #291 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, FromServerMess)  #291 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_4))[0]  #291 (line in Coconut source)
            _coconut_case_request_1 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_4))[1]  #291 (line in Coconut source)
            return _respond(context, _coconut_case_request_1, Right(ApplyWorkspaceEditResult(True)))  #292 (line in Coconut source)
        _coconut_case_item_6 = message  #293 (line in Coconut source)
        if _coconut.bool():  #293 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, FromServerMess)  #293 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_6))[0]  #293 (line in Coconut source)
            _coconut_case_request_2 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_6))[1]  #293 (line in Coconut source)
            return (bind)(readIORef(context.state),  #294 (line in Coconut source)
                (lambda state: _respond(  #295 (line in Coconut source)
                    context,  #296 (line in Coconut source)
                    _coconut_case_request_2,  #297 (line in Coconut source)
                    _settings(state.curLspConfig, _coconut_case_request_2.params.items))))  #298 (line in Coconut source)
        return pure(())  #301 (line in Coconut source)


else:  #286 (line in Coconut source)
    @_coconut_tco  #286 (line in Coconut source)
    @_coconut_match_params('2 context, message', {"context": 'SessionContext', "message": 'FromServerMessage[T.Any]', "return": 'IO[T.Any]'})  #286 (line in Coconut source)
    def _answer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #286 (line in Coconut source)
        """Answers what an editor would answer without asking anybody."""  #286 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #286 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #286 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #286 (line in Coconut source)
        if not TYPE_CHECKING:  #286 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_sentinel  #286 (line in Coconut source)
        if not _coconut_match_check_2:  #289 (line in Coconut source)
            if not TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], FromServerMess if TYPE_CHECKING or _coconut_type(FromServerMess) is _coconut_type else _coconut_checkable(FromServerMess))) if _coconut_match_args_len == 2 else False  #289 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #289 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #289 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_args[0]  #289 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #289 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_15, FromServerMess if TYPE_CHECKING or _coconut_type(FromServerMess) is _coconut_type else _coconut_checkable(FromServerMess))):  #289 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_15, FromServerMess, 'FromServerMess', 2)  # type: _coconut_matched_fields  #289 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_14[0] == SMethod_WindowWorkDoneProgressCreate):  #289 (line in Coconut source)
                            _coconut_match_set_name_request = _coconut_match_temp_14[1]  #289 (line in Coconut source)
                            if not _coconut_match_kwargs:  #289 (line in Coconut source)
                                _coconut_match_check_2 = True  #289 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #289 (line in Coconut source)
                            _coconut_match_check_2 = None  #289 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_15, FromServerMess, 'FromServerMess', 2, ())  #289 (line in Coconut source)
                if _coconut_match_check_2:  #289 (line in Coconut source)
                    context = _coconut_match_set_name_context  #289 (line in Coconut source)
                    request = _coconut_match_set_name_request  #289 (line in Coconut source)

                    return _coconut_tail_call_of(_respond)(context, request, Right(None))  #290 (line in Coconut source)

        if not _coconut_match_check_2:  #291 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #291 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #291 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_args[0]  #291 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #291 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, FromServerMess if TYPE_CHECKING or _coconut_type(FromServerMess) is _coconut_type else _coconut_checkable(FromServerMess))):  #291 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, FromServerMess, 'FromServerMess', 2) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_16 else _coconut_match_temp_16  # type: _coconut_matched_fields  #291 (line in Coconut source)
                        if (_coconut_match_temp_17 is not None) and (_coconut_match_temp_17[0] == SMethod_WorkspaceApplyEdit):  #291 (line in Coconut source)
                            _coconut_match_set_name_request = _coconut_match_temp_17[1]  #291 (line in Coconut source)
                            if not _coconut_match_kwargs:  #291 (line in Coconut source)
                                _coconut_match_check_2 = True  #291 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #291 (line in Coconut source)
                            _coconut_match_check_2 = None  #291 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_16, FromServerMess, 'FromServerMess', 2, ())  #291 (line in Coconut source)
                if _coconut_match_check_2:  #291 (line in Coconut source)
                    context = _coconut_match_set_name_context  #291 (line in Coconut source)
                    request = _coconut_match_set_name_request  #291 (line in Coconut source)

                    return _coconut_tail_call_of(_respond)(context, request, Right(ApplyWorkspaceEditResult(True)))  #292 (line in Coconut source)

        if not _coconut_match_check_2:  #293 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #293 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #293 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_args[0]  #293 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #293 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, FromServerMess if TYPE_CHECKING or _coconut_type(FromServerMess) is _coconut_type else _coconut_checkable(FromServerMess))):  #293 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, FromServerMess, 'FromServerMess', 2) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #293 (line in Coconut source)
                        if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_19[0] == SMethod_WorkspaceConfiguration):  #293 (line in Coconut source)
                            _coconut_match_set_name_request = _coconut_match_temp_19[1]  #293 (line in Coconut source)
                            if not _coconut_match_kwargs:  #293 (line in Coconut source)
                                _coconut_match_check_2 = True  #293 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #293 (line in Coconut source)
                            _coconut_match_check_2 = None  #293 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_18, FromServerMess, 'FromServerMess', 2, ())  #293 (line in Coconut source)
                if _coconut_match_check_2:  #293 (line in Coconut source)
                    context = _coconut_match_set_name_context  #293 (line in Coconut source)
                    request = _coconut_match_set_name_request  #293 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(readIORef(context.state),  #294 (line in Coconut source)
                        (lambda state: _respond(  #295 (line in Coconut source)
                            context,  #296 (line in Coconut source)
                            request,  #297 (line in Coconut source)
                            _settings(state.curLspConfig, request.params.items))))  #298 (line in Coconut source)

        if not _coconut_match_check_2:  #301 (line in Coconut source)
            if _coconut_match_args_len == 2:  #301 (line in Coconut source)
                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                    _coconut_match_check_2 = True  #301 (line in Coconut source)
            if _coconut_match_check_2:  #301 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #301 (line in Coconut source)



        if not _coconut_match_check_2:  #286 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _answer', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #286 (line in Coconut source)




@_coconut_tco  #304 (line in Coconut source)
def _settings(  #304 (line in Coconut source)
    config: T.Mapping[str, T.Any],  #305 (line in Coconut source)
    items: _coconut.typing.Sequence[ConfigurationItem]  #306 (line in Coconut source)
    ) -> Either[TResponseError[T.Any], _coconut.typing.Sequence[T.Any]]:  #307 (line in Coconut source)
    _coconut_where_sections_0 = [item.section.x for item in items if (isinstance)(item.section, Just)]  #318 (line in Coconut source)
    _coconut_where_missing_0 = [section for section in _coconut_where_sections_0 if section not in config]  #319 (line in Coconut source)


    if _coconut_where_missing_0:  #309 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #309 (line in Coconut source)
                TResponseError(  #310 (line in Coconut source)
                    LSPErrorCodes.RequestFailed,  #311 (line in Coconut source)
                    f"No configuration for requested sections: {_coconut_where_missing_0}"))  #312 (line in Coconut source)
    return _coconut_tail_call_of(Right)([config[section] for section in _coconut_where_sections_0])  #316 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_settings)  #304 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def _respond(  #322 (line in Coconut source)
    context: SessionContext,  #323 (line in Coconut source)
    request: T.Any,  #324 (line in Coconut source)
    result: Either[TResponseError[T.Any], T.Any]  #325 (line in Coconut source)
    ) -> IO[T.Any]:  #326 (line in Coconut source)
    return _coconut_tail_call_of(sendIn)(context, TResponseMessage(request.id_, result))  #327 (line in Coconut source)


# What changes when messages arrive


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respond)  #322 (line in Coconut source)


if TYPE_CHECKING:  #333 (line in Coconut source)
    @_coconut_tco  #333 (line in Coconut source)
    def updateState(context: SessionContext, message: FromServerMessage[T.Any]) -> IO[T.Any]:  #333 (line in Coconut source)
        """
    updateState :: FromServerMessage -> Session ()
    """  #333 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, FromServerMess, 'FromServerMess', 2)  # type: _coconut_matched_fields  #338 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, FromServerMess, 'FromServerMess', 2)  # type: _coconut_matched_fields  #346 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, FromServerMess, 'FromServerMess', 2)  # type: _coconut_matched_fields  #358 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, FromServerMess, 'FromServerMess', 2)  # type: _coconut_matched_fields  #368 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, FromServerMess, 'FromServerMess', 2)  # type: _coconut_matched_fields  #380 (line in Coconut source)
        _coconut_case_item_8 = message  #338 (line in Coconut source)
        if _coconut.bool():  #338 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, FromServerMess)  #338 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_8))[0]  #338 (line in Coconut source)
            _coconut_case_note_0 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_8))[1]  #338 (line in Coconut source)
            return modifyIORef(  #338 (line in Coconut source)
                context.state,  #339 (line in Coconut source)
                lambda state: state._replace(  #340 (line in Coconut source)
                    curProgressSessions=_progress(  #341 (line in Coconut source)
                        state.curProgressSessions, _coconut_case_note_0.params.token, _coconut_case_note_0.params.value)))  #342 (line in Coconut source)
        _coconut_case_item_10 = message  #346 (line in Coconut source)
        if _coconut.bool():  #346 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, FromServerMess)  #346 (line in Coconut source)
            _coconut_case_item_11 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_10))[0]  #346 (line in Coconut source)
            _coconut_case_request_3 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_10))[1]  #346 (line in Coconut source)
            return modifyIORef(  #347 (line in Coconut source)
                context.state,  #348 (line in Coconut source)
                lambda state: state._replace(  #349 (line in Coconut source)
                    curDynCaps=frozendict({  #350 (line in Coconut source)
                            **state.curDynCaps,  #352 (line in Coconut source)
                            **{r.id_: r for r in _coconut_case_request_3.params.registrations}})))  #353 (line in Coconut source)
        _coconut_case_item_12 = message  #358 (line in Coconut source)
        if _coconut.bool():  #358 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, FromServerMess)  #358 (line in Coconut source)
            _coconut_case_item_13 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_12))[0]  #358 (line in Coconut source)
            _coconut_case_request_4 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_12))[1]  #358 (line in Coconut source)
            _coconut_where_gone_0 = [u.id_ for u in _coconut_case_request_4.params.unregisterations]  #367 (line in Coconut source)
            return modifyIORef(  #359 (line in Coconut source)
                context.state,  #360 (line in Coconut source)
                lambda state: state._replace(  #361 (line in Coconut source)
                    curDynCaps=frozendict(  #362 (line in Coconut source)
                        {i: r for i, r in state.curDynCaps.items() if i not in _coconut_where_gone_0})))  #363 (line in Coconut source)

        _coconut_case_item_14 = message  #368 (line in Coconut source)
        if _coconut.bool():  #368 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, FromServerMess)  #368 (line in Coconut source)
            _coconut_case_item_15 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_14))[0]  #368 (line in Coconut source)
            _coconut_case_note_1 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_14))[1]  #368 (line in Coconut source)
            return modifyIORef(  #369 (line in Coconut source)
                context.state,  #370 (line in Coconut source)
                lambda state: state._replace(  #371 (line in Coconut source)
                    curDiagnostics=frozendict({  #372 (line in Coconut source)
                            **state.curDiagnostics,  #374 (line in Coconut source)
                            toNormalizedUri(_coconut_case_note_1.params.uri): _coconut_case_note_1.params.diagnostics})))  #375 (line in Coconut source)
        _coconut_case_item_16 = message  #380 (line in Coconut source)
        if _coconut.bool():  #380 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, FromServerMess)  #380 (line in Coconut source)
            _coconut_case_item_17 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_16))[0]  #380 (line in Coconut source)
            _coconut_case_request_5 = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(_coconut_case_item_16))[1]  #380 (line in Coconut source)
            return applyWorkspaceEdit(context, _coconut_case_request_5.params)  #381 (line in Coconut source)
        return pure(())  #382 (line in Coconut source)


else:  #333 (line in Coconut source)
    @_coconut_tco  #333 (line in Coconut source)
    @_coconut_match_params('2 context, message', {"context": 'SessionContext', "message": 'FromServerMessage[T.Any]', "return": 'IO[T.Any]'})  #333 (line in Coconut source)
    def updateState(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #333 (line in Coconut source)
        """
    updateState :: FromServerMessage -> Session ()
    """  #333 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #333 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #333 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #333 (line in Coconut source)
        if not TYPE_CHECKING:  #333 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_sentinel  #333 (line in Coconut source)
        if not _coconut_match_check_3:  #338 (line in Coconut source)
            if not TYPE_CHECKING:  #338 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[1], FromServerMess if TYPE_CHECKING or _coconut_type(FromServerMess) is _coconut_type else _coconut_checkable(FromServerMess))) if _coconut_match_args_len == 2 else False  #338 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #338 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #338 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_args[0]  #338 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #338 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_21, FromServerMess if TYPE_CHECKING or _coconut_type(FromServerMess) is _coconut_type else _coconut_checkable(FromServerMess))):  #338 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_21, FromServerMess, 'FromServerMess', 2)  # type: _coconut_matched_fields  #338 (line in Coconut source)
                        if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_20[0] == SMethod_Progress):  #338 (line in Coconut source)
                            _coconut_match_set_name_note = _coconut_match_temp_20[1]  #338 (line in Coconut source)
                            if not _coconut_match_kwargs:  #338 (line in Coconut source)
                                _coconut_match_check_3 = True  #338 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #338 (line in Coconut source)
                            _coconut_match_check_3 = None  #338 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_21, FromServerMess, 'FromServerMess', 2, ())  #338 (line in Coconut source)
                if _coconut_match_check_3:  #338 (line in Coconut source)
                    context = _coconut_match_set_name_context  #338 (line in Coconut source)
                    note = _coconut_match_set_name_note  #338 (line in Coconut source)

                    return _coconut_tail_call_of(modifyIORef)(  #338 (line in Coconut source)
                        context.state,  #339 (line in Coconut source)
                        lambda state: state._replace(  #340 (line in Coconut source)
                            curProgressSessions=_progress(  #341 (line in Coconut source)
                                state.curProgressSessions, note.params.token, note.params.value)))  #342 (line in Coconut source)

        if not _coconut_match_check_3:  #346 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #346 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #346 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_args[0]  #346 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #346 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_22, FromServerMess if TYPE_CHECKING or _coconut_type(FromServerMess) is _coconut_type else _coconut_checkable(FromServerMess))):  #346 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, FromServerMess, 'FromServerMess', 2) if TYPE_CHECKING or _coconut_match_temp_20 is not _coconut_match_temp_22 else _coconut_match_temp_22  # type: _coconut_matched_fields  #346 (line in Coconut source)
                        if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_23[0] == SMethod_ClientRegisterCapability):  #346 (line in Coconut source)
                            _coconut_match_set_name_request = _coconut_match_temp_23[1]  #346 (line in Coconut source)
                            if not _coconut_match_kwargs:  #346 (line in Coconut source)
                                _coconut_match_check_3 = True  #346 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #346 (line in Coconut source)
                            _coconut_match_check_3 = None  #346 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_22, FromServerMess, 'FromServerMess', 2, ())  #346 (line in Coconut source)
                if _coconut_match_check_3:  #346 (line in Coconut source)
                    context = _coconut_match_set_name_context  #346 (line in Coconut source)
                    request = _coconut_match_set_name_request  #346 (line in Coconut source)

                    return _coconut_tail_call_of(modifyIORef)(  #347 (line in Coconut source)
                        context.state,  #348 (line in Coconut source)
                        lambda state: state._replace(  #349 (line in Coconut source)
                            curDynCaps=frozendict({  #350 (line in Coconut source)
                                    **state.curDynCaps,  #352 (line in Coconut source)
                                    **{r.id_: r for r in request.params.registrations}})))  #353 (line in Coconut source)

        if not _coconut_match_check_3:  #358 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #358 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #358 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_args[0]  #358 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #358 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_24, FromServerMess if TYPE_CHECKING or _coconut_type(FromServerMess) is _coconut_type else _coconut_checkable(FromServerMess))):  #358 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, FromServerMess, 'FromServerMess', 2) if TYPE_CHECKING or _coconut_match_temp_20 is not _coconut_match_temp_24 else _coconut_match_temp_24  # type: _coconut_matched_fields  #358 (line in Coconut source)
                        if (_coconut_match_temp_25 is not None) and (_coconut_match_temp_25[0] == SMethod_ClientUnregisterCapability):  #358 (line in Coconut source)
                            _coconut_match_set_name_request = _coconut_match_temp_25[1]  #358 (line in Coconut source)
                            if not _coconut_match_kwargs:  #358 (line in Coconut source)
                                _coconut_match_check_3 = True  #358 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #358 (line in Coconut source)
                            _coconut_match_check_3 = None  #358 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_24, FromServerMess, 'FromServerMess', 2, ())  #358 (line in Coconut source)
                if _coconut_match_check_3:  #358 (line in Coconut source)
                    context = _coconut_match_set_name_context  #358 (line in Coconut source)
                    request = _coconut_match_set_name_request  #358 (line in Coconut source)

                    _coconut_where_gone_0 = [u.id_ for u in request.params.unregisterations]  #367 (line in Coconut source)
                    return _coconut_tail_call_of(modifyIORef)(  #359 (line in Coconut source)
                        context.state,  #360 (line in Coconut source)
                        lambda state: state._replace(  #361 (line in Coconut source)
                            curDynCaps=frozendict(  #362 (line in Coconut source)
                                {i: r for i, r in state.curDynCaps.items() if i not in _coconut_where_gone_0})))  #363 (line in Coconut source)


        if not _coconut_match_check_3:  #368 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #368 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #368 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_args[0]  #368 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #368 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, FromServerMess if TYPE_CHECKING or _coconut_type(FromServerMess) is _coconut_type else _coconut_checkable(FromServerMess))):  #368 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, FromServerMess, 'FromServerMess', 2) if TYPE_CHECKING or _coconut_match_temp_20 is not _coconut_match_temp_26 else _coconut_match_temp_26  # type: _coconut_matched_fields  #368 (line in Coconut source)
                        if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_27[0] == SMethod_TextDocumentPublishDiagnostics):  #368 (line in Coconut source)
                            _coconut_match_set_name_note = _coconut_match_temp_27[1]  #368 (line in Coconut source)
                            if not _coconut_match_kwargs:  #368 (line in Coconut source)
                                _coconut_match_check_3 = True  #368 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #368 (line in Coconut source)
                            _coconut_match_check_3 = None  #368 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_26, FromServerMess, 'FromServerMess', 2, ())  #368 (line in Coconut source)
                if _coconut_match_check_3:  #368 (line in Coconut source)
                    context = _coconut_match_set_name_context  #368 (line in Coconut source)
                    note = _coconut_match_set_name_note  #368 (line in Coconut source)

                    return _coconut_tail_call_of(modifyIORef)(  #369 (line in Coconut source)
                        context.state,  #370 (line in Coconut source)
                        lambda state: state._replace(  #371 (line in Coconut source)
                            curDiagnostics=frozendict({  #372 (line in Coconut source)
                                    **state.curDiagnostics,  #374 (line in Coconut source)
                                    toNormalizedUri(note.params.uri): note.params.diagnostics})))  #375 (line in Coconut source)

        if not _coconut_match_check_3:  #380 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #380 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("context" not in _coconut_match_kwargs):  #380 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_args[0]  #380 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1]  #380 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_28, FromServerMess if TYPE_CHECKING or _coconut_type(FromServerMess) is _coconut_type else _coconut_checkable(FromServerMess))):  #380 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, FromServerMess, 'FromServerMess', 2) if TYPE_CHECKING or _coconut_match_temp_20 is not _coconut_match_temp_28 else _coconut_match_temp_28  # type: _coconut_matched_fields  #380 (line in Coconut source)
                        if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_29[0] == SMethod_WorkspaceApplyEdit):  #380 (line in Coconut source)
                            _coconut_match_set_name_request = _coconut_match_temp_29[1]  #380 (line in Coconut source)
                            if not _coconut_match_kwargs:  #380 (line in Coconut source)
                                _coconut_match_check_3 = True  #380 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #380 (line in Coconut source)
                            _coconut_match_check_3 = None  #380 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_28, FromServerMess, 'FromServerMess', 2, ())  #380 (line in Coconut source)
                if _coconut_match_check_3:  #380 (line in Coconut source)
                    context = _coconut_match_set_name_context  #380 (line in Coconut source)
                    request = _coconut_match_set_name_request  #380 (line in Coconut source)

                    return _coconut_tail_call_of(applyWorkspaceEdit)(context, request.params)  #381 (line in Coconut source)

        if not _coconut_match_check_3:  #382 (line in Coconut source)
            if _coconut_match_args_len == 2:  #382 (line in Coconut source)
                if not _coconut_match_kwargs:  #382 (line in Coconut source)
                    _coconut_match_check_3 = True  #382 (line in Coconut source)
            if _coconut_match_check_3:  #382 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #382 (line in Coconut source)



        if not _coconut_match_check_3:  #333 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def updateState', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #333 (line in Coconut source)




def _progress(  #385 (line in Coconut source)
    sessions: T.FrozenSet[ProgressToken],  #386 (line in Coconut source)
    token: ProgressToken,  #387 (line in Coconut source)
    value: Value  #388 (line in Coconut source)
    ) -> T.FrozenSet[ProgressToken]:  #389 (line in Coconut source)
    return (sessions | _coconut.frozenset([token])  #390 (line in Coconut source)
        if isJust(preview(workDoneProgressBegin, value))  #391 (line in Coconut source)
        else sessions - _coconut.frozenset([token])  #392 (line in Coconut source)
        if isJust(preview(workDoneProgressEnd, value))  #393 (line in Coconut source)
        else sessions)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_progress)  #385 (line in Coconut source)


@do  #398 (line in Coconut source)
@_coconut_lazy_annotated  #399 (line in Coconut source)
async def applyWorkspaceEdit(  #399 (line in Coconut source)
    context: SessionContext,  #400 (line in Coconut source)
    params: ApplyWorkspaceEditParams  #401 (line in Coconut source)
    ) -> IO[T.Any]:  #402 (line in Coconut source)
    """
    Makes the changes that the server wants, and tells it that they were made,
    with a new version of each document.
    """  #406 (line in Coconut source)
    edit = params.edit  #407 (line in Coconut source)
    changes = fromMaybeNone(edit.documentChanges)  #408 (line in Coconut source)
    if changes is None and (isinstance)(edit.changes, Nothing):  #409 (line in Coconut source)
        return throwIO(  #410 (line in Coconut source)
            ValueError("WorkspaceEdit contains neither documentChanges nor changes!"))  #411 (line in Coconut source)
    await mapM_(  #413 (line in Coconut source)
        _coconut_partial(_open_if_needed, context),  #414 (line in Coconut source)
        list(fromMaybe(_coconut_frozendict(), edit.changes))  #415 (line in Coconut source)
        if changes is None  #416 (line in Coconut source)
        else [  #417 (line in Coconut source)
            documentChangeUri(change)  #418 (line in Coconut source)
            for change in changes  #419 (line in Coconut source)
            if not (isinstance)(change, CreateFile)])  #420 (line in Coconut source)
    vfs = (await readIORef(context.state)).vfs  #423 (line in Coconut source)
    notes = (  #424 (line in Coconut source)
        _changes_to_edits(vfs, fromMaybe(_coconut_frozendict(), edit.changes))  #425 (line in Coconut source)
        if changes is None  #426 (line in Coconut source)
        else _document_changes(vfs, changes))  #427 (line in Coconut source)
    logs, changed = changeFromServerVFS(params, vfs)  #429 (line in Coconut source)
    bad = [log.getMsg for log in logs if log.getSeverity == Severity.Error]  #430 (line in Coconut source)
    if bad:  #431 (line in Coconut source)
        return throwIO(ValueError(f"{bad}"))  #432 (line in Coconut source)
    await modifyIORef(context.state, _coconut.operator.methodcaller("_replace", vfs=changed))  #433 (line in Coconut source)
    merged = [  #434 (line in Coconut source)
        T.cast(T.Any, DidChangeTextDocumentParams)(  #435 (line in Coconut source)
            note.textDocument, [c for n in group for c in n.contentChanges])  #436 (line in Coconut source)
        for group in groupBy(lambda a, b: a.textDocument == b.textDocument, notes)  #438 (line in Coconut source)
        for note in group[:1]]  #439 (line in Coconut source)
    await mapM_(  #441 (line in Coconut source)
        lambda note: sendIn(  #442 (line in Coconut source)
            context, TNotificationMessage(SMethod_TextDocumentDidChange, note)),  #443 (line in Coconut source)
        merged)  #445 (line in Coconut source)
    return modifyIORef(  #447 (line in Coconut source)
        context.state,  #448 (line in Coconut source)
        lambda state: state._replace(vfs=reduce(_with_version, merged, state.vfs)))  #449 (line in Coconut source)



def documentChangeUri(change: DocumentChange) -> Uri:  #453 (line in Coconut source)
    """
    documentChangeUri :: DocumentChange -> Uri
    """  #456 (line in Coconut source)
    return (  #457 (line in Coconut source)
        change.textDocument.uri  #458 (line in Coconut source)
        if (isinstance)(change, TextDocumentEdit)  #459 (line in Coconut source)
        else change.oldUri  #460 (line in Coconut source)
        if (isinstance)(change, RenameFile)  #461 (line in Coconut source)
        else change.uri)  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(documentChangeUri)  #453 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def _with_version(vfs: VFS, note: DidChangeTextDocumentParams) -> VFS:  #466 (line in Coconut source)
    _coconut_where_uri_0 = toNormalizedUri(note.textDocument.uri)  #481 (line in Coconut source)
    _coconut_where_file_0 = vfs.vfsMap.get(_coconut_where_uri_0)  #482 (line in Coconut source)


    if (isinstance)(_coconut_where_file_0, VirtualFile):  #478 (line in Coconut source)
        return _coconut_tail_call_of(VFS)(  #467 (line in Coconut source)
                frozendict({  #468 (line in Coconut source)
                        **vfs.vfsMap,  #470 (line in Coconut source)
                        _coconut_where_uri_0: _coconut_where_file_0._replace(  #471 (line in Coconut source)
                            lsp_version=note.textDocument.version,  #472 (line in Coconut source)
                            file_version=_coconut_where_file_0.file_version + 1)}))  #473 (line in Coconut source)
    return vfs  #478 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_version)  #466 (line in Coconut source)


def _version_of(vfs: VFS, uri: Uri) -> int:  #485 (line in Coconut source)
    _coconut_where_file_1 = vfs.vfsMap.get(toNormalizedUri(uri))  #487 (line in Coconut source)


    return _coconut_where_file_1.lsp_version if (isinstance)(_coconut_where_file_1, VirtualFile) else 0  #486 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_version_of)  #485 (line in Coconut source)


def _document_changes(  #490 (line in Coconut source)
    vfs: VFS,  #491 (line in Coconut source)
    changes: _coconut.typing.Sequence[DocumentChange]  #492 (line in Coconut source)
    ) -> T.List[DidChangeTextDocumentParams]:  #493 (line in Coconut source)
    """What tells the server about changes of documents that have versions."""  #494 (line in Coconut source)
    return [  #495 (line in Coconut source)
        DidChangeTextDocumentParams(  #496 (line in Coconut source)
            VersionedTextDocumentIdentifier(  #497 (line in Coconut source)
                change.textDocument.uri, _version_of(vfs, change.textDocument.uri) + 1), [  #498 (line in Coconut source)
                TextDocumentContentChangePartial(edit.range_, edit.newText)  #501 (line in Coconut source)
                for edit in change.edits])  #502 (line in Coconut source)
        for change in changes  #505 (line in Coconut source)
        if (isinstance)(change, TextDocumentEdit)  #506 (line in Coconut source)
        if change.textDocument.version is not None]  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document_changes)  #490 (line in Coconut source)


def _changes_to_edits(  #511 (line in Coconut source)
    vfs: VFS,  #512 (line in Coconut source)
    changes: T.Mapping[Uri, _coconut.typing.Sequence[TextEdit]]  #513 (line in Coconut source)
    ) -> T.List[DidChangeTextDocumentParams]:  #514 (line in Coconut source)
    """The same for edits without versions, which get one for each edit."""  #515 (line in Coconut source)
    return [  #516 (line in Coconut source)
        DidChangeTextDocumentParams(  #517 (line in Coconut source)
            VersionedTextDocumentIdentifier(uri, version),  #518 (line in Coconut source)
            [TextDocumentContentChangePartial(edit.range_, edit.newText),])  #519 (line in Coconut source)
        for uri, edits in changes.items()  #521 (line in Coconut source)
        for version, edit in enumerate(reversed(edits), _version_of(vfs, uri) + 1)]  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changes_to_edits)  #511 (line in Coconut source)


@do  #526 (line in Coconut source)
@_coconut_lazy_annotated  #527 (line in Coconut source)
async def _open_if_needed(context: SessionContext, uri: Uri) -> IO[T.Any]:  #527 (line in Coconut source)
    state = await readIORef(context.state)  #528 (line in Coconut source)
    if toNormalizedUri(uri) in state.vfs.vfsMap:  #529 (line in Coconut source)
        return pure(())  #530 (line in Coconut source)
    params = DidOpenTextDocumentParams(  #531 (line in Coconut source)
        TextDocumentItem(uri, "", 0, _read_text(fromJust(uriToFilePath(uri)))))  #532 (line in Coconut source)
    await sendIn(context, TNotificationMessage(SMethod_TextDocumentDidOpen, params))  #534 (line in Coconut source)
    return modifyIORef(context.state, changingVFS(openVFS, params))  #535 (line in Coconut source)



def _read_text(path: str) -> str:  #538 (line in Coconut source)
    with open(path, encoding="utf-8", newline="") as file:  #539 (line in Coconut source)
        return file.read()  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_text)  #538 (line in Coconut source)


def changingVFS(  #543 (line in Coconut source)
    change: _coconut.typing.Callable[[T.Any, VFS], (_coconut.typing.Tuple[T.Any, VFS])],  #544 (line in Coconut source)
    params: T.Any) -> _coconut.typing.Callable[[SessionState], SessionState]:  #545 (line in Coconut source)
    return lambda state: state._replace(vfs=change(params, state.vfs)[1])  #547 (line in Coconut source)


# Parsing


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changingVFS)  #543 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def satisfyMaybe(pred: _coconut.typing.Callable[[FromServerMessage[T.Any]], Maybe[T.Any]]) -> Session[T.Any]:  #553 (line in Coconut source)
    """
    satisfyMaybe :: (FromServerMessage -> Maybe a) -> Session a
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(withContext)(  #557 (line in Coconut source)
        lambda context: (bind)(_receive(context),  #558 (line in Coconut source)
            (lambda message:  #559 (line in Coconut source)
            (seqM)(  #562 (line in Coconut source)
            modifyIORef(  #559 (line in Coconut source)
                context.state, _coconut.operator.methodcaller("_replace", lastReceivedMessage=Just(message))),  #560 (line in Coconut source)
            maybe(  #562 (line in Coconut source)
                throwIO(_Mismatch("")),  #563 (line in Coconut source)
                lambda x: (seqM)(logMsg(context, "<-- ", message), pure(x)),  #564 (line in Coconut source)
                pred(message))))))  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfyMaybe)  #553 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def named(name: str, session: Session[T.Any]) -> Session[T.Any]:  #571 (line in Coconut source)
    """Says what a session looks for, for the error if that isn't there."""  #572 (line in Coconut source)
    return _coconut_tail_call_of(withContext)(  #573 (line in Coconut source)
        lambda context: _rescued(  #574 (line in Coconut source)
            _Mismatch,  #575 (line in Coconut source)
            lambda exc: throwIO(exc if str(exc) else _Mismatch(name)),  #576 (line in Coconut source)
            runIn(context, session)))  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(named)  #571 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def withTimeout(seconds: float, session: T.Any) -> Session[T.Any]:  #582 (line in Coconut source)
    """
    withTimeout :: Int -> Session a -> Session a
    -- gives a session so many seconds for all of its messages, rather than each
    """  #586 (line in Coconut source)
    return _coconut_tail_call_of(withContext)(  #587 (line in Coconut source)
        lambda context: (bind)(readIORef(context.state),  #588 (line in Coconut source)
            (lambda before:  #589 (line in Coconut source)
            (seqM)(  #593 (line in Coconut source)
            modifyIORef(  #589 (line in Coconut source)
                context.state,  #590 (line in Coconut source)
                _coconut.operator.methodcaller("_replace", deadline=Just(_time.monotonic() + seconds))),  #591 (line in Coconut source)
            finally_(  #593 (line in Coconut source)
                runIn(context, session),  #594 (line in Coconut source)
                modifyIORef(context.state, _coconut.operator.methodcaller("_replace", deadline=before.deadline)))))))  #595 (line in Coconut source)


# Sending


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTimeout)  #582 (line in Coconut source)


@_coconut_tco  #604 (line in Coconut source)
def sendIn(context: SessionContext, message: T.Any) -> IO[T.Any]:  #604 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(logMsg(context, "--> ", message), _rescued(  #605 (line in Coconut source)
        (OSError, ValueError),  #606 (line in Coconut source)
        lambda exc: throwIO(MessageSendError(message, exc)),  #607 (line in Coconut source)
        (seqM)(  #609 (line in Coconut source)
        hPut(context.serverIn, prependHeader(encode(message))),  #608 (line in Coconut source)
        hFlush(context.serverIn))))  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendIn)  #604 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def sendMessage(message: T.Any) -> Session[T.Any]:  #613 (line in Coconut source)
    """
    sendMessage :: ToJSON a => a -> Session ()
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of(withContext)(_coconut_complex_partial(sendIn, {1: message}, 2, ()))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMessage)  #613 (line in Coconut source)


@_coconut_tco  #620 (line in Coconut source)
def logMsg(context: SessionContext, arrow: str, message: T.Any) -> IO[T.Any]:  #620 (line in Coconut source)
    """Prints a message, if the configuration says to."""  #621 (line in Coconut source)
    if (context.config.logMessages):  #623 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: print(_shown(context.config.logColor, arrow, message)))  #622 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logMsg)  #620 (line in Coconut source)


def _shown(color: bool, arrow: str, message: T.Any) -> str:  #627 (line in Coconut source)
    _coconut_where_start_0, _coconut_where_end_0 = ((  #629 (line in Coconut source)
            setSGRCode([  #631 (line in Coconut source)
                    SetColor(  #633 (line in Coconut source)
                        Foreground(),  #634 (line in Coconut source)
                        Dull(),  #635 (line in Coconut source)
                        Magenta() if arrow == "<-- " else Cyan()),]),  #636 (line in Coconut source)
            setSGRCode([Reset(),]))  #640 (line in Coconut source)
        if color  #642 (line in Coconut source)
        else ("", ""))  #643 (line in Coconut source)


    # Running


    return _coconut_where_start_0 + arrow + encodePretty(message).decode() + _coconut_where_end_0  #628 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #627 (line in Coconut source)


@_coconut_tco  #650 (line in Coconut source)
def getNextMessage(handle: T.Any) -> IO[bytes]:  #650 (line in Coconut source)
    """
    getNextMessage :: Handle -> IO ByteString
    """  #653 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_content_length(handle, nothing), _coconut_lambda_partial(maybe,  #654 (line in Coconut source)
        throwIO(NoContentLengthHeader()),  #655 (line in Coconut source)
        lambda size: hGet(handle, size)))  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getNextMessage)  #650 (line in Coconut source)


@_coconut_tco  #660 (line in Coconut source)
def _content_length(handle: T.Any, found: Maybe[int]) -> IO[Maybe[int]]:  #660 (line in Coconut source)
    """How long the message is after the headers, up to an empty line."""  #661 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_rescued(  #662 (line in Coconut source)
        Exception,  #663 (line in Coconut source)
        lambda _: throwIO(UnexpectedServerTermination()),  #664 (line in Coconut source)
        hGetLine(handle)),  #665 (line in Coconut source)
        (lambda line: pure(found)  #667 (line in Coconut source)
        if not line.strip()  #668 (line in Coconut source)
        else _content_length(  #669 (line in Coconut source)
            handle,  #670 (line in Coconut source)
            Just(int(line.split(b":")[1]))  #671 (line in Coconut source)
            if line.startswith(b"Content-Length:")  #672 (line in Coconut source)
            else found)))  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content_length)  #660 (line in Coconut source)


@_coconut_tco  #678 (line in Coconut source)
def _listen(handle: T.Any, context: SessionContext) -> IO[T.Any]:  #678 (line in Coconut source)
    """Decodes the server's messages, until it says that it has shut down."""  #679 (line in Coconut source)
    return _coconut_tail_call_of((bind))(try_(  #680 (line in Coconut source)
        (bind)(getNextMessage(handle),  #681 (line in Coconut source)
            (lambda message: modifyMVar(  #682 (line in Coconut source)
                context.requestMap, _coconut_base_compose(_coconut_partial(_decode, message), (_coconut_lambda_partial(either,  #683 (line in Coconut source)
                    lambda problem: throwIO(  #684 (line in Coconut source)
                        ValueError(f"Error decoding {message.decode()}: {problem}")),  #685 (line in Coconut source)
                    IO.__pure__), 0, False))))))  #687 (line in Coconut source)
        , (lambda arrived: (seqM)(writeChan(context.messageChan, arrived), (  #692 (line in Coconut source)
            pure(()) if (isinstance)(arrived, Left)  #693 (line in Coconut source)
            or _is_shutdown(arrived.x)  #694 (line in Coconut source)
            else _listen(handle, context)))))  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listen)  #678 (line in Coconut source)


if TYPE_CHECKING:  #700 (line in Coconut source)
    def _is_shutdown(message: FromServerMessage[T.Any]) -> bool:  #700 (line in Coconut source)

        _coconut_case_fields_15 = _coconut_match_fields(None, FromServerRsp, 'FromServerRsp', 2)  # type: _coconut_matched_fields  #702 (line in Coconut source)
        if _coconut.isinstance(message, FromServerRsp):  #702 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(FromServerRsp)(message))[0]  #702 (line in Coconut source)
            return m == SMethod_Shutdown  #702 (line in Coconut source)
        return False  #703 (line in Coconut source)


else:  #700 (line in Coconut source)
    @_coconut_match_params('1 message', {"message": 'FromServerMessage[T.Any]', "return": 'bool'})  #700 (line in Coconut source)
    def _is_shutdown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #700 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #700 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #700 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #700 (line in Coconut source)
        if not _coconut_match_check_4:  #702 (line in Coconut source)
            if _coconut_match_args_len == 1:  #702 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #702 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, FromServerRsp if TYPE_CHECKING or _coconut_type(FromServerRsp) is _coconut_type else _coconut_checkable(FromServerRsp)):  #702 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, FromServerRsp, 'FromServerRsp', 2)  # type: _coconut_matched_fields  #702 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #702 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_31[0]  #702 (line in Coconut source)
                        if not _coconut_match_kwargs:  #702 (line in Coconut source)
                            _coconut_match_check_4 = True  #702 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #702 (line in Coconut source)
                        _coconut_match_check_4 = None  #702 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_30, FromServerRsp, 'FromServerRsp', 2, ())  #702 (line in Coconut source)
            if _coconut_match_check_4:  #702 (line in Coconut source)
                m = _coconut_match_set_name_m  #702 (line in Coconut source)

                return m == SMethod_Shutdown  #702 (line in Coconut source)

        if not _coconut_match_check_4:  #703 (line in Coconut source)
            if _coconut_match_args_len == 1:  #703 (line in Coconut source)
                if not _coconut_match_kwargs:  #703 (line in Coconut source)
                    _coconut_match_check_4 = True  #703 (line in Coconut source)
            if _coconut_match_check_4:  #703 (line in Coconut source)

                return False  #703 (line in Coconut source)



        if not _coconut_match_check_4:  #700 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_shutdown', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #700 (line in Coconut source)




@_coconut_tco  #706 (line in Coconut source)
def _decode(  #706 (line in Coconut source)
    message: bytes,  #707 (line in Coconut source)
    requests: T.Mapping[LspId, _Method]  #708 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[T.Mapping[LspId, _Method], FromServerMessage[_Method]])]:  #709 (line in Coconut source)
    return _coconut_tail_call_of(eitherDecode(Value, message).__bind__(  #710 (line in Coconut source)
        _coconut_lambda_partial(parseServerMessage,  #711 (line in Coconut source)
            lambda i: Just((requests[i], requests[i])) if i in requests else nothing)  #712 (line in Coconut source)
        ).__fmap__)(lambda found: (_answered(found, requests), found))  #714 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #706 (line in Coconut source)


if TYPE_CHECKING:  #717 (line in Coconut source)
    @_coconut_tco  #717 (line in Coconut source)
    def _answered(message: FromServerMessage[_Method], requests: T.Mapping[LspId, _Method]) -> T.Mapping[LspId, _Method]:  #717 (line in Coconut source)

        _coconut_case_fields_16 = _coconut_match_fields(None, FromServerRsp, 'FromServerRsp', 2)  # type: _coconut_matched_fields  #722 (line in Coconut source)
        if _coconut.isinstance(message, FromServerRsp):  #722 (line in Coconut source)
            response = _coconut.data_fields_tuple(_coconut.fields_of(FromServerRsp)(message))[1]  #722 (line in Coconut source)
            return frozendict({i: m for i, m in requests.items() if i != response.id_})  #723 (line in Coconut source)
        return requests  #724 (line in Coconut source)


else:  #717 (line in Coconut source)
    @_coconut_tco  #717 (line in Coconut source)
    @_coconut_match_params('1 message, requests', {"message": 'FromServerMessage[_Method]', "requests": 'T.Mapping[LspId, _Method]', "return": 'T.Mapping[LspId, _Method]'})  #717 (line in Coconut source)
    def _answered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #717 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #717 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #717 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #717 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #717 (line in Coconut source)
        if not _coconut_match_check_5:  #722 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #722 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("requests" in _coconut_match_kwargs)):  #722 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #722 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("requests")  #722 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, FromServerRsp if TYPE_CHECKING or _coconut_type(FromServerRsp) is _coconut_type else _coconut_checkable(FromServerRsp)):  #722 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, FromServerRsp, 'FromServerRsp', 2)  # type: _coconut_matched_fields  #722 (line in Coconut source)
                    _coconut_match_set_name_requests = _coconut_match_temp_33  #722 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #722 (line in Coconut source)
                        _coconut_match_set_name_response = _coconut_match_temp_34[1]  #722 (line in Coconut source)
                        if not _coconut_match_kwargs:  #722 (line in Coconut source)
                            _coconut_match_check_5 = True  #722 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #722 (line in Coconut source)
                        _coconut_match_check_5 = None  #722 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_32, FromServerRsp, 'FromServerRsp', 2, ())  #722 (line in Coconut source)
            if _coconut_match_check_5:  #722 (line in Coconut source)
                response = _coconut_match_set_name_response  #722 (line in Coconut source)
                requests = _coconut_match_set_name_requests  #722 (line in Coconut source)

                return _coconut_tail_call_of(frozendict)({i: m for i, m in requests.items() if i != response.id_})  #723 (line in Coconut source)

        if not _coconut_match_check_5:  #724 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #724 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("requests" in _coconut_match_kwargs)):  #724 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("requests")  #724 (line in Coconut source)
                _coconut_match_set_name_requests = _coconut_match_temp_35  #724 (line in Coconut source)
                if not _coconut_match_kwargs:  #724 (line in Coconut source)
                    _coconut_match_check_5 = True  #724 (line in Coconut source)
            if _coconut_match_check_5:  #724 (line in Coconut source)
                requests = _coconut_match_set_name_requests  #724 (line in Coconut source)

                return requests  #724 (line in Coconut source)



        if not _coconut_match_check_5:  #717 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _answered', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #717 (line in Coconut source)




@do  #727 (line in Coconut source)
@_coconut_lazy_annotated  #728 (line in Coconut source)
async def runSession_(  #728 (line in Coconut source)
    serverIn: T.Any,  #729 (line in Coconut source)
    serverOut: T.Any,  #730 (line in Coconut source)
    process: Maybe[ProcessHandle],  #731 (line in Coconut source)
    config: SessionConfig,  #732 (line in Coconut source)
    caps: ClientCapabilities,  #733 (line in Coconut source)
    rootDir: str,  #734 (line in Coconut source)
    exitServer: Session[T.Any],  #735 (line in Coconut source)
    session: T.Any  #736 (line in Coconut source)
    ) -> IO[T.Any]:  #737 (line in Coconut source)
    """
    runSession' :: Handle -> Handle -> Maybe ProcessHandle -> (Handle -> SessionContext -> IO ()) -> SessionConfig -> ClientCapabilities -> FilePath -> Session () -> Session a -> IO a
    """  #740 (line in Coconut source)
    context = SessionContext(  #741 (line in Coconut source)
        serverIn,  #742 (line in Coconut source)
        await canonicalizePath(rootDir),  #743 (line in Coconut source)
        await newChan,  #744 (line in Coconut source)
        await newMVar(T.cast(T.Any, _coconut_frozendict())),  #745 (line in Coconut source)
        await newEmptyMVar,  #746 (line in Coconut source)
        config,  #747 (line in Coconut source)
        caps,  #748 (line in Coconut source)
        await newIORef(  #749 (line in Coconut source)
            SessionState(  #750 (line in Coconut source)
                curLspConfig=config.lspConfig,  #751 (line in Coconut source)
                ignoringLogNotifications=config.ignoreLogNotifications,  #752 (line in Coconut source)
                ignoringConfigurationRequests=config.ignoreConfigurationRequests,  #753 (line in Coconut source)
                ignoringRegistrationRequests=config.ignoreRegistrationRequests)))  #754 (line in Coconut source)
    await forkIO(_listen(serverOut, context))  #758 (line in Coconut source)
    exiting = timeout(int(config.messageTimeout * 1000000), runIn(context, exitServer))  #759 (line in Coconut source)
    running = _rescued(  #760 (line in Coconut source)
        _Mismatch,  #761 (line in Coconut source)
        lambda exc: (bind)(readIORef(context.state),  #762 (line in Coconut source)
            (lambda state: throwIO(  #763 (line in Coconut source)
                UnexpectedMessage(str(exc), fromMaybeNone(state.lastReceivedMessage))))),  #764 (line in Coconut source)
        runIn(context, session))  #767 (line in Coconut source)
    return finally_(  #769 (line in Coconut source)
        # (what went wrong first is what's worth knowing)
        (bind)(onException(running, try_(exiting, SessionException)),  #771 (line in Coconut source)
            (lambda x: (seqM)(exiting, pure(x)))),  #772 (line in Coconut source)
        maybe(  #774 (line in Coconut source)
            pure(()),  #775 (line in Coconut source)
            lambda found:  #776 (line in Coconut source)
            (seqM)(  #779 (line in Coconut source)
            timeout(  #776 (line in Coconut source)
                int(config.messageTimeout * 1000000), waitForProcess(found)),  #777 (line in Coconut source)
            cleanupProcess((Just(serverIn), Just(serverOut), nothing, found))),  #779 (line in Coconut source)
            process))  #780 (line in Coconut source)



__all__ = [  #785 (line in Coconut source)
    "applyWorkspaceEdit",  #786 (line in Coconut source)
    "changingVFS",  #787 (line in Coconut source)
    "defaultConfig",  #788 (line in Coconut source)
    "documentChangeUri",  #789 (line in Coconut source)
    "getNextMessage",  #790 (line in Coconut source)
    "gets",  #791 (line in Coconut source)
    "liftSession",  #792 (line in Coconut source)
    "logMsg",  #793 (line in Coconut source)
    "modifyState",  #794 (line in Coconut source)
    "named",  #795 (line in Coconut source)
    "runIn",  #796 (line in Coconut source)
    "runSession_",  #797 (line in Coconut source)
    "satisfyMaybe",  #798 (line in Coconut source)
    "sendIn",  #799 (line in Coconut source)
    "sendMessage",  #800 (line in Coconut source)
    "Session",  #801 (line in Coconut source)
    "SessionConfig",  #802 (line in Coconut source)
    "SessionContext",  #803 (line in Coconut source)
    "SessionState",  #804 (line in Coconut source)
    "updateState",  #805 (line in Coconut source)
    "withContext",  #806 (line in Coconut source)
    "withTimeout"]  #807 (line in Coconut source)
