#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd9ffb0f6

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Language/LSP/Server/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Server.Core: what a server is made of (handlers for the client's
messages, and options), and what the handlers can do, in LspM or any monad
over it: send messages, and ask for documents, settings, and the client's
capabilities.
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import ByType  #10 (line in Coconut source)
from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import liftIO  #10 (line in Coconut source)
from prelude.base.classes import noInstance  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.classes import seqM  #10 (line in Coconut source)
from prelude.base.foldable import mapM_  #11 (line in Coconut source)
from prelude.base.instances import defines  #12 (line in Coconut source)
from prelude.base.instances import method  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Control.Concurrent.Extra import Barrier  #26 (line in Coconut source)
from prelude.Control.Concurrent.Extra import waitBarrier  #26 (line in Coconut source)
from prelude.Control.Concurrent.Extra import waitBarrierMaybe  #26 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #27 (line in Coconut source)
from prelude.Control.Monad.Newtype import TransNewtype  #28 (line in Coconut source)
from prelude.Control.Monad.Reader import ReaderT  #29 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #29 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #29 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #30 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #30 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #30 (line in Coconut source)
from prelude.Control.Monad.STM import stateTVar  #30 (line in Coconut source)
from prelude.Data.Aeson import Value  #36 (line in Coconut source)
from prelude.Data.Aeson import encode  #36 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #37 (line in Coconut source)
from prelude.Data.Maybe import isJust  #37 (line in Coconut source)
from prelude.Data.Maybe import maybeToList  #37 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #38 (line in Coconut source)
from prelude.Language.LSP.Diagnostics import DiagnosticsBySource  #39 (line in Coconut source)
from prelude.Language.LSP.Diagnostics import DiagnosticStore  #39 (line in Coconut source)
from prelude.Language.LSP.Diagnostics import flushBySource  #39 (line in Coconut source)
from prelude.Language.LSP.Diagnostics import flushBySourceAndUri  #39 (line in Coconut source)
from prelude.Language.LSP.Diagnostics import getDiagnosticParamsFor  #39 (line in Coconut source)
from prelude.Language.LSP.Diagnostics import updateDiagnostics  #39 (line in Coconut source)
from prelude.Language.LSP.LogAction import LogAction  #47 (line in Coconut source)
from prelude.Language.LSP.LogAction import Severity  #47 (line in Coconut source)
from prelude.Language.LSP.LogAction import WithSeverity  #47 (line in Coconut source)
from prelude.Language.LSP.Protocol.Capabilities import clientCapability  #48 (line in Coconut source)
from prelude.Language.LSP.Protocol.Capabilities import dynamicRegistrationSupported  #48 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Message")  # NOQA (every kind of message)  #52 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import *  # NOQA (every kind of message)  #52 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every kind of message)  #52 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import ClientCapabilities  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import CodeActionKind  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import ConfigurationItem  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import ConfigurationParams  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import FileOperationRegistrationOptions  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import InitializeParams  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import NormalizedUri  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import PublishDiagnosticsParams  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import RegistrationParams  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import ServerInfo  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import TextDocumentEdit  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import TextDocumentIdentifier  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import TextDocumentSyncOptions  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import UnregistrationParams  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import VersionedTextDocumentIdentifier  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import WorkspaceEdit  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import WorkspaceFolder  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import fromNormalizedUri  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import toNormalizedUri  #53 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import uriToFilePath  #53 (line in Coconut source)
from prelude.Language.LSP.VFS import VFS  #75 (line in Coconut source)
from prelude.Language.LSP.VFS import VirtualFile  #75 (line in Coconut source)
from prelude.Language.LSP.VFS import VfsLog  #75 (line in Coconut source)
from prelude.Language.LSP.VFS import persistFileVFS  #75 (line in Coconut source)


class _coconut_union_LspCoreLog(_coconut.union_base):  #78 (line in Coconut source)
    """
    data LspCoreLog = ...
    """  #81 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    if TYPE_CHECKING:  #78 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NewConfig], _coconut.typing.Type[ConfigurationParseError], _coconut.typing.Type[ConfigurationNotSupported], _coconut.typing.Type[BadConfigurationResponse], _coconut.typing.Type[WrongConfigSections], _coconut.typing.Type[CantRegister]], ...]]'  #78 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LspCoreLog]]'  #78 (line in Coconut source)
    else:  #78 (line in Coconut source)
        _coconut_union_variants = ('NewConfig', 'ConfigurationParseError', 'ConfigurationNotSupported', 'BadConfigurationResponse', 'WrongConfigSections', 'CantRegister')  #78 (line in Coconut source)

    if TYPE_CHECKING:  #90 (line in Coconut source)
        def __pretty__(self: LspCoreLog) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #90 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #90 (line in Coconut source)
                if _coconut.isinstance(self, NewConfig) or _coconut.isinstance(self, ConfigurationParseError) or _coconut.isinstance(self, ConfigurationNotSupported) or _coconut.isinstance(self, BadConfigurationResponse) or _coconut.isinstance(self, WrongConfigSections) or _coconut.isinstance(self, CantRegister):  #90 (line in Coconut source)
                    pass  #90 (line in Coconut source)
                else:  #90 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #90 (line in Coconut source)
            if _coconut.isinstance(self, NewConfig):  #92 (line in Coconut source)
                _coconut_case_config_0 = self.config  #92 (line in Coconut source)
                return f"LSP: set new config: {encode(_coconut_case_config_0).decode()}"  #92 (line in Coconut source)
            if _coconut.isinstance(self, ConfigurationParseError):  #93 (line in Coconut source)
                _coconut_case_config_1 = self.config  #93 (line in Coconut source)
                _coconut_case_problem_0 = self.problem  #93 (line in Coconut source)
                return f"LSP: configuration parse error: {_coconut_case_problem_0} when parsing {encode(_coconut_case_config_1).decode()}"  #94 (line in Coconut source)
            if _coconut.isinstance(self, ConfigurationNotSupported):  #95 (line in Coconut source)
                return "LSP: not requesting configuration since the client does not support workspace/configuration"  #96 (line in Coconut source)
            if _coconut.isinstance(self, BadConfigurationResponse):  #97 (line in Coconut source)
                _coconut_case_problem_1 = self.problem  #97 (line in Coconut source)
                return f"LSP: error when requesting configuration: {_coconut_case_problem_1.message}"  #98 (line in Coconut source)
            if _coconut.isinstance(self, WrongConfigSections):  #99 (line in Coconut source)
                sections = self.sections  #99 (line in Coconut source)
                return f"LSP: expected only one configuration section, got: {encode(sections).decode()}"  #100 (line in Coconut source)
            if _coconut.isinstance(self, CantRegister):  #101 (line in Coconut source)
                m = self.method  #101 (line in Coconut source)
                return f"LSP: can't register dynamically for: {m.method}"  #101 (line in Coconut source)


            # Handlers

            raise _coconut.NotImplementedError  #90 (line in Coconut source)
    else:  #90 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #90 (line in Coconut source)
        def __pretty__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #90 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #90 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
            if not _coconut_match_check_0:  #92 (line in Coconut source)
                if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #92 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, NewConfig if TYPE_CHECKING or _coconut_type(NewConfig) is _coconut_type else _coconut_checkable(NewConfig)):  #92 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is NewConfig and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, NewConfig, 'NewConfig', 1)  #92 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #92 (line in Coconut source)
                            _coconut_match_set_name_config = _coconut_match_temp_1[0]  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_0 = True  #92 (line in Coconut source)
                if _coconut_match_check_0:  #92 (line in Coconut source)
                    config = _coconut_match_set_name_config  #92 (line in Coconut source)

                    return f"LSP: set new config: {encode(config).decode()}"  #92 (line in Coconut source)

            if not _coconut_match_check_0:  #93 (line in Coconut source)
                if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #93 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, ConfigurationParseError if TYPE_CHECKING or _coconut_type(ConfigurationParseError) is _coconut_type else _coconut_checkable(ConfigurationParseError)):  #93 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is ConfigurationParseError and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, ConfigurationParseError, 'ConfigurationParseError', 2)  #93 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #93 (line in Coconut source)
                            _coconut_match_set_name_config = _coconut_match_temp_3[0]  #93 (line in Coconut source)
                            _coconut_match_set_name_problem = _coconut_match_temp_3[1]  #93 (line in Coconut source)
                            if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                _coconut_match_check_0 = True  #93 (line in Coconut source)
                if _coconut_match_check_0:  #93 (line in Coconut source)
                    config = _coconut_match_set_name_config  #93 (line in Coconut source)
                    problem = _coconut_match_set_name_problem  #93 (line in Coconut source)

                    return f"LSP: configuration parse error: {problem} when parsing {encode(config).decode()}"  #94 (line in Coconut source)

            if not _coconut_match_check_0:  #95 (line in Coconut source)
                if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #95 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, ConfigurationNotSupported if TYPE_CHECKING or _coconut_type(ConfigurationNotSupported) is _coconut_type else _coconut_checkable(ConfigurationNotSupported)):  #95 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is ConfigurationNotSupported and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, ConfigurationNotSupported, 'ConfigurationNotSupported', 0)  #95 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_0 = True  #95 (line in Coconut source)
                if _coconut_match_check_0:  #95 (line in Coconut source)

                    return "LSP: not requesting configuration since the client does not support workspace/configuration"  #96 (line in Coconut source)

            if not _coconut_match_check_0:  #97 (line in Coconut source)
                if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #97 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, BadConfigurationResponse if TYPE_CHECKING or _coconut_type(BadConfigurationResponse) is _coconut_type else _coconut_checkable(BadConfigurationResponse)):  #97 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is BadConfigurationResponse and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, BadConfigurationResponse, 'BadConfigurationResponse', 1)  #97 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #97 (line in Coconut source)
                            _coconut_match_set_name_problem = _coconut_match_temp_7[0]  #97 (line in Coconut source)
                            if not _coconut_match_kwargs:  #97 (line in Coconut source)
                                _coconut_match_check_0 = True  #97 (line in Coconut source)
                if _coconut_match_check_0:  #97 (line in Coconut source)
                    problem = _coconut_match_set_name_problem  #97 (line in Coconut source)

                    return f"LSP: error when requesting configuration: {problem.message}"  #98 (line in Coconut source)

            if not _coconut_match_check_0:  #99 (line in Coconut source)
                if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #99 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, WrongConfigSections if TYPE_CHECKING or _coconut_type(WrongConfigSections) is _coconut_type else _coconut_checkable(WrongConfigSections)):  #99 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is WrongConfigSections and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, WrongConfigSections, 'WrongConfigSections', 1)  #99 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #99 (line in Coconut source)
                            _coconut_match_set_name_sections = _coconut_match_temp_9[0]  #99 (line in Coconut source)
                            if not _coconut_match_kwargs:  #99 (line in Coconut source)
                                _coconut_match_check_0 = True  #99 (line in Coconut source)
                if _coconut_match_check_0:  #99 (line in Coconut source)
                    sections = _coconut_match_set_name_sections  #99 (line in Coconut source)

                    return f"LSP: expected only one configuration section, got: {encode(sections).decode()}"  #100 (line in Coconut source)

            if not _coconut_match_check_0:  #101 (line in Coconut source)
                if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #101 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, CantRegister if TYPE_CHECKING or _coconut_type(CantRegister) is _coconut_type else _coconut_checkable(CantRegister)):  #101 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is CantRegister and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, CantRegister, 'CantRegister', 1)  #101 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #101 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_11[0]  #101 (line in Coconut source)
                            if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                _coconut_match_check_0 = True  #101 (line in Coconut source)
                if _coconut_match_check_0:  #101 (line in Coconut source)
                    m = _coconut_match_set_name_m  #101 (line in Coconut source)

                    return f"LSP: can't register dynamically for: {m.method}"  #101 (line in Coconut source)





            if _coconut_match_check_0 is False:  #90 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pretty__', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #78 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_LspCoreLog = _coconut.class_named(_coconut_py_str('LspCoreLog'))(_coconut_union_LspCoreLog)  #78 (line in Coconut source)
class NewConfig(_coconut_union_LspCoreLog, _coconut.NamedTuple("NewConfig", [("config", 'Value')]), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('config',)  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        config: Value  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (config,) = _coconut.data_field_getters(1)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('config',))  #82 (line in Coconut source)
class ConfigurationParseError(_coconut_union_LspCoreLog, _coconut.NamedTuple("ConfigurationParseError", [("config", 'Value'), ("problem", 'str')]), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('config', 'problem')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        config: Value  #83 (line in Coconut source)
        problem: str  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (config, problem,) = _coconut.data_field_getters(2)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('config', 'problem'))  #83 (line in Coconut source)
class ConfigurationNotSupported(_coconut_union_LspCoreLog, _coconut.collections.namedtuple("ConfigurationNotSupported", ()), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ()  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)

class BadConfigurationResponse(_coconut_union_LspCoreLog, _coconut.NamedTuple("BadConfigurationResponse", [("problem", 'TResponseError[T.Any]')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('problem',)  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        problem: TResponseError[T.Any]  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (problem,) = _coconut.data_field_getters(1)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('problem',))  #85 (line in Coconut source)
class WrongConfigSections(_coconut_union_LspCoreLog, _coconut.NamedTuple("WrongConfigSections", [("sections", '_coconut.typing.Sequence[Value]')]), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('sections',)  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        sections: _coconut.typing.Sequence[Value]  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sections,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sections',))  #86 (line in Coconut source)
class CantRegister(_coconut_union_LspCoreLog, _coconut.NamedTuple("CantRegister", [("method", 'Method')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('method',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        method: Method  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method',))  #87 (line in Coconut source)

if TYPE_CHECKING:  #78 (line in Coconut source)
    LspCoreLog: _coconut.typing.TypeAlias = NewConfig | ConfigurationParseError | ConfigurationNotSupported | BadConfigurationResponse | WrongConfigSections | CantRegister  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    _coconut_union_LspCoreLog.__union_variants__ = (NewConfig, ConfigurationParseError, ConfigurationNotSupported, BadConfigurationResponse, WrongConfigSections, CantRegister)  #78 (line in Coconut source)
    _coconut_union_LspCoreLog.__union__ = _coconut_union_LspCoreLog  #78 (line in Coconut source)
    LspCoreLog = _coconut_union_LspCoreLog  #78 (line in Coconut source)

_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #106 (line in Coconut source)
if TYPE_CHECKING:  #106 (line in Coconut source)
    Responder = _coconut.TypeAliasType("Responder", '_coconut.typing.Callable[[Either[TResponseError[T.Any], _coconut_typevar_R_0]], T.Any]', type_params=(_coconut_typevar_R_0,))  # type: _coconut.typing.TypeAlias  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    Responder = _coconut_type_alias('Responder', '_coconut.typing.Callable[[Either[TResponseError[T.Any], _coconut_typevar_R_0]], T.Any]', _coconut.globals(), None, None, (_coconut_typevar_R_0,))  #106 (line in Coconut source)

_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #107 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #107 (line in Coconut source)
if TYPE_CHECKING:  #107 (line in Coconut source)
    RequestHandler = _coconut.TypeAliasType("RequestHandler", '_coconut.typing.Callable[[TRequestMessage[_coconut_typevar_P_0], Responder[_coconut_typevar_R_1]], T.Any]', type_params=(_coconut_typevar_P_0, _coconut_typevar_R_1,))  # type: _coconut.typing.TypeAlias  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    RequestHandler = _coconut_type_alias('RequestHandler', '_coconut.typing.Callable[[TRequestMessage[_coconut_typevar_P_0], Responder[_coconut_typevar_R_1]], T.Any]', _coconut.globals(), None, None, (_coconut_typevar_P_0, _coconut_typevar_R_1,))  #107 (line in Coconut source)

_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #108 (line in Coconut source)
if TYPE_CHECKING:  #108 (line in Coconut source)
    NotificationHandler = _coconut.TypeAliasType("NotificationHandler", '_coconut.typing.Callable[[TNotificationMessage[_coconut_typevar_P_1]], T.Any]', type_params=(_coconut_typevar_P_1,))  # type: _coconut.typing.TypeAlias  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    NotificationHandler = _coconut_type_alias('NotificationHandler', '_coconut.typing.Callable[[TNotificationMessage[_coconut_typevar_P_1]], T.Any]', _coconut.globals(), None, None, (_coconut_typevar_P_1,))  #108 (line in Coconut source)



class Handlers(_coconut.NamedTuple("Handlers", [("reqHandlers", 'T.Mapping[str, RequestHandler[T.Any, T.Any]]'), ("notHandlers", 'T.Mapping[str, NotificationHandler[T.Any]]')])):  #111 (line in Coconut source)
    """
    data Handlers m = Handlers { reqHandlers :: ..., notHandlers :: ... }
    -- what to do with each method, joined by <>, where the first one for a method wins
    """  #118 (line in Coconut source)

    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('reqHandlers', 'notHandlers')  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        reqHandlers: T.Mapping[str, RequestHandler[T.Any, T.Any]]  #111 (line in Coconut source)
        notHandlers: T.Mapping[str, NotificationHandler[T.Any]]  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reqHandlers, notHandlers,) = _coconut.data_field_getters(2)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
    def __new__(cls,  #111 (line in Coconut source)
        reqHandlers: T.Mapping[str, RequestHandler[T.Any, T.Any]]=_coconut_frozendict(),  #112 (line in Coconut source)
        notHandlers: T.Mapping[str, NotificationHandler[T.Any]]=_coconut_frozendict()):  #113 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (reqHandlers, notHandlers))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #111 (line in Coconut source)
        _field_defaults = {"reqHandlers": __new__.__defaults__[0], "notHandlers": __new__.__defaults__[1]}  #111 (line in Coconut source)

    @staticmethod  #120 (line in Coconut source)
    def __mempty__() -> Handlers:  #121 (line in Coconut source)
        return Handlers()  #121 (line in Coconut source)


    def __mappend__(self, other: Handlers) -> Handlers:  #123 (line in Coconut source)
        return Handlers(  #123 (line in Coconut source)
            frozendict({**other.reqHandlers, **self.reqHandlers}),  #124 (line in Coconut source)
            frozendict({**other.notHandlers, **self.notHandlers}))  #125 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reqHandlers', 'notHandlers'))  #123 (line in Coconut source)

_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #129 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #129 (line in Coconut source)

def requestHandler(  #129 (line in Coconut source)
    m: _coconut.typing.Union[Request[_coconut_typevar_P_2, _coconut_typevar_R_2], CustomMethod],  #130 (line in Coconut source)
    handler: RequestHandler[_coconut_typevar_P_2, _coconut_typevar_R_2]  #131 (line in Coconut source)
    ) -> Handlers:  #132 (line in Coconut source)
    """
    requestHandler :: SMethod m -> Handler f m -> Handlers f
    -- a handler gets a request, and a function that answers it, now or later,
    --  with Right(result) or Left(error)
    """  #137 (line in Coconut source)
    return Handlers(reqHandlers=_coconut_frozendict({m.method: handler}))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestHandler)  #129 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #141 (line in Coconut source)

def notificationHandler(  #141 (line in Coconut source)
    m: _coconut.typing.Union[Notification[_coconut_typevar_P_3], CustomMethod],  #142 (line in Coconut source)
    handler: NotificationHandler[_coconut_typevar_P_3]  #143 (line in Coconut source)
    ) -> Handlers:  #144 (line in Coconut source)
    """
    notificationHandler :: SMethod m -> Handler f m -> Handlers f
    """  #147 (line in Coconut source)
    return Handlers(notHandlers=_coconut_frozendict({m.method: handler}))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notificationHandler)  #141 (line in Coconut source)


class Iso(_coconut.NamedTuple("Iso", [("forward", '_coconut.typing.Callable[[T.Any], T.Any]'), ("backward", '_coconut.typing.Callable[[T.Any], T.Any]')])):  #151 (line in Coconut source)
    """
    data m <~> n = Iso { forward :: forall a. m a -> n a, backward :: forall a. n a -> m a }
    """  #154 (line in Coconut source)


    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ('forward', 'backward')  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        forward: _coconut.typing.Callable[[T.Any], T.Any]  #151 (line in Coconut source)
        backward: _coconut.typing.Callable[[T.Any], T.Any]  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (forward, backward,) = _coconut.data_field_getters(2)  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('forward', 'backward'))  #151 (line in Coconut source)

def mapHandlers(  #157 (line in Coconut source)
    mapReq: _coconut.typing.Callable[[RequestHandler[T.Any, T.Any]], RequestHandler[T.Any, T.Any]],  #158 (line in Coconut source)
    mapNot: _coconut.typing.Callable[[NotificationHandler[T.Any]], NotificationHandler[T.Any]],  #159 (line in Coconut source)
    handlers: Handlers  #160 (line in Coconut source)
    ) -> Handlers:  #161 (line in Coconut source)
    """
    mapHandlers :: (forall a. Handler m a -> Handler n a) -> (forall a. Handler m a -> Handler n a) -> Handlers m -> Handlers n
    """  #164 (line in Coconut source)
    return Handlers(  #165 (line in Coconut source)
        frozendict({name: mapReq(h) for name, h in handlers.reqHandlers.items()}),  #166 (line in Coconut source)
        frozendict({name: mapNot(h) for name, h in handlers.notHandlers.items()}))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapHandlers)  #157 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def transmuteHandlers(nat: Iso, handlers: Handlers) -> Handlers:  #171 (line in Coconut source)
    """
    transmuteHandlers :: (m <~> n) -> Handlers m -> Handlers n
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(mapHandlers)(  #175 (line in Coconut source)
        lambda handler: lambda msg, respond: nat.forward(handler(msg, _coconut_base_compose(respond, (nat.backward, 0, False)))),  #176 (line in Coconut source)
        lambda handler: _coconut_base_compose(handler, (nat.forward, 0, False)),  #177 (line in Coconut source)
        handlers)  #178 (line in Coconut source)


# The environment


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transmuteHandlers)  #171 (line in Coconut source)


class VFSData(_coconut.NamedTuple("VFSData", [("vfsData", 'VFS'), ("reverseMap", 'T.Mapping[str, str]')])):  #185 (line in Coconut source)
    """
    data VFSData = VFSData { vfsData :: VFS, reverseMap :: Map FilePath FilePath }
    """  #188 (line in Coconut source)


    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ('vfsData', 'reverseMap')  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        vfsData: VFS  #185 (line in Coconut source)
        reverseMap: T.Mapping[str, str]  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vfsData, reverseMap,) = _coconut.data_field_getters(2)  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)
    def __new__(cls, vfsData: VFS, reverseMap: T.Mapping[str, str]=_coconut_frozendict()):  #185 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (vfsData, reverseMap))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #185 (line in Coconut source)
        _field_defaults = {"reverseMap": __new__.__defaults__[0]}  #185 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vfsData', 'reverseMap'))  #185 (line in Coconut source)

class RegistrationToken(_coconut.NamedTuple("RegistrationToken", [("method", 'Method'), ("registrationId", 'str')])):  #191 (line in Coconut source)
    """
    data RegistrationToken m = RegistrationToken (SMethod m) (RegistrationId m)
    """  #194 (line in Coconut source)


    __slots__ = ()  #191 (line in Coconut source)
    _coconut_is_data = True  #191 (line in Coconut source)
    __match_args__ = ('method', 'registrationId')  #191 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #191 (line in Coconut source)
    def __eq__(self, other):  #191 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #191 (line in Coconut source)
    def __hash__(self):  #191 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        method: Method  #191 (line in Coconut source)
        registrationId: str  #191 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #191 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #191 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #191 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #191 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #191 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, registrationId,) = _coconut.data_field_getters(2)  #191 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #191 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'registrationId'))  #191 (line in Coconut source)

if TYPE_CHECKING:  #197 (line in Coconut source)
    _Pending = _coconut.TypeAliasType("_Pending", '(_coconut.typing.Tuple[_coconut.typing.Union[Request[T.Any, T.Any], CustomMethod], Responder[T.Any]])')  # type: _coconut.typing.TypeAlias  #197 (line in Coconut source)
else:  #197 (line in Coconut source)
    _Pending = _coconut_type_alias('_Pending', '(_coconut.typing.Tuple[_coconut.typing.Union[Request[T.Any, T.Any], CustomMethod], Responder[T.Any]])', _coconut.globals())  #197 (line in Coconut source)



_coconut_typevar_Config_0 = _coconut.typing.TypeVar("_coconut_typevar_Config_0", infer_variance=True)  #200 (line in Coconut source)
if TYPE_CHECKING:  #200 (line in Coconut source)
    class _coconut_data_fields_LanguageContextState(_coconut.typing.Tuple['TVar[VFSData]', 'TVar[DiagnosticStore]', 'TVar[_coconut_typevar_Config_0]', 'TVar[_coconut.typing.Sequence[WorkspaceFolder]]', 'TVar[int]', 'TVar[T.Mapping[_coconut.Union[int, str], IO[T.Any]]]', 'TVar[T.Mapping[LspId, _Pending]]', 'TVar[T.Mapping[str, Handlers]]', 'TVar[int]', 'Barrier[Unit]', 'Barrier[Unit]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Config_0]):  #200 (line in Coconut source)
        __match_args__ = ('resVFS', 'resDiagnostics', 'resConfig', 'resWorkspaceFolders', 'resProgressNextId', 'resProgressCancel', 'resPendingResponses', 'resRegistrations', 'resLspId', 'resShutdown', 'resExit')  #200 (line in Coconut source)
        def __new__(cls,  #200 (line in Coconut source)
            resVFS: 'TVar[VFSData]',  #201 (line in Coconut source)
            resDiagnostics: 'TVar[DiagnosticStore]',  #202 (line in Coconut source)
            resConfig: 'TVar[_coconut_typevar_Config_0]',  #203 (line in Coconut source)
            resWorkspaceFolders: 'TVar[_coconut.typing.Sequence[WorkspaceFolder]]',  #204 (line in Coconut source)
            resProgressNextId: 'TVar[int]',  #205 (line in Coconut source)
            resProgressCancel: 'TVar[T.Mapping[_coconut.Union[int, str], IO[T.Any]]]',  #206 (line in Coconut source)
            resPendingResponses: 'TVar[T.Mapping[LspId, _Pending]]',  #207 (line in Coconut source)
            resRegistrations: 'TVar[T.Mapping[str, Handlers]]',  #208 (line in Coconut source)
            resLspId: 'TVar[int]',  #209 (line in Coconut source)
            resShutdown: 'Barrier[Unit]',  #210 (line in Coconut source)
            resExit: 'Barrier[Unit]'):  #211 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #200 (line in Coconut source)
        @_coconut.property  #200 (line in Coconut source)
        def resVFS(self) -> 'TVar[VFSData]':  #200 (line in Coconut source)
            raise _coconut.NotImplementedError()  #200 (line in Coconut source)
        @_coconut.property  #200 (line in Coconut source)
        def resDiagnostics(self) -> 'TVar[DiagnosticStore]':  #200 (line in Coconut source)
            raise _coconut.NotImplementedError()  #200 (line in Coconut source)
        @_coconut.property  #200 (line in Coconut source)
        def resConfig(self) -> 'TVar[_coconut_typevar_Config_0]':  #200 (line in Coconut source)
            raise _coconut.NotImplementedError()  #200 (line in Coconut source)
        @_coconut.property  #200 (line in Coconut source)
        def resWorkspaceFolders(self) -> 'TVar[_coconut.typing.Sequence[WorkspaceFolder]]':  #200 (line in Coconut source)
            raise _coconut.NotImplementedError()  #200 (line in Coconut source)
        @_coconut.property  #200 (line in Coconut source)
        def resProgressNextId(self) -> 'TVar[int]':  #200 (line in Coconut source)
            raise _coconut.NotImplementedError()  #200 (line in Coconut source)
        @_coconut.property  #200 (line in Coconut source)
        def resProgressCancel(self) -> 'TVar[T.Mapping[_coconut.Union[int, str], IO[T.Any]]]':  #200 (line in Coconut source)
            raise _coconut.NotImplementedError()  #200 (line in Coconut source)
        @_coconut.property  #200 (line in Coconut source)
        def resPendingResponses(self) -> 'TVar[T.Mapping[LspId, _Pending]]':  #200 (line in Coconut source)
            raise _coconut.NotImplementedError()  #200 (line in Coconut source)
        @_coconut.property  #200 (line in Coconut source)
        def resRegistrations(self) -> 'TVar[T.Mapping[str, Handlers]]':  #200 (line in Coconut source)
            raise _coconut.NotImplementedError()  #200 (line in Coconut source)
        @_coconut.property  #200 (line in Coconut source)
        def resLspId(self) -> 'TVar[int]':  #200 (line in Coconut source)
            raise _coconut.NotImplementedError()  #200 (line in Coconut source)
        @_coconut.property  #200 (line in Coconut source)
        def resShutdown(self) -> 'Barrier[Unit]':  #200 (line in Coconut source)
            raise _coconut.NotImplementedError()  #200 (line in Coconut source)
        @_coconut.property  #200 (line in Coconut source)
        def resExit(self) -> 'Barrier[Unit]':  #200 (line in Coconut source)
            raise _coconut.NotImplementedError()  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    class _coconut_data_fields_LanguageContextState(_coconut.NamedTuple("LanguageContextState", [("resVFS", 'TVar[VFSData]'), ("resDiagnostics", 'TVar[DiagnosticStore]'), ("resConfig", 'TVar[_coconut_typevar_Config_0]'), ("resWorkspaceFolders", 'TVar[_coconut.typing.Sequence[WorkspaceFolder]]'), ("resProgressNextId", 'TVar[int]'), ("resProgressCancel", 'TVar[T.Mapping[_coconut.Union[int, str], IO[T.Any]]]'), ("resPendingResponses", 'TVar[T.Mapping[LspId, _Pending]]'), ("resRegistrations", 'TVar[T.Mapping[str, Handlers]]'), ("resLspId", 'TVar[int]'), ("resShutdown", 'Barrier[Unit]'), ("resExit", 'Barrier[Unit]')]), _coconut.typing.Generic[_coconut_typevar_Config_0]):  #200 (line in Coconut source)
        __slots__ = ()  #200 (line in Coconut source)
class LanguageContextState(_coconut_data_fields_LanguageContextState[_coconut_typevar_Config_0], _coconut.typing.Generic[_coconut_typevar_Config_0]):  #200 (line in Coconut source)
    """
    data LanguageContextState config = LanguageContextState { ... }
    """  #215 (line in Coconut source)


    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ('resVFS', 'resDiagnostics', 'resConfig', 'resWorkspaceFolders', 'resProgressNextId', 'resProgressCancel', 'resPendingResponses', 'resRegistrations', 'resLspId', 'resShutdown', 'resExit')  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        resVFS: TVar[VFSData]  #200 (line in Coconut source)
        resDiagnostics: TVar[DiagnosticStore]  #200 (line in Coconut source)
        resConfig: TVar[_coconut_typevar_Config_0]  #200 (line in Coconut source)
        resWorkspaceFolders: TVar[_coconut.typing.Sequence[WorkspaceFolder]]  #200 (line in Coconut source)
        resProgressNextId: TVar[int]  #200 (line in Coconut source)
        resProgressCancel: TVar[T.Mapping[_coconut.Union[int, str], IO[T.Any]]]  #200 (line in Coconut source)
        resPendingResponses: TVar[T.Mapping[LspId, _Pending]]  #200 (line in Coconut source)
        resRegistrations: TVar[T.Mapping[str, Handlers]]  #200 (line in Coconut source)
        resLspId: TVar[int]  #200 (line in Coconut source)
        resShutdown: Barrier[Unit]  #200 (line in Coconut source)
        resExit: Barrier[Unit]  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #200 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resVFS, resDiagnostics, resConfig, resWorkspaceFolders, resProgressNextId, resProgressCancel, resPendingResponses, resRegistrations, resLspId, resShutdown, resExit,) = _coconut.data_field_getters(11)  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resVFS', 'resDiagnostics', 'resConfig', 'resWorkspaceFolders', 'resProgressNextId', 'resProgressCancel', 'resPendingResponses', 'resRegistrations', 'resLspId', 'resShutdown', 'resExit'))  #200 (line in Coconut source)

_coconut_typevar_Config_1 = _coconut.typing.TypeVar("_coconut_typevar_Config_1", infer_variance=True)  #218 (line in Coconut source)
if TYPE_CHECKING:  #218 (line in Coconut source)
    class _coconut_data_fields_LanguageContextEnv(_coconut.typing.Tuple['Handlers', 'str', '_coconut.typing.Callable[[_coconut_typevar_Config_1, Value], Either[str, _coconut_typevar_Config_1]]', '_coconut.typing.Callable[[_coconut_typevar_Config_1], IO[T.Any]]', '_coconut.typing.Callable[[FromServerMessage[T.Any]], IO[T.Any]]', 'LanguageContextState[_coconut_typevar_Config_1]', 'ClientCapabilities', 'Maybe[str]', 'int', 'int', 'IO[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Config_1]):  #218 (line in Coconut source)
        __match_args__ = ('resHandlers', 'resConfigSection', 'resParseConfig', 'resOnConfigChange', 'resSendMessage', 'resState', 'resClientCapabilities', 'resRootPath', 'resProgressStartDelay', 'resProgressUpdateDelay', 'resWaitSender')  #218 (line in Coconut source)
        def __new__(cls,  #218 (line in Coconut source)
            resHandlers: 'Handlers',  #219 (line in Coconut source)
            resConfigSection: 'str',  #220 (line in Coconut source)
            resParseConfig: '_coconut.typing.Callable[[_coconut_typevar_Config_1, Value], Either[str, _coconut_typevar_Config_1]]',  #221 (line in Coconut source)
            resOnConfigChange: '_coconut.typing.Callable[[_coconut_typevar_Config_1], IO[T.Any]]',  #222 (line in Coconut source)
            resSendMessage: '_coconut.typing.Callable[[FromServerMessage[T.Any]], IO[T.Any]]',  #223 (line in Coconut source)
            resState: 'LanguageContextState[_coconut_typevar_Config_1]',  #224 (line in Coconut source)
            resClientCapabilities: 'ClientCapabilities',  #225 (line in Coconut source)
            resRootPath: 'Maybe[str]',  #226 (line in Coconut source)
            resProgressStartDelay: 'int',  #227 (line in Coconut source)
            resProgressUpdateDelay: 'int',  #228 (line in Coconut source)
            resWaitSender: 'IO[T.Any]'):  #229 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def resHandlers(self) -> 'Handlers':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def resConfigSection(self) -> 'str':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def resParseConfig(self) -> '_coconut.typing.Callable[[_coconut_typevar_Config_1, Value], Either[str, _coconut_typevar_Config_1]]':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def resOnConfigChange(self) -> '_coconut.typing.Callable[[_coconut_typevar_Config_1], IO[T.Any]]':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def resSendMessage(self) -> '_coconut.typing.Callable[[FromServerMessage[T.Any]], IO[T.Any]]':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def resState(self) -> 'LanguageContextState[_coconut_typevar_Config_1]':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def resClientCapabilities(self) -> 'ClientCapabilities':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def resRootPath(self) -> 'Maybe[str]':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def resProgressStartDelay(self) -> 'int':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def resProgressUpdateDelay(self) -> 'int':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def resWaitSender(self) -> 'IO[T.Any]':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
else:  #218 (line in Coconut source)
    class _coconut_data_fields_LanguageContextEnv(_coconut.NamedTuple("LanguageContextEnv", [("resHandlers", 'Handlers'), ("resConfigSection", 'str'), ("resParseConfig", '_coconut.typing.Callable[[_coconut_typevar_Config_1, Value], Either[str, _coconut_typevar_Config_1]]'), ("resOnConfigChange", '_coconut.typing.Callable[[_coconut_typevar_Config_1], IO[T.Any]]'), ("resSendMessage", '_coconut.typing.Callable[[FromServerMessage[T.Any]], IO[T.Any]]'), ("resState", 'LanguageContextState[_coconut_typevar_Config_1]'), ("resClientCapabilities", 'ClientCapabilities'), ("resRootPath", 'Maybe[str]'), ("resProgressStartDelay", 'int'), ("resProgressUpdateDelay", 'int'), ("resWaitSender", 'IO[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_Config_1]):  #218 (line in Coconut source)
        __slots__ = ()  #218 (line in Coconut source)
class LanguageContextEnv(_coconut_data_fields_LanguageContextEnv[_coconut_typevar_Config_1], _coconut.typing.Generic[_coconut_typevar_Config_1]):  #218 (line in Coconut source)
    """
    data LanguageContextEnv config = LanguageContextEnv { ... }
    -- what a server that's running knows, and how it sends messages
    """  #234 (line in Coconut source)


    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ('resHandlers', 'resConfigSection', 'resParseConfig', 'resOnConfigChange', 'resSendMessage', 'resState', 'resClientCapabilities', 'resRootPath', 'resProgressStartDelay', 'resProgressUpdateDelay', 'resWaitSender')  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        resHandlers: Handlers  #218 (line in Coconut source)
        resConfigSection: str  #218 (line in Coconut source)
        resParseConfig: _coconut.typing.Callable[[_coconut_typevar_Config_1, Value], Either[str, _coconut_typevar_Config_1]]  #218 (line in Coconut source)
        resOnConfigChange: _coconut.typing.Callable[[_coconut_typevar_Config_1], IO[T.Any]]  #218 (line in Coconut source)
        resSendMessage: _coconut.typing.Callable[[FromServerMessage[T.Any]], IO[T.Any]]  #218 (line in Coconut source)
        resState: LanguageContextState[_coconut_typevar_Config_1]  #218 (line in Coconut source)
        resClientCapabilities: ClientCapabilities  #218 (line in Coconut source)
        resRootPath: Maybe[str]  #218 (line in Coconut source)
        resProgressStartDelay: int  #218 (line in Coconut source)
        resProgressUpdateDelay: int  #218 (line in Coconut source)
        resWaitSender: IO[T.Any]  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #218 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resHandlers, resConfigSection, resParseConfig, resOnConfigChange, resSendMessage, resState, resClientCapabilities, resRootPath, resProgressStartDelay, resProgressUpdateDelay, resWaitSender,) = _coconut.data_field_getters(11)  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)
    def __new__(cls,  #218 (line in Coconut source)
        resHandlers: Handlers,  #219 (line in Coconut source)
        resConfigSection: str,  #220 (line in Coconut source)
        resParseConfig: _coconut.typing.Callable[[_coconut_typevar_Config_1, Value], Either[str, _coconut_typevar_Config_1]],  #221 (line in Coconut source)
        resOnConfigChange: _coconut.typing.Callable[[_coconut_typevar_Config_1], IO[T.Any]],  #222 (line in Coconut source)
        resSendMessage: _coconut.typing.Callable[[FromServerMessage[T.Any]], IO[T.Any]],  #223 (line in Coconut source)
        resState: LanguageContextState[_coconut_typevar_Config_1],  #224 (line in Coconut source)
        resClientCapabilities: ClientCapabilities,  #225 (line in Coconut source)
        resRootPath: Maybe[str],  #226 (line in Coconut source)
        resProgressStartDelay: int=0,  #227 (line in Coconut source)
        resProgressUpdateDelay: int=0,  #228 (line in Coconut source)
        resWaitSender: IO[T.Any]=IO.__pure__(())):  #229 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (resHandlers, resConfigSection, resParseConfig, resOnConfigChange, resSendMessage, resState, resClientCapabilities, resRootPath, resProgressStartDelay, resProgressUpdateDelay, resWaitSender))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        _coconut_data_defaults = {8: __new__.__defaults__[0], 9: __new__.__defaults__[1], 10: __new__.__defaults__[2]}  #218 (line in Coconut source)
        _field_defaults = {"resProgressStartDelay": __new__.__defaults__[0], "resProgressUpdateDelay": __new__.__defaults__[1], "resWaitSender": __new__.__defaults__[2]}  #218 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resHandlers', 'resConfigSection', 'resParseConfig', 'resOnConfigChange', 'resSendMessage', 'resState', 'resClientCapabilities', 'resRootPath', 'resProgressStartDelay', 'resProgressUpdateDelay', 'resWaitSender'))  #218 (line in Coconut source)

_coconut_typevar_Config_2 = _coconut.typing.TypeVar("_coconut_typevar_Config_2", infer_variance=True)  #237 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #237 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #237 (line in Coconut source)
if TYPE_CHECKING:  #237 (line in Coconut source)
    class _coconut_data_fields_LspT(_coconut.typing.Tuple['ReaderT[LanguageContextEnv[_coconut_typevar_Config_2], _coconut_typevar_M_0, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Config_2, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #237 (line in Coconut source)
        __match_args__ = ('unLspT',)  #237 (line in Coconut source)
        def __new__(cls,  #237 (line in Coconut source)
            unLspT: 'ReaderT[LanguageContextEnv[_coconut_typevar_Config_2], _coconut_typevar_M_0, _coconut_typevar_A_0]'):  #238 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #237 (line in Coconut source)
        @_coconut.property  #237 (line in Coconut source)
        def unLspT(self) -> 'ReaderT[LanguageContextEnv[_coconut_typevar_Config_2], _coconut_typevar_M_0, _coconut_typevar_A_0]':  #237 (line in Coconut source)
            raise _coconut.NotImplementedError()  #237 (line in Coconut source)
else:  #237 (line in Coconut source)
    class _coconut_data_fields_LspT(_coconut.NamedTuple("LspT", [("unLspT", 'ReaderT[LanguageContextEnv[_coconut_typevar_Config_2], _coconut_typevar_M_0, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_Config_2, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #237 (line in Coconut source)
        __slots__ = ()  #237 (line in Coconut source)
class LspT(_coconut_data_fields_LspT[_coconut_typevar_Config_2, _coconut_typevar_M_0, _coconut_typevar_A_0],  #237 (line in Coconut source)
    TransNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_Config_2, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #239 (line in Coconut source)
    """
    newtype LspT config m a = LspT { unLspT :: ReaderT (LanguageContextEnv config) m a }
    """  #242 (line in Coconut source)

    __slots__ = ()  #237 (line in Coconut source)
    _coconut_is_data = True  #237 (line in Coconut source)
    __match_args__ = ('unLspT',)  #237 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #237 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #237 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #237 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #237 (line in Coconut source)
    def __eq__(self, other):  #237 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #237 (line in Coconut source)
    def __hash__(self):  #237 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #237 (line in Coconut source)
    if not TYPE_CHECKING:  #237 (line in Coconut source)
        unLspT: ReaderT[LanguageContextEnv[_coconut_typevar_Config_2], _coconut_typevar_M_0, _coconut_typevar_A_0]  #237 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #237 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #237 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #237 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #237 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #237 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #237 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unLspT,) = _coconut.data_field_getters(1)  #237 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #237 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #237 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #237 (line in Coconut source)
        __iter_getitem__ = None  #237 (line in Coconut source)

    @staticmethod  #244 (line in Coconut source)
    def __getLspEnv__() -> LspT:  #245 (line in Coconut source)
        return LspT(T.cast(T.Any, asks(ident)))  #245 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unLspT',))  #245 (line in Coconut source)

_coconut_typevar_Config_3 = _coconut.typing.TypeVar("_coconut_typevar_Config_3", infer_variance=True)  #248 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #248 (line in Coconut source)
if TYPE_CHECKING:  #248 (line in Coconut source)
    LspM = _coconut.TypeAliasType("LspM", 'LspT[_coconut_typevar_Config_3, IO, _coconut_typevar_A_1]', type_params=(_coconut_typevar_Config_3, _coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #248 (line in Coconut source)
else:  #248 (line in Coconut source)
    LspM = _coconut_type_alias('LspM', 'LspT[_coconut_typevar_Config_3, IO, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_Config_3, _coconut_typevar_A_1,))  #248 (line in Coconut source)



@_coconut_tco  #251 (line in Coconut source)
def runLspT(env: LanguageContextEnv[T.Any], m: T.Any) -> T.Any:  #251 (line in Coconut source)
    """
    runLspT :: LanguageContextEnv config -> LspT config m a -> m a
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(LspT.resolve(m).unLspT, env)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLspT)  #251 (line in Coconut source)


class MonadLsp(T.Protocol):  #258 (line in Coconut source)
    """
    class MonadUnliftIO m => MonadLsp config m | m -> config where
        getLspEnv :: m (LanguageContextEnv config)
    -- a transformer without the method uses its inner monad's
    """  #263 (line in Coconut source)

    @staticmethod  #265 (line in Coconut source)
    def __getLspEnv__() -> T.Any:  #266 (line in Coconut source)
        ...  #266 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #266 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #266 (line in Coconut source)

if TYPE_CHECKING:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    def _env_at(example: T.Any) -> T.Any:  #269 (line in Coconut source)

        _coconut_case_example_0 = example  #271 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__getLspEnv__"):  #271 (line in Coconut source)
            return method(_coconut_case_example_0, "__getLspEnv__")()  #272 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #273 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__lift__"):  #273 (line in Coconut source)
            return (method(_coconut_case_example_1, "__lift__")(getLspEnv))  #274 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #276 (line in Coconut source)
        return noInstance("MonadLsp", _coconut_case_example_2)  #276 (line in Coconut source)


#: getLspEnv :: MonadLsp config m => m (LanguageContextEnv config)
else:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #269 (line in Coconut source)
    def _env_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #269 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #269 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #269 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #269 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #269 (line in Coconut source)
        if not _coconut_match_check_1:  #271 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #271 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #271 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #271 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_12  #271 (line in Coconut source)
                if not _coconut_match_kwargs:  #271 (line in Coconut source)
                    _coconut_match_check_1 = True  #271 (line in Coconut source)
            if _coconut_match_check_1:  #271 (line in Coconut source)
                example = _coconut_match_set_name_example  #271 (line in Coconut source)
                if (defines)(example, "__getLspEnv__"):  #271 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__getLspEnv__"))()  #272 (line in Coconut source)
                else:  #271 (line in Coconut source)
                    _coconut_match_check_1 = False  #271 (line in Coconut source)

        if not _coconut_match_check_1:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #273 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #273 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_13  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_1 = True  #273 (line in Coconut source)
            if _coconut_match_check_1:  #273 (line in Coconut source)
                example = _coconut_match_set_name_example  #273 (line in Coconut source)
                if (defines)(example, "__lift__"):  #273 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(getLspEnv)  #274 (line in Coconut source)
                else:  #273 (line in Coconut source)
                    _coconut_match_check_1 = False  #273 (line in Coconut source)

        if not _coconut_match_check_1:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #276 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_14  #276 (line in Coconut source)
                if not _coconut_match_kwargs:  #276 (line in Coconut source)
                    _coconut_match_check_1 = True  #276 (line in Coconut source)
            if _coconut_match_check_1:  #276 (line in Coconut source)
                example = _coconut_match_set_name_example  #276 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadLsp", example)  #276 (line in Coconut source)




        if _coconut_match_check_1 is False:  #269 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _env_at', _coconut_match_args, _coconut_match_kwargs)  #269 (line in Coconut source)




getLspEnv: T.Any = ByType("getLspEnv", _env_at)  #280 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #280 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def _with_env(func: _coconut.typing.Callable[[LanguageContextEnv[T.Any]], IO[T.Any]]) -> T.Any:  #283 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLspEnv, (lambda env: liftIO(func(env))))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_env)  #283 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _with_state(func: _coconut.typing.Callable[[LanguageContextState[T.Any]], IO[T.Any]]) -> T.Any:  #287 (line in Coconut source)
    return _coconut_tail_call_of(_with_env)(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.resState) if TYPE_CHECKING else _coconut.operator.attrgetter("resState")), (func, 0, False)))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_state)  #287 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #291 (line in Coconut source)

@_coconut_tco  #295 (line in Coconut source)
def _stating(  #291 (line in Coconut source)
    var: _coconut.typing.Callable[[LanguageContextState[T.Any]], TVar[_coconut_typevar_S_0]],  #292 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_S_0], (_coconut.typing.Tuple[T.Any, _coconut_typevar_S_0])]  #293 (line in Coconut source)
    ) -> T.Any:  #294 (line in Coconut source)
    """Changes a part of the state, and gives the first thing that the function does."""  #295 (line in Coconut source)
    return _coconut_tail_call_of(_with_state)(lambda state: atomically(stateTVar(var(state), func)))  #296 (line in Coconut source)


# Options


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stating)  #291 (line in Coconut source)


class Options(_coconut.NamedTuple("Options", [("optTextDocumentSync", 'Maybe[TextDocumentSyncOptions]'), ("optCompletionTriggerCharacters", 'Maybe[_coconut.typing.Sequence[str]]'), ("optCompletionAllCommitCharacters", 'Maybe[_coconut.typing.Sequence[str]]'), ("optSignatureHelpTriggerCharacters", 'Maybe[_coconut.typing.Sequence[str]]'), ("optSignatureHelpRetriggerCharacters", 'Maybe[_coconut.typing.Sequence[str]]'), ("optCodeActionKinds", 'Maybe[_coconut.typing.Sequence[(_coconut.Union[CodeActionKind, str])]]'), ("optDocumentOnTypeFormattingTriggerCharacters", 'Maybe[_coconut.typing.Sequence[str]]'), ("optExecuteCommandCommands", 'Maybe[_coconut.typing.Sequence[str]]'), ("optServerInfo", 'Maybe[ServerInfo]'), ("optSupportClientInitiatedProgress", 'bool'), ("optProgressStartDelay", 'int'), ("optProgressUpdateDelay", 'int'), ("optWorkspaceDidCreateFileOperationRegistrationOptions", 'Maybe[FileOperationRegistrationOptions]'), ("optWorkspaceWillCreateFileOperationRegistrationOptions", 'Maybe[FileOperationRegistrationOptions]'), ("optWorkspaceDidRenameFileOperationRegistrationOptions", 'Maybe[FileOperationRegistrationOptions]'), ("optWorkspaceWillRenameFileOperationRegistrationOptions", 'Maybe[FileOperationRegistrationOptions]'), ("optWorkspaceDidDeleteFileOperationRegistrationOptions", 'Maybe[FileOperationRegistrationOptions]'), ("optWorkspaceWillDeleteFileOperationRegistrationOptions", 'Maybe[FileOperationRegistrationOptions]')])):  #302 (line in Coconut source)
    """
    data Options = Options { ... }
    -- what a server tells its client besides which methods it handles.
    --  Progress is shown after optProgressStartDelay microseconds, and every
    --  optProgressUpdateDelay
    """  #339 (line in Coconut source)

    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ('optTextDocumentSync', 'optCompletionTriggerCharacters', 'optCompletionAllCommitCharacters', 'optSignatureHelpTriggerCharacters', 'optSignatureHelpRetriggerCharacters', 'optCodeActionKinds', 'optDocumentOnTypeFormattingTriggerCharacters', 'optExecuteCommandCommands', 'optServerInfo', 'optSupportClientInitiatedProgress', 'optProgressStartDelay', 'optProgressUpdateDelay', 'optWorkspaceDidCreateFileOperationRegistrationOptions', 'optWorkspaceWillCreateFileOperationRegistrationOptions', 'optWorkspaceDidRenameFileOperationRegistrationOptions', 'optWorkspaceWillRenameFileOperationRegistrationOptions', 'optWorkspaceDidDeleteFileOperationRegistrationOptions', 'optWorkspaceWillDeleteFileOperationRegistrationOptions')  #302 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        optTextDocumentSync: Maybe[TextDocumentSyncOptions]  #302 (line in Coconut source)
        optCompletionTriggerCharacters: Maybe[_coconut.typing.Sequence[str]]  #302 (line in Coconut source)
        optCompletionAllCommitCharacters: Maybe[_coconut.typing.Sequence[str]]  #302 (line in Coconut source)
        optSignatureHelpTriggerCharacters: Maybe[_coconut.typing.Sequence[str]]  #302 (line in Coconut source)
        optSignatureHelpRetriggerCharacters: Maybe[_coconut.typing.Sequence[str]]  #302 (line in Coconut source)
        optCodeActionKinds: Maybe[_coconut.typing.Sequence[(_coconut.Union[CodeActionKind, str])]]  #302 (line in Coconut source)
        optDocumentOnTypeFormattingTriggerCharacters: Maybe[_coconut.typing.Sequence[str]]  #302 (line in Coconut source)
        optExecuteCommandCommands: Maybe[_coconut.typing.Sequence[str]]  #302 (line in Coconut source)
        optServerInfo: Maybe[ServerInfo]  #302 (line in Coconut source)
        optSupportClientInitiatedProgress: bool  #302 (line in Coconut source)
        optProgressStartDelay: int  #302 (line in Coconut source)
        optProgressUpdateDelay: int  #302 (line in Coconut source)
        optWorkspaceDidCreateFileOperationRegistrationOptions: Maybe[FileOperationRegistrationOptions]  #302 (line in Coconut source)
        optWorkspaceWillCreateFileOperationRegistrationOptions: Maybe[FileOperationRegistrationOptions]  #302 (line in Coconut source)
        optWorkspaceDidRenameFileOperationRegistrationOptions: Maybe[FileOperationRegistrationOptions]  #302 (line in Coconut source)
        optWorkspaceWillRenameFileOperationRegistrationOptions: Maybe[FileOperationRegistrationOptions]  #302 (line in Coconut source)
        optWorkspaceDidDeleteFileOperationRegistrationOptions: Maybe[FileOperationRegistrationOptions]  #302 (line in Coconut source)
        optWorkspaceWillDeleteFileOperationRegistrationOptions: Maybe[FileOperationRegistrationOptions]  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #302 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #302 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (optTextDocumentSync, optCompletionTriggerCharacters, optCompletionAllCommitCharacters, optSignatureHelpTriggerCharacters, optSignatureHelpRetriggerCharacters, optCodeActionKinds, optDocumentOnTypeFormattingTriggerCharacters, optExecuteCommandCommands, optServerInfo, optSupportClientInitiatedProgress, optProgressStartDelay, optProgressUpdateDelay, optWorkspaceDidCreateFileOperationRegistrationOptions, optWorkspaceWillCreateFileOperationRegistrationOptions, optWorkspaceDidRenameFileOperationRegistrationOptions, optWorkspaceWillRenameFileOperationRegistrationOptions, optWorkspaceDidDeleteFileOperationRegistrationOptions, optWorkspaceWillDeleteFileOperationRegistrationOptions,) = _coconut.data_field_getters(18)  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)
    def __new__(cls,  #302 (line in Coconut source)
        optTextDocumentSync: Maybe[TextDocumentSyncOptions]=nothing,  #303 (line in Coconut source)
        optCompletionTriggerCharacters: Maybe[_coconut.typing.Sequence[str]]=nothing,  #304 (line in Coconut source)
        optCompletionAllCommitCharacters: Maybe[_coconut.typing.Sequence[str]]=nothing,  #305 (line in Coconut source)
        optSignatureHelpTriggerCharacters: Maybe[_coconut.typing.Sequence[str]]=nothing,  #306 (line in Coconut source)
        optSignatureHelpRetriggerCharacters: Maybe[_coconut.typing.Sequence[str]]=nothing,  #307 (line in Coconut source)
        optCodeActionKinds: Maybe[_coconut.typing.Sequence[(_coconut.Union[CodeActionKind, str])]]=nothing,  #308 (line in Coconut source)
        optDocumentOnTypeFormattingTriggerCharacters: Maybe[_coconut.typing.Sequence[str]]=nothing,  #309 (line in Coconut source)
        optExecuteCommandCommands: Maybe[_coconut.typing.Sequence[str]]=nothing,  #310 (line in Coconut source)
        optServerInfo: Maybe[ServerInfo]=nothing,  #311 (line in Coconut source)
        optSupportClientInitiatedProgress: bool=False,  #312 (line in Coconut source)
        optProgressStartDelay: int=0,  #313 (line in Coconut source)
        optProgressUpdateDelay: int=0,  #314 (line in Coconut source)
        optWorkspaceDidCreateFileOperationRegistrationOptions: Maybe[  #315 (line in Coconut source)
            FileOperationRegistrationOptions  #316 (line in Coconut source)
        ]=nothing,  #317 (line in Coconut source)
        optWorkspaceWillCreateFileOperationRegistrationOptions: Maybe[  #318 (line in Coconut source)
            FileOperationRegistrationOptions  #319 (line in Coconut source)
        ]=nothing,  #320 (line in Coconut source)
        optWorkspaceDidRenameFileOperationRegistrationOptions: Maybe[  #321 (line in Coconut source)
            FileOperationRegistrationOptions  #322 (line in Coconut source)
        ]=nothing,  #323 (line in Coconut source)
        optWorkspaceWillRenameFileOperationRegistrationOptions: Maybe[  #324 (line in Coconut source)
            FileOperationRegistrationOptions  #325 (line in Coconut source)
        ]=nothing,  #326 (line in Coconut source)
        optWorkspaceDidDeleteFileOperationRegistrationOptions: Maybe[  #327 (line in Coconut source)
            FileOperationRegistrationOptions  #328 (line in Coconut source)
        ]=nothing,  #329 (line in Coconut source)
        optWorkspaceWillDeleteFileOperationRegistrationOptions: Maybe[  #330 (line in Coconut source)
            FileOperationRegistrationOptions  #331 (line in Coconut source)
        ]=nothing):  #332 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (optTextDocumentSync, optCompletionTriggerCharacters, optCompletionAllCommitCharacters, optSignatureHelpTriggerCharacters, optSignatureHelpRetriggerCharacters, optCodeActionKinds, optDocumentOnTypeFormattingTriggerCharacters, optExecuteCommandCommands, optServerInfo, optSupportClientInitiatedProgress, optProgressStartDelay, optProgressUpdateDelay, optWorkspaceDidCreateFileOperationRegistrationOptions, optWorkspaceWillCreateFileOperationRegistrationOptions, optWorkspaceDidRenameFileOperationRegistrationOptions, optWorkspaceWillRenameFileOperationRegistrationOptions, optWorkspaceDidDeleteFileOperationRegistrationOptions, optWorkspaceWillDeleteFileOperationRegistrationOptions))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15], 16: __new__.__defaults__[16], 17: __new__.__defaults__[17]}  #302 (line in Coconut source)
        _field_defaults = {"optTextDocumentSync": __new__.__defaults__[0], "optCompletionTriggerCharacters": __new__.__defaults__[1], "optCompletionAllCommitCharacters": __new__.__defaults__[2], "optSignatureHelpTriggerCharacters": __new__.__defaults__[3], "optSignatureHelpRetriggerCharacters": __new__.__defaults__[4], "optCodeActionKinds": __new__.__defaults__[5], "optDocumentOnTypeFormattingTriggerCharacters": __new__.__defaults__[6], "optExecuteCommandCommands": __new__.__defaults__[7], "optServerInfo": __new__.__defaults__[8], "optSupportClientInitiatedProgress": __new__.__defaults__[9], "optProgressStartDelay": __new__.__defaults__[10], "optProgressUpdateDelay": __new__.__defaults__[11], "optWorkspaceDidCreateFileOperationRegistrationOptions": __new__.__defaults__[12], "optWorkspaceWillCreateFileOperationRegistrationOptions": __new__.__defaults__[13], "optWorkspaceDidRenameFileOperationRegistrationOptions": __new__.__defaults__[14], "optWorkspaceWillRenameFileOperationRegistrationOptions": __new__.__defaults__[15], "optWorkspaceDidDeleteFileOperationRegistrationOptions": __new__.__defaults__[16], "optWorkspaceWillDeleteFileOperationRegistrationOptions": __new__.__defaults__[17]}  #302 (line in Coconut source)

    @staticmethod  #341 (line in Coconut source)
    def __def__() -> Options:  #342 (line in Coconut source)
        return Options()  #342 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('optTextDocumentSync', 'optCompletionTriggerCharacters', 'optCompletionAllCommitCharacters', 'optSignatureHelpTriggerCharacters', 'optSignatureHelpRetriggerCharacters', 'optCodeActionKinds', 'optDocumentOnTypeFormattingTriggerCharacters', 'optExecuteCommandCommands', 'optServerInfo', 'optSupportClientInitiatedProgress', 'optProgressStartDelay', 'optProgressUpdateDelay', 'optWorkspaceDidCreateFileOperationRegistrationOptions', 'optWorkspaceWillCreateFileOperationRegistrationOptions', 'optWorkspaceDidRenameFileOperationRegistrationOptions', 'optWorkspaceWillRenameFileOperationRegistrationOptions', 'optWorkspaceDidDeleteFileOperationRegistrationOptions', 'optWorkspaceWillDeleteFileOperationRegistrationOptions'))  #342 (line in Coconut source)

defaultOptions = Options()  #345 (line in Coconut source)


def _no_handlers(_caps: ClientCapabilities) -> Handlers:  #348 (line in Coconut source)
    return Handlers()  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_handlers)  #348 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def _env_as_result(  #351 (line in Coconut source)
    env: LanguageContextEnv[T.Any],  #352 (line in Coconut source)
    _request: TRequestMessage[InitializeParams]  #353 (line in Coconut source)
    ) -> IO[Either[TResponseError[T.Any], T.Any]]:  #354 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(Right(env))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_env_as_result)  #351 (line in Coconut source)


def _run_with(env: LanguageContextEnv[T.Any]) -> Iso:  #358 (line in Coconut source)
    return Iso(_coconut_partial(runLspT, env), liftIO)  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_with)  #358 (line in Coconut source)


_coconut_typevar_Config_4 = _coconut.typing.TypeVar("_coconut_typevar_Config_4", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def _same_config(old: _coconut_typevar_Config_4, _v: Value) -> Either[str, _coconut_typevar_Config_4]:  #361 (line in Coconut source)
    return _coconut_tail_call_of(Right)(old)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_config)  #361 (line in Coconut source)


_coconut_typevar_Config_5 = _coconut.typing.TypeVar("_coconut_typevar_Config_5", infer_variance=True)  #364 (line in Coconut source)
if TYPE_CHECKING:  #364 (line in Coconut source)
    class _coconut_data_fields_ServerDefinition(_coconut.typing.Tuple['_coconut.typing.Callable[[ClientCapabilities], Handlers]', '_coconut_typevar_Config_5', 'str', '_coconut.typing.Callable[[_coconut_typevar_Config_5, Value], Either[str, _coconut_typevar_Config_5]]', '_coconut.typing.Callable[[_coconut_typevar_Config_5], T.Any]', '_coconut.typing.Callable[[LanguageContextEnv[_coconut_typevar_Config_5], TRequestMessage[InitializeParams]], IO[Either[TResponseError[T.Any], T.Any]]]', '_coconut.typing.Callable[[T.Any], Iso]', 'Options'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Config_5]):  #364 (line in Coconut source)
        __match_args__ = ('staticHandlers', 'defaultConfig', 'configSection', 'parseConfig', 'onConfigChange', 'doInitialize', 'interpretHandler', 'options')  #364 (line in Coconut source)
        def __new__(cls,  #364 (line in Coconut source)
            staticHandlers: '_coconut.typing.Callable[[ClientCapabilities], Handlers]',  #365 (line in Coconut source)
            defaultConfig: '_coconut_typevar_Config_5',  #366 (line in Coconut source)
            configSection: 'str',  #367 (line in Coconut source)
            parseConfig: '_coconut.typing.Callable[[_coconut_typevar_Config_5, Value], Either[str, _coconut_typevar_Config_5]]',  #368 (line in Coconut source)
            onConfigChange: '_coconut.typing.Callable[[_coconut_typevar_Config_5], T.Any]',  #369 (line in Coconut source)
            doInitialize: '_coconut.typing.Callable[[LanguageContextEnv[_coconut_typevar_Config_5], TRequestMessage[InitializeParams]], IO[Either[TResponseError[T.Any], T.Any]]]',  #370 (line in Coconut source)
            interpretHandler: '_coconut.typing.Callable[[T.Any], Iso]',  #373 (line in Coconut source)
            options: 'Options'):  #374 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #364 (line in Coconut source)
        @_coconut.property  #364 (line in Coconut source)
        def staticHandlers(self) -> '_coconut.typing.Callable[[ClientCapabilities], Handlers]':  #364 (line in Coconut source)
            raise _coconut.NotImplementedError()  #364 (line in Coconut source)
        @_coconut.property  #364 (line in Coconut source)
        def defaultConfig(self) -> '_coconut_typevar_Config_5':  #364 (line in Coconut source)
            raise _coconut.NotImplementedError()  #364 (line in Coconut source)
        @_coconut.property  #364 (line in Coconut source)
        def configSection(self) -> 'str':  #364 (line in Coconut source)
            raise _coconut.NotImplementedError()  #364 (line in Coconut source)
        @_coconut.property  #364 (line in Coconut source)
        def parseConfig(self) -> '_coconut.typing.Callable[[_coconut_typevar_Config_5, Value], Either[str, _coconut_typevar_Config_5]]':  #364 (line in Coconut source)
            raise _coconut.NotImplementedError()  #364 (line in Coconut source)
        @_coconut.property  #364 (line in Coconut source)
        def onConfigChange(self) -> '_coconut.typing.Callable[[_coconut_typevar_Config_5], T.Any]':  #364 (line in Coconut source)
            raise _coconut.NotImplementedError()  #364 (line in Coconut source)
        @_coconut.property  #364 (line in Coconut source)
        def doInitialize(self) -> '_coconut.typing.Callable[[LanguageContextEnv[_coconut_typevar_Config_5], TRequestMessage[InitializeParams]], IO[Either[TResponseError[T.Any], T.Any]]]':  #364 (line in Coconut source)
            raise _coconut.NotImplementedError()  #364 (line in Coconut source)
        @_coconut.property  #364 (line in Coconut source)
        def interpretHandler(self) -> '_coconut.typing.Callable[[T.Any], Iso]':  #364 (line in Coconut source)
            raise _coconut.NotImplementedError()  #364 (line in Coconut source)
        @_coconut.property  #364 (line in Coconut source)
        def options(self) -> 'Options':  #364 (line in Coconut source)
            raise _coconut.NotImplementedError()  #364 (line in Coconut source)
else:  #364 (line in Coconut source)
    class _coconut_data_fields_ServerDefinition(_coconut.NamedTuple("ServerDefinition", [("staticHandlers", '_coconut.typing.Callable[[ClientCapabilities], Handlers]'), ("defaultConfig", '_coconut_typevar_Config_5'), ("configSection", 'str'), ("parseConfig", '_coconut.typing.Callable[[_coconut_typevar_Config_5, Value], Either[str, _coconut_typevar_Config_5]]'), ("onConfigChange", '_coconut.typing.Callable[[_coconut_typevar_Config_5], T.Any]'), ("doInitialize", '_coconut.typing.Callable[[LanguageContextEnv[_coconut_typevar_Config_5], TRequestMessage[InitializeParams]], IO[Either[TResponseError[T.Any], T.Any]]]'), ("interpretHandler", '_coconut.typing.Callable[[T.Any], Iso]'), ("options", 'Options')]), _coconut.typing.Generic[_coconut_typevar_Config_5]):  #364 (line in Coconut source)
        __slots__ = ()  #364 (line in Coconut source)
class ServerDefinition(_coconut_data_fields_ServerDefinition[_coconut_typevar_Config_5], _coconut.typing.Generic[_coconut_typevar_Config_5]):  #364 (line in Coconut source)
    """
    data ServerDefinition config = forall m a. ServerDefinition
      { defaultConfig :: config, configSection :: Text, parseConfig :: config -> Value -> Either Text config
      , onConfigChange :: config -> m (), doInitialize :: LanguageContextEnv config -> TMessage Method_Initialize -> IO (Either (TResponseError Method_Initialize) a)
      , staticHandlers :: ClientCapabilities -> Handlers m, interpretHandler :: a -> (m <~> IO), options :: Options }
    -- by default, handlers are actions in LspM
    """  #382 (line in Coconut source)


    # Sending


    __slots__ = ()  #364 (line in Coconut source)
    _coconut_is_data = True  #364 (line in Coconut source)
    __match_args__ = ('staticHandlers', 'defaultConfig', 'configSection', 'parseConfig', 'onConfigChange', 'doInitialize', 'interpretHandler', 'options')  #364 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #364 (line in Coconut source)
    def __eq__(self, other):  #364 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #364 (line in Coconut source)
    def __hash__(self):  #364 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #364 (line in Coconut source)
    if not TYPE_CHECKING:  #364 (line in Coconut source)
        staticHandlers: _coconut.typing.Callable[[ClientCapabilities], Handlers]  #364 (line in Coconut source)
        defaultConfig: _coconut_typevar_Config_5  #364 (line in Coconut source)
        configSection: str  #364 (line in Coconut source)
        parseConfig: _coconut.typing.Callable[[_coconut_typevar_Config_5, Value], Either[str, _coconut_typevar_Config_5]]  #364 (line in Coconut source)
        onConfigChange: _coconut.typing.Callable[[_coconut_typevar_Config_5], T.Any]  #364 (line in Coconut source)
        doInitialize: _coconut.typing.Callable[[LanguageContextEnv[_coconut_typevar_Config_5], TRequestMessage[InitializeParams]], IO[Either[TResponseError[T.Any], T.Any]]]  #364 (line in Coconut source)
        interpretHandler: _coconut.typing.Callable[[T.Any], Iso]  #364 (line in Coconut source)
        options: Options  #364 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #364 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #364 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #364 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #364 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #364 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #364 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (staticHandlers, defaultConfig, configSection, parseConfig, onConfigChange, doInitialize, interpretHandler, options,) = _coconut.data_field_getters(8)  #364 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #364 (line in Coconut source)
    def __new__(cls,  #364 (line in Coconut source)
        staticHandlers: _coconut.typing.Callable[[ClientCapabilities], Handlers]=_no_handlers,  #365 (line in Coconut source)
        defaultConfig: _coconut_typevar_Config_5=None,  #366 (line in Coconut source)
        configSection: str="",  #367 (line in Coconut source)
        parseConfig: _coconut.typing.Callable[[_coconut_typevar_Config_5, Value], Either[str, _coconut_typevar_Config_5]]=_same_config,  #368 (line in Coconut source)
        onConfigChange: _coconut.typing.Callable[[_coconut_typevar_Config_5], T.Any]=const(pure(())),  #369 (line in Coconut source)
        doInitialize:  #370 (line in Coconut source)
            _coconut.typing.Callable[[LanguageContextEnv[_coconut_typevar_Config_5], TRequestMessage[InitializeParams]],  #371 (line in Coconut source)
        IO[Either[TResponseError[T.Any], T.Any]]]=_env_as_result,  #372 (line in Coconut source)
        interpretHandler: _coconut.typing.Callable[[T.Any], Iso]=_run_with,  #373 (line in Coconut source)
        options: Options=defaultOptions):  #374 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (staticHandlers, defaultConfig, configSection, parseConfig, onConfigChange, doInitialize, interpretHandler, options))  #364 (line in Coconut source)
    if not TYPE_CHECKING:  #364 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #364 (line in Coconut source)
        _field_defaults = {"staticHandlers": __new__.__defaults__[0], "defaultConfig": __new__.__defaults__[1], "configSection": __new__.__defaults__[2], "parseConfig": __new__.__defaults__[3], "onConfigChange": __new__.__defaults__[4], "doInitialize": __new__.__defaults__[5], "interpretHandler": __new__.__defaults__[6], "options": __new__.__defaults__[7]}  #364 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('staticHandlers', 'defaultConfig', 'configSection', 'parseConfig', 'onConfigChange', 'doInitialize', 'interpretHandler', 'options'))  #364 (line in Coconut source)

@_coconut_tco  #388 (line in Coconut source)
def sendToClient(message: FromServerMessage[T.Any]) -> T.Any:  #388 (line in Coconut source)
    """
    sendToClient :: MonadLsp config m => FromServerMessage -> m ()
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(_with_env)(_coconut.operator.methodcaller("resSendMessage", message))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendToClient)  #388 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #395 (line in Coconut source)

@_coconut_tco  #398 (line in Coconut source)
def sendNotification(m: _coconut.typing.Union[Notification[_coconut_typevar_P_4], CustomMethod], params: _coconut_typevar_P_4) -> T.Any:  #395 (line in Coconut source)
    """
    sendNotification :: MonadLsp config f => SServerMethod m -> MessageParams m -> f ()
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(sendToClient)(FromServerMess(m, TNotificationMessage(m, params)))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendNotification)  #395 (line in Coconut source)


_coconut_typevar_P_5 = _coconut.typing.TypeVar("_coconut_typevar_P_5", infer_variance=True)  #402 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #402 (line in Coconut source)

@_coconut_tco  #410 (line in Coconut source)
def sendRequest(  #402 (line in Coconut source)
    m: _coconut.typing.Union[Request[_coconut_typevar_P_5, _coconut_typevar_R_3], CustomMethod],  #403 (line in Coconut source)
    params: _coconut_typevar_P_5,  #404 (line in Coconut source)
    handler: _coconut.typing.Callable[[Either[TResponseError[T.Any], _coconut_typevar_R_3]], T.Any]  #405 (line in Coconut source)
    ) -> T.Any:  #406 (line in Coconut source)
    """
    sendRequest :: MonadLsp config f => SServerMethod m -> MessageParams m -> (Either (TResponseError m) (MessageResult m) -> f ()) -> f (LspId m)
    -- the handler runs when the client has answered
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of((bind))(withRunInIO(lambda run: pure(_coconut_base_compose(handler, (run, 0, False)))),  #411 (line in Coconut source)
        (lambda callback: (bind)(freshLspId,  #412 (line in Coconut source)
            (lambda i:  #413 (line in Coconut source)
            (seqM)(  #418 (line in Coconut source)
            (seqM)(  #417 (line in Coconut source)
            _stating(  #413 (line in Coconut source)
                ((lambda _coconut_obj: _coconut_obj.resPendingResponses) if TYPE_CHECKING else _coconut.operator.attrgetter("resPendingResponses")),  #414 (line in Coconut source)
                lambda pending: ((), frozendict({**pending, i: (m, callback)}))),  #415 (line in Coconut source)
            sendToClient(FromServerMess(m, TRequestMessage(i, m, params)))),  #417 (line in Coconut source)
            pure(i))))))  #418 (line in Coconut source)


#: freshLspId :: MonadLsp config m => m Int32
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendRequest)  #402 (line in Coconut source)


freshLspId: T.Any = _stating(((lambda _coconut_obj: _coconut_obj.resLspId) if TYPE_CHECKING else _coconut.operator.attrgetter("resLspId")), lambda n: (n, n + 1))  #424 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #424 (line in Coconut source)


# Documents


#: getVirtualFiles :: MonadLsp config m => m VFS
getVirtualFiles: T.Any = _with_state(  #431 (line in Coconut source)
    lambda state: readTVarIO(state.resVFS).__fmap__(((lambda _coconut_obj: _coconut_obj.vfsData) if TYPE_CHECKING else _coconut.operator.attrgetter("vfsData"))))  #432 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #431 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def getVirtualFile(uri: NormalizedUri) -> T.Any:  #436 (line in Coconut source)
    """
    getVirtualFile :: MonadLsp config m => NormalizedUri -> m (Maybe VirtualFile)
    -- a document that's open
    """  #440 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getVirtualFiles, (lambda vfs: pure(_open_file(vfs, uri))))  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getVirtualFile)  #436 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def _open_file(vfs: VFS, uri: NormalizedUri) -> Maybe[VirtualFile]:  #444 (line in Coconut source)
    _coconut_where_file_0 = vfs.vfsMap.get(uri)  #446 (line in Coconut source)


    if (isinstance)(_coconut_where_file_0, VirtualFile):  #445 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_file_0)  #445 (line in Coconut source)
    return nothing  #445 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_file)  #444 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def getVersionedTextDoc(doc: TextDocumentIdentifier) -> T.Any:  #449 (line in Coconut source)
    """
    getVersionedTextDoc :: MonadLsp config m => TextDocumentIdentifier -> m VersionedTextDocumentIdentifier
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getVirtualFile(toNormalizedUri(doc.uri)),  #453 (line in Coconut source)
        (lambda file: pure(  #454 (line in Coconut source)
            VersionedTextDocumentIdentifier(doc.uri, maybe(0, ((lambda _coconut_obj: _coconut_obj.lsp_version) if TYPE_CHECKING else _coconut.operator.attrgetter("lsp_version")), file)))))  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getVersionedTextDoc)  #449 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def persistVirtualFile(  #460 (line in Coconut source)
    logger: LogAction[VfsLog],  #461 (line in Coconut source)
    directory: str,  #462 (line in Coconut source)
    uri: NormalizedUri  #463 (line in Coconut source)
    ) -> T.Any:  #464 (line in Coconut source)
    """
    persistVirtualFile :: MonadLsp config m => LogAction m (WithSeverity VfsLog) -> FilePath -> NormalizedUri -> m (Maybe FilePath)
    -- writes an open document to a file of its own, for programs that only read files
    """  #468 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_stating(((lambda _coconut_obj: _coconut_obj.resVFS) if TYPE_CHECKING else _coconut.operator.attrgetter("resVFS")), _coconut_partial(_persisted, directory, uri)), _coconut_partial(_write_persisted, logger))  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(persistVirtualFile)  #460 (line in Coconut source)


if TYPE_CHECKING:  #472 (line in Coconut source)
    @_coconut_tco  #472 (line in Coconut source)
    def _write_persisted(logger: LogAction[VfsLog], found: Maybe[(_coconut.typing.Tuple[str, IO[T.Any]])]) -> T.Any:  #472 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #472 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #472 (line in Coconut source)
                pass  #472 (line in Coconut source)
            elif _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #472 (line in Coconut source)
                _coconut.match_unhandled(found)  #472 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #472 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #472 (line in Coconut source)
                    pass  #472 (line in Coconut source)
                else:  #472 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #472 (line in Coconut source)
            else:  #472 (line in Coconut source)
                _coconut.match_must_be_total(found)  #472 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #474 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #475 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #474 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_0):  #474 (line in Coconut source)
            return pure(nothing)  #474 (line in Coconut source)
        if _coconut.isinstance(found, Just) and _coconut.bool():  #475 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #475 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #475 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #475 (line in Coconut source)
            name = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #475 (line in Coconut source)
            write = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #475 (line in Coconut source)
            return (seqM)((bind)(liftIO(write), _coconut_partial(mapM_, logger)), pure(Just(name)))  #476 (line in Coconut source)


        raise _coconut.NotImplementedError  #472 (line in Coconut source)
else:  #472 (line in Coconut source)
    @_coconut_tco  #472 (line in Coconut source)
    @_coconut_match_params('2 logger, found', {"logger": 'LogAction[VfsLog]', "found": 'Maybe[(_coconut.typing.Tuple[str, IO[T.Any]])]', "return": 'T.Any'})  #472 (line in Coconut source)
    def _write_persisted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #472 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #472 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #472 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #472 (line in Coconut source)
        if not _coconut_match_check_2:  #474 (line in Coconut source)
            if _coconut_match_args_len == 2:  #474 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #474 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #474 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #474 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #474 (line in Coconut source)
                        if not _coconut_match_kwargs:  #474 (line in Coconut source)
                            _coconut_match_check_2 = True  #474 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #474 (line in Coconut source)
                        _coconut_match_check_2 = None  #474 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, Nothing, 'Nothing', 0, ())  #474 (line in Coconut source)
            if _coconut_match_check_2:  #474 (line in Coconut source)

                return _coconut_tail_call_of(pure)(nothing)  #474 (line in Coconut source)

        if not _coconut_match_check_2:  #475 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("logger" not in _coconut_match_kwargs):  #475 (line in Coconut source)
                _coconut_match_set_name_logger = _coconut_match_args[0]  #475 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #475 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #475 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #475 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #475 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18[0]  #475 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2):  #475 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_19[0]  #475 (line in Coconut source)
                            _coconut_match_set_name_write = _coconut_match_temp_19[1]  #475 (line in Coconut source)
                            if not _coconut_match_kwargs:  #475 (line in Coconut source)
                                _coconut_match_check_2 = True  #475 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #475 (line in Coconut source)
                        _coconut_match_check_2 = None  #475 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #475 (line in Coconut source)
            if _coconut_match_check_2:  #475 (line in Coconut source)
                logger = _coconut_match_set_name_logger  #475 (line in Coconut source)
                name = _coconut_match_set_name_name  #475 (line in Coconut source)
                write = _coconut_match_set_name_write  #475 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #475 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(logger, Just((name, write)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #475 (line in Coconut source)

                return _coconut_tail_call_of((seqM))((bind)(liftIO(write), _coconut_partial(mapM_, logger)), pure(Just(name)))  #476 (line in Coconut source)



        if not _coconut_match_check_2:  #472 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write_persisted', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #472 (line in Coconut source)




def _persisted(  #479 (line in Coconut source)
    directory: str,  #480 (line in Coconut source)
    uri: NormalizedUri,  #481 (line in Coconut source)
    files: VFSData) -> (  #482 (line in Coconut source)
    _coconut.typing.Tuple[Maybe[(_coconut.typing.Tuple[str, IO[T.Any]])], VFSData]):  #483 (line in Coconut source)
    _coconut_where_found_0 = persistFileVFS(directory, files.vfsData, uri)  #499 (line in Coconut source)


    #: reverseFileMap :: MonadLsp config m => m (FilePath -> FilePath)
    #: -- the file that a document is of, from the one that persistVirtualFile made
    return (  #484 (line in Coconut source)
        _coconut_where_found_0,  #485 (line in Coconut source)
        files._replace(  #486 (line in Coconut source)
            reverseMap=frozendict({  #487 (line in Coconut source)
                    **files.reverseMap, **{  #489 (line in Coconut source)
                        name: path  #491 (line in Coconut source)
                        for name, _ in maybeToList(_coconut_where_found_0)  #492 (line in Coconut source)
                        for path in maybeToList(uriToFilePath(fromNormalizedUri(uri)))}})))  #493 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_persisted)  #479 (line in Coconut source)


reverseFileMap: T.Any = _with_state(  #504 (line in Coconut source)
    lambda state: readTVarIO(state.resVFS).__fmap__(  #505 (line in Coconut source)
        lambda files: lambda path: files.reverseMap.get(path, path)))  #506 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #504 (line in Coconut source)


# What the client said


#: getConfig :: MonadLsp config m => m config
getConfig: T.Any = _with_state(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.resConfig) if TYPE_CHECKING else _coconut.operator.attrgetter("resConfig")), (readTVarIO, 0, False)))  #515 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #515 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def setConfig(config: T.Any) -> T.Any:  #518 (line in Coconut source)
    """
    setConfig :: MonadLsp config m => config -> m ()
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(_stating)(((lambda _coconut_obj: _coconut_obj.resConfig) if TYPE_CHECKING else _coconut.operator.attrgetter("resConfig")), lambda _old: ((), config))  #522 (line in Coconut source)


#: getClientCapabilities :: MonadLsp config m => m ClientCapabilities
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setConfig)  #518 (line in Coconut source)


getClientCapabilities: T.Any = _with_env(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.resClientCapabilities) if TYPE_CHECKING else _coconut.operator.attrgetter("resClientCapabilities")), (IO.__pure__, 0, False)))  #526 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #526 (line in Coconut source)

#: getRootPath :: MonadLsp config m => m (Maybe FilePath)
getRootPath: T.Any = _with_env(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.resRootPath) if TYPE_CHECKING else _coconut.operator.attrgetter("resRootPath")), (IO.__pure__, 0, False)))  #529 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #529 (line in Coconut source)


def _supports(m: Method, caps: ClientCapabilities) -> bool:  #532 (line in Coconut source)
    """Whether a capability that's a boolean is there."""  #533 (line in Coconut source)
    return view(clientCapability(m), caps) == Just(True)  #534 (line in Coconut source)


#: getWorkspaceFolders :: MonadLsp config m => m (Maybe [WorkspaceFolder])
#: -- Nothing if the client doesn't have any such thing
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_supports)  #532 (line in Coconut source)


getWorkspaceFolders: T.Any = _with_env(  #539 (line in Coconut source)
    lambda env: readTVarIO(env.resState.resWorkspaceFolders).__fmap__(  #540 (line in Coconut source)
        lambda folders: Just(folders)  #541 (line in Coconut source)
        if _supports(SMethod_WorkspaceWorkspaceFolders, env.resClientCapabilities)  #542 (line in Coconut source)
        else nothing))  #543 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #539 (line in Coconut source)


# Capabilities


@_coconut_tco  #551 (line in Coconut source)
def registerCapability(  #551 (line in Coconut source)
    logger: LogAction[LspCoreLog],  #552 (line in Coconut source)
    m: _coconut.typing.Union[Request[T.Any, T.Any], Notification[T.Any]],  #553 (line in Coconut source)
    options: T.Any,  #554 (line in Coconut source)
    handler: _coconut.typing.Callable[..., T.Any]  #555 (line in Coconut source)
    ) -> T.Any:  #556 (line in Coconut source)
    """
    registerCapability :: MonadLsp config f => LogAction f (WithSeverity LspCoreLog) -> SClientMethod m -> RegistrationOptions m -> Handler f m -> f (Maybe (RegistrationToken m))
    -- starts handling a method, or gives Nothing if it has a handler already, or
    --  the client can't be told
    """  #561 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLspEnv,  #562 (line in Coconut source)
        (lambda env: pure(nothing)  #563 (line in Coconut source)
        if m.method in env.resHandlers.reqHandlers  #564 (line in Coconut source)
        or m.method in env.resHandlers.notHandlers  #565 (line in Coconut source)
        else (bind)(trySendRegistration(logger, m, options), _coconut_partial(_remember, m, handler))))  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerCapability)  #551 (line in Coconut source)


if TYPE_CHECKING:  #570 (line in Coconut source)
    @_coconut_tco  #570 (line in Coconut source)
    def _remember(m: _coconut.typing.Union[Request[T.Any, T.Any], Notification[T.Any]], handler: _coconut.typing.Callable[..., T.Any], token: Maybe[RegistrationToken]) -> T.Any:  #570 (line in Coconut source)
        """Adds the handler of a method that the client knows of now."""  #570 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #570 (line in Coconut source)
            if _coconut.isinstance(token, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(token, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #570 (line in Coconut source)
                pass  #570 (line in Coconut source)
            else:  #570 (line in Coconut source)
                _coconut.match_must_be_total(token)  #570 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #577 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #578 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #577 (line in Coconut source)
        if _coconut.is_instance(token, _coconut_case_instance_1):  #577 (line in Coconut source)
            return pure(nothing)  #577 (line in Coconut source)
        if _coconut.isinstance(token, Just):  #578 (line in Coconut source)
            _coconut_case_token_0 = token  #578 (line in Coconut source)
            return (bind)(withRunInIO(lambda run: pure(Iso(run, liftIO))),  #579 (line in Coconut source)
                (lambda nat: _stating(  #580 (line in Coconut source)
                    ((lambda _coconut_obj: _coconut_obj.resRegistrations) if TYPE_CHECKING else _coconut.operator.attrgetter("resRegistrations")),  #581 (line in Coconut source)
                    lambda known:  #582 (line in Coconut source)
                        (_coconut_case_token_0,  #583 (line in Coconut source)
                        frozendict({  #584 (line in Coconut source)
                                **known,  #586 (line in Coconut source)
                                m.method: transmuteHandlers(  #587 (line in Coconut source)
                                    nat,  #588 (line in Coconut source)
                                    requestHandler(m, handler)  #589 (line in Coconut source)
                                    if (isinstance)(m, Request)  #590 (line in Coconut source)
                                    else notificationHandler(m, handler))})))))  #591 (line in Coconut source)


        raise _coconut.NotImplementedError  #570 (line in Coconut source)
else:  #570 (line in Coconut source)
    @_coconut_tco  #570 (line in Coconut source)
    @_coconut_match_params('0 m, handler, token', {"m": '_coconut.typing.Union[Request[T.Any, T.Any], Notification[T.Any]]', "handler": '_coconut.typing.Callable[..., T.Any]', "token": 'Maybe[RegistrationToken]', "return": 'T.Any'})  #570 (line in Coconut source)
    def _remember(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #570 (line in Coconut source)
        """Adds the handler of a method that the client knows of now."""  #570 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #570 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #570 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #570 (line in Coconut source)
        if not _coconut_match_check_3:  #577 (line in Coconut source)
            if _coconut_match_args_len == 3:  #577 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2]  #577 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #577 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #577 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #577 (line in Coconut source)
                        if not _coconut_match_kwargs:  #577 (line in Coconut source)
                            _coconut_match_check_3 = True  #577 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #577 (line in Coconut source)
                        _coconut_match_check_3 = None  #577 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_20, Nothing, 'Nothing', 0, ())  #577 (line in Coconut source)
            if _coconut_match_check_3:  #577 (line in Coconut source)

                return _coconut_tail_call_of(pure)(nothing)  #577 (line in Coconut source)

        if not _coconut_match_check_3:  #578 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("token" in _coconut_match_kwargs)):  #578 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #578 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #578 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("token")  #578 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #578 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_22  #578 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_23  #578 (line in Coconut source)
                    _coconut_match_set_name_token = _coconut_match_temp_24  #578 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  # type: _coconut_matched_fields  #578 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #578 (line in Coconut source)
                        if not _coconut_match_kwargs:  #578 (line in Coconut source)
                            _coconut_match_check_3 = True  #578 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #578 (line in Coconut source)
                        _coconut_match_check_3 = None  #578 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, Just, 'Just', 1, ())  #578 (line in Coconut source)
            if _coconut_match_check_3:  #578 (line in Coconut source)
                m = _coconut_match_set_name_m  #578 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #578 (line in Coconut source)
                token = _coconut_match_set_name_token  #578 (line in Coconut source)

                return _coconut_tail_call_of((bind))(withRunInIO(lambda run: pure(Iso(run, liftIO))),  #579 (line in Coconut source)
                    (lambda nat: _stating(  #580 (line in Coconut source)
                        ((lambda _coconut_obj: _coconut_obj.resRegistrations) if TYPE_CHECKING else _coconut.operator.attrgetter("resRegistrations")),  #581 (line in Coconut source)
                        lambda known: (  #582 (line in Coconut source)
                            token,  #583 (line in Coconut source)
                            frozendict({  #584 (line in Coconut source)
                                    **known,  #586 (line in Coconut source)
                                    m.method: transmuteHandlers(  #587 (line in Coconut source)
                                        nat,  #588 (line in Coconut source)
                                        requestHandler(m, handler)  #589 (line in Coconut source)
                                        if (isinstance)(m, Request)  #590 (line in Coconut source)
                                        else notificationHandler(m, handler))})))))  #591 (line in Coconut source)



        if not _coconut_match_check_3:  #570 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _remember', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #570 (line in Coconut source)




@_coconut_tco  #600 (line in Coconut source)
def trySendRegistration(  #600 (line in Coconut source)
    logger: LogAction[LspCoreLog],  #601 (line in Coconut source)
    m: _coconut.typing.Union[Request[T.Any, T.Any], Notification[T.Any]],  #602 (line in Coconut source)
    options: T.Any  #603 (line in Coconut source)
    ) -> T.Any:  #604 (line in Coconut source)
    """
    trySendRegistration :: MonadLsp config f => LogAction f (WithSeverity LspCoreLog) -> SClientMethod m -> RegistrationOptions m -> f (Maybe (RegistrationToken m))
    """  #607 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getClientCapabilities,  #608 (line in Coconut source)
        (lambda caps: (bind)(freshLspId, (_coconut_base_compose(str, (_coconut_partial(_register, m, options), 0, False))))  #609 (line in Coconut source)
        if dynamicRegistrationSupported(m, caps)  #610 (line in Coconut source)
        else (seqM)(logger(WithSeverity(CantRegister(m), Severity.Warning)), pure(nothing))))  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trySendRegistration)  #600 (line in Coconut source)


@_coconut_tco  #615 (line in Coconut source)
def _register(  #615 (line in Coconut source)
    m: _coconut.typing.Union[Request[T.Any, T.Any], Notification[T.Any]],  #616 (line in Coconut source)
    options: T.Any,  #617 (line in Coconut source)
    i: str  #618 (line in Coconut source)
    ) -> T.Any:  #619 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(sendRequest(  #620 (line in Coconut source)
        SMethod_ClientRegisterCapability,  #621 (line in Coconut source)
        RegistrationParams(  #622 (line in Coconut source)
            [toUntypedRegistration(TRegistration(i, m, Just(options))),]),  #623 (line in Coconut source)
        lambda _result: pure(())),  #625 (line in Coconut source)
        pure(Just(RegistrationToken(m, i))))  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_register)  #615 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def unregisterCapability(token: RegistrationToken) -> T.Any:  #629 (line in Coconut source)
    """
    unregisterCapability :: MonadLsp config f => RegistrationToken m -> f ()
    """  #632 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((seqM)(_stating(  #633 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.resRegistrations) if TYPE_CHECKING else _coconut.operator.attrgetter("resRegistrations")),  #634 (line in Coconut source)
        lambda known: ((),  #635 (line in Coconut source)
            frozendict({  #637 (line in Coconut source)
                    name: handlers  #639 (line in Coconut source)
                    for name, handlers in known.items()  #640 (line in Coconut source)
                    if name != token.method.method}))),  #641 (line in Coconut source)
        sendRequest(  #645 (line in Coconut source)
        SMethod_ClientUnregisterCapability,  #646 (line in Coconut source)
        UnregistrationParams([  #647 (line in Coconut source)
                toUntypedUnregistration(  #649 (line in Coconut source)
                    TUnregistration(token.registrationId, token.method)),]),  #650 (line in Coconut source)
        lambda _result: pure(()))),  #654 (line in Coconut source)
        pure(()))  #655 (line in Coconut source)


# Diagnostics


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unregisterCapability)  #629 (line in Coconut source)


@_coconut_tco  #661 (line in Coconut source)
def _publish(params: _coconut.typing.Iterable[Maybe[PublishDiagnosticsParams]]) -> T.Any:  #661 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(_coconut_partial(sendNotification, SMethod_TextDocumentPublishDiagnostics), catMaybes(params))  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_publish)  #661 (line in Coconut source)


@_coconut_tco  #665 (line in Coconut source)
def publishDiagnostics(  #665 (line in Coconut source)
    most: int,  #666 (line in Coconut source)
    uri: NormalizedUri,  #667 (line in Coconut source)
    version: Maybe[int],  #668 (line in Coconut source)
    found: DiagnosticsBySource  #669 (line in Coconut source)
    ) -> T.Any:  #670 (line in Coconut source)
    """
    publishDiagnostics :: MonadLsp config m => Int -> NormalizedUri -> Maybe Int32 -> DiagnosticsBySource -> m ()
    -- sends the client at most so many problems of a document, along with those
    --  that other sources found in the same version of it
    """  #675 (line in Coconut source)
    return _coconut_tail_call_of(_updating)(  #676 (line in Coconut source)
        lambda store: updateDiagnostics(store, uri, version, found),  #677 (line in Coconut source)
        lambda store: [getDiagnosticParamsFor(most, store, uri),])  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(publishDiagnostics)  #665 (line in Coconut source)


@_coconut_tco  #682 (line in Coconut source)
def _updating(  #682 (line in Coconut source)
    change: _coconut.typing.Callable[[DiagnosticStore], DiagnosticStore],  #683 (line in Coconut source)
    report: _coconut.typing.Callable[[DiagnosticStore], _coconut.typing.Iterable[Maybe[PublishDiagnosticsParams]]]  #684 (line in Coconut source)
    ) -> T.Any:  #685 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_stating(((lambda _coconut_obj: _coconut_obj.resDiagnostics) if TYPE_CHECKING else _coconut.operator.attrgetter("resDiagnostics")), _coconut_base_compose(change, ((lambda new: (new, new)), 0, False))),  #686 (line in Coconut source)
        (_coconut_base_compose(report, (_publish, 0, False))))  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updating)  #682 (line in Coconut source)


def _reports(  #691 (line in Coconut source)
    most: int,  #692 (line in Coconut source)
    store: DiagnosticStore  #693 (line in Coconut source)
    ) -> T.List[Maybe[PublishDiagnosticsParams]]:  #694 (line in Coconut source)
    return [getDiagnosticParamsFor(most, store, uri) for uri in store]  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reports)  #691 (line in Coconut source)


@_coconut_tco  #698 (line in Coconut source)
def flushDiagnosticsBySource(most: int, source: Maybe[str]) -> T.Any:  #698 (line in Coconut source)
    """
    flushDiagnosticsBySource :: MonadLsp config m => Int -> Maybe Text -> m ()
    -- takes back everything that a source found
    """  #702 (line in Coconut source)
    return _coconut_tail_call_of(_updating)(_coconut_complex_partial(flushBySource, {1: source}, 2, ()), _coconut_partial(_reports, most))  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushDiagnosticsBySource)  #698 (line in Coconut source)


@_coconut_tco  #706 (line in Coconut source)
def flushDiagnosticsBySourceAndUri(  #706 (line in Coconut source)
    most: int,  #707 (line in Coconut source)
    source: Maybe[str],  #708 (line in Coconut source)
    uri: NormalizedUri  #709 (line in Coconut source)
    ) -> T.Any:  #710 (line in Coconut source)
    """
    flushDiagnosticsBySourceAndUri :: MonadLsp config m => Int -> Maybe Text -> NormalizedUri -> m ()
    """  #713 (line in Coconut source)
    return _coconut_tail_call_of(_updating)(_coconut_complex_partial(flushBySourceAndUri, {1: source, 2: uri}, 3, ()), _coconut_partial(_reports, most))  #714 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushDiagnosticsBySourceAndUri)  #706 (line in Coconut source)


@_coconut_tco  #717 (line in Coconut source)
def reverseSortEdit(edit: WorkspaceEdit) -> WorkspaceEdit:  #717 (line in Coconut source)
    """
    reverseSortEdit :: WorkspaceEdit -> WorkspaceEdit
    -- with the last changes of each document first, so that none of them moves another
    """  #721 (line in Coconut source)
    return _coconut_tail_call_of(edit._replace)(  #722 (line in Coconut source)
        changes=edit.changes.__fmap__(_coconut_partial(fmap, _last_first)),  #723 (line in Coconut source)
        documentChanges=edit.documentChanges.__fmap__(  #724 (line in Coconut source)
            lambda changes: [  #725 (line in Coconut source)
                change._replace(edits=_last_first(change.edits))  #726 (line in Coconut source)
                if (isinstance)(change, TextDocumentEdit)  #727 (line in Coconut source)
                else change  #728 (line in Coconut source)
                for change in changes]))  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverseSortEdit)  #717 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #735 (line in Coconut source)

@_coconut_tco  #736 (line in Coconut source)
def _last_first(edits: _coconut.typing.Sequence[_coconut_typevar_E_0]) -> T.List[_coconut_typevar_E_0]:  #735 (line in Coconut source)
    return _coconut_tail_call_of(sorted)(edits, key=lambda edit: T.cast(T.Any, edit).range_, reverse=True)  #736 (line in Coconut source)


# Settings


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_first)  #735 (line in Coconut source)


@_coconut_tco  #742 (line in Coconut source)
def tryChangeConfig(logger: LogAction[LspCoreLog], config: Value) -> T.Any:  #742 (line in Coconut source)
    """
    tryChangeConfig :: (m ~ LspM config) => LogAction m (WithSeverity LspCoreLog) -> Value -> m ()
    """  #745 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLspEnv,  #746 (line in Coconut source)
        (lambda env: (bind)(_stating(((lambda _coconut_obj: _coconut_obj.resConfig) if TYPE_CHECKING else _coconut.operator.attrgetter("resConfig")), _coconut_partial(_parsed_config, env.resParseConfig, config)), _coconut_lambda_partial(either,  #747 (line in Coconut source)
            lambda problem: logger(  #748 (line in Coconut source)
                WithSeverity(ConfigurationParseError(config, problem), Severity.Warning)),  #749 (line in Coconut source)
            lambda new:  #751 (line in Coconut source)
            (seqM)(  #752 (line in Coconut source)
            logger(WithSeverity(NewConfig(config), Severity.Debug)),  #751 (line in Coconut source)
            liftIO(env.resOnConfigChange(new)))))))  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryChangeConfig)  #742 (line in Coconut source)


def _parsed_config(  #757 (line in Coconut source)
    parse: _coconut.typing.Callable[[T.Any, Value], Either[str, T.Any]],  #758 (line in Coconut source)
    config: Value,  #759 (line in Coconut source)
    old: T.Any) -> (  #760 (line in Coconut source)
    _coconut.typing.Tuple[Either[str, T.Any], T.Any]):  #761 (line in Coconut source)
    _coconut_where_result_0 = parse(old, config)  #763 (line in Coconut source)


    return (_coconut_where_result_0, either(const(old), ident, _coconut_where_result_0))  #762 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed_config)  #757 (line in Coconut source)


@_coconut_tco  #766 (line in Coconut source)
def requestConfigUpdate(logger: LogAction[LspCoreLog]) -> T.Any:  #766 (line in Coconut source)
    """
    requestConfigUpdate :: (m ~ LspM config) => LogAction m (WithSeverity LspCoreLog) -> m ()
    -- asks the client for its settings
    """  #770 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLspEnv,  #771 (line in Coconut source)
        (lambda env:  #772 (line in Coconut source)
        (seqM)(  #776 (line in Coconut source)
        sendRequest(  #772 (line in Coconut source)
            SMethod_WorkspaceConfiguration,  #773 (line in Coconut source)
            ConfigurationParams([ConfigurationItem(section=Just(env.resConfigSection)),]),  #774 (line in Coconut source)
            _coconut_partial(_new_config, logger)),  #775 (line in Coconut source)
        pure(()))  #776 (line in Coconut source)
        if _supports(SMethod_WorkspaceConfiguration, env.resClientCapabilities)  #777 (line in Coconut source)
        else logger(WithSeverity(ConfigurationNotSupported(), Severity.Debug))))  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestConfigUpdate)  #766 (line in Coconut source)


if TYPE_CHECKING:  #782 (line in Coconut source)
    @_coconut_tco  #782 (line in Coconut source)
    def _new_config(logger: LogAction[LspCoreLog], answer: Either[TResponseError[T.Any], _coconut.typing.Sequence[Value]]) -> T.Any:  #782 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #782 (line in Coconut source)
            if _coconut.isinstance(answer, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(answer, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #782 (line in Coconut source)
                pass  #782 (line in Coconut source)
            else:  #782 (line in Coconut source)
                _coconut.match_must_be_total(answer)  #782 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #787 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #789 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #790 (line in Coconut source)
        if _coconut.isinstance(answer, Left):  #787 (line in Coconut source)
            problem = _coconut.data_fields_tuple(_coconut.fields_of(Left)(answer))[0]  #787 (line in Coconut source)
            return logger(WithSeverity(BadConfigurationResponse(problem), Severity.Error))  #788 (line in Coconut source)
        if _coconut.isinstance(answer, Right) and _coconut.bool():  #789 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(answer))[0]  #789 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #789 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #789 (line in Coconut source)
            config = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #789 (line in Coconut source)
            return tryChangeConfig(logger, config)  #789 (line in Coconut source)
        if _coconut.isinstance(answer, Right):  #790 (line in Coconut source)
            sections = _coconut_sentinel  #790 (line in Coconut source)
            return logger(WithSeverity(WrongConfigSections(sections), Severity.Error))  #791 (line in Coconut source)


        # Shutting down


        #: isShuttingDown :: (m ~ LspM config) => m Bool
        raise _coconut.NotImplementedError  #782 (line in Coconut source)
else:  #782 (line in Coconut source)
    @_coconut_tco  #782 (line in Coconut source)
    @_coconut_match_params('2 logger, answer', {"logger": 'LogAction[LspCoreLog]', "answer": 'Either[TResponseError[T.Any], _coconut.typing.Sequence[Value]]', "return": 'T.Any'})  #782 (line in Coconut source)
    def _new_config(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #782 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #782 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #782 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #782 (line in Coconut source)
        if not TYPE_CHECKING:  #782 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_sentinel  #782 (line in Coconut source)
        if not _coconut_match_check_4:  #787 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("logger" not in _coconut_match_kwargs):  #787 (line in Coconut source)
                _coconut_match_set_name_logger = _coconut_match_args[0]  #787 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #787 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #787 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Left, 'Left', 1)  # type: _coconut_matched_fields  #787 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #787 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_28[0]  #787 (line in Coconut source)
                        if not _coconut_match_kwargs:  #787 (line in Coconut source)
                            _coconut_match_check_4 = True  #787 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #787 (line in Coconut source)
                        _coconut_match_check_4 = None  #787 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_27, Left, 'Left', 1, ())  #787 (line in Coconut source)
            if _coconut_match_check_4:  #787 (line in Coconut source)
                logger = _coconut_match_set_name_logger  #787 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #787 (line in Coconut source)

                return _coconut_tail_call_of(logger)(WithSeverity(BadConfigurationResponse(problem), Severity.Error))  #788 (line in Coconut source)

        if not _coconut_match_check_4:  #789 (line in Coconut source)
            if not TYPE_CHECKING:  #789 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) if _coconut_match_args_len == 2 else False  #789 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #789 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("logger" not in _coconut_match_kwargs):  #789 (line in Coconut source)
                    _coconut_match_set_name_logger = _coconut_match_args[0]  #789 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1]  #789 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_29, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #789 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_29, Right, 'Right', 1)  # type: _coconut_matched_fields  #789 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #789 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_26[0]  #789 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_30, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_30) == 1):  #789 (line in Coconut source)
                                _coconut_match_set_name_config = _coconut_match_temp_30[0]  #789 (line in Coconut source)
                                if not _coconut_match_kwargs:  #789 (line in Coconut source)
                                    _coconut_match_check_4 = True  #789 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #789 (line in Coconut source)
                            _coconut_match_check_4 = None  #789 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_29, Right, 'Right', 1, ())  #789 (line in Coconut source)
                if _coconut_match_check_4:  #789 (line in Coconut source)
                    logger = _coconut_match_set_name_logger  #789 (line in Coconut source)
                    config = _coconut_match_set_name_config  #789 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #789 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(logger, Right([config]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #789 (line in Coconut source)

                    return _coconut_tail_call_of(tryChangeConfig)(logger, config)  #789 (line in Coconut source)

        if not _coconut_match_check_4:  #790 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #790 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("logger" not in _coconut_match_kwargs):  #790 (line in Coconut source)
                    _coconut_match_set_name_logger = _coconut_match_args[0]  #790 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1]  #790 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_31, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #790 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_26 is not _coconut_match_temp_31 else _coconut_match_temp_31  # type: _coconut_matched_fields  #790 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #790 (line in Coconut source)
                            _coconut_match_set_name_sections = _coconut_match_temp_32[0]  #790 (line in Coconut source)
                            if not _coconut_match_kwargs:  #790 (line in Coconut source)
                                _coconut_match_check_4 = True  #790 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #790 (line in Coconut source)
                            _coconut_match_check_4 = None  #790 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_31, Right, 'Right', 1, ())  #790 (line in Coconut source)
                if _coconut_match_check_4:  #790 (line in Coconut source)
                    logger = _coconut_match_set_name_logger  #790 (line in Coconut source)
                    sections = _coconut_match_set_name_sections  #790 (line in Coconut source)

                    return _coconut_tail_call_of(logger)(WithSeverity(WrongConfigSections(sections), Severity.Error))  #791 (line in Coconut source)







        if not _coconut_match_check_4:  #782 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _new_config', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #782 (line in Coconut source)




isShuttingDown: T.Any = _with_state(  #798 (line in Coconut source)
    lambda state: waitBarrierMaybe(state.resShutdown).__fmap__(isJust))  #799 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #798 (line in Coconut source)

#: isExiting :: (m ~ LspM config) => m Bool
isExiting: T.Any = _with_state(  #803 (line in Coconut source)
    lambda state: waitBarrierMaybe(state.resExit).__fmap__(isJust))  #804 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #803 (line in Coconut source)

#: waitShuttingDown :: (m ~ LspM config) => m ()
waitShuttingDown: T.Any = _with_state(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.resShutdown) if TYPE_CHECKING else _coconut.operator.attrgetter("resShutdown")), (waitBarrier, 0, False)))  #808 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #808 (line in Coconut source)


__all__ = [  #811 (line in Coconut source)
    "BadConfigurationResponse",  #812 (line in Coconut source)
    "CantRegister",  #813 (line in Coconut source)
    "ConfigurationNotSupported",  #814 (line in Coconut source)
    "ConfigurationParseError",  #815 (line in Coconut source)
    "defaultOptions",  #816 (line in Coconut source)
    "flushDiagnosticsBySource",  #817 (line in Coconut source)
    "flushDiagnosticsBySourceAndUri",  #818 (line in Coconut source)
    "freshLspId",  #819 (line in Coconut source)
    "getClientCapabilities",  #820 (line in Coconut source)
    "getConfig",  #821 (line in Coconut source)
    "getLspEnv",  #822 (line in Coconut source)
    "getRootPath",  #823 (line in Coconut source)
    "getVersionedTextDoc",  #824 (line in Coconut source)
    "getVirtualFile",  #825 (line in Coconut source)
    "getVirtualFiles",  #826 (line in Coconut source)
    "getWorkspaceFolders",  #827 (line in Coconut source)
    "Handlers",  #828 (line in Coconut source)
    "isExiting",  #829 (line in Coconut source)
    "Iso",  #830 (line in Coconut source)
    "isShuttingDown",  #831 (line in Coconut source)
    "LanguageContextEnv",  #832 (line in Coconut source)
    "LanguageContextState",  #833 (line in Coconut source)
    "LspCoreLog",  #834 (line in Coconut source)
    "LspM",  #835 (line in Coconut source)
    "LspT",  #836 (line in Coconut source)
    "mapHandlers",  #837 (line in Coconut source)
    "MonadLsp",  #838 (line in Coconut source)
    "NewConfig",  #839 (line in Coconut source)
    "notificationHandler",  #840 (line in Coconut source)
    "NotificationHandler",  #841 (line in Coconut source)
    "Options",  #842 (line in Coconut source)
    "persistVirtualFile",  #843 (line in Coconut source)
    "publishDiagnostics",  #844 (line in Coconut source)
    "registerCapability",  #845 (line in Coconut source)
    "RegistrationToken",  #846 (line in Coconut source)
    "requestConfigUpdate",  #847 (line in Coconut source)
    "RequestHandler",  #848 (line in Coconut source)
    "requestHandler",  #849 (line in Coconut source)
    "Responder",  #850 (line in Coconut source)
    "reverseFileMap",  #851 (line in Coconut source)
    "reverseSortEdit",  #852 (line in Coconut source)
    "runLspT",  #853 (line in Coconut source)
    "sendNotification",  #854 (line in Coconut source)
    "sendRequest",  #855 (line in Coconut source)
    "sendToClient",  #856 (line in Coconut source)
    "ServerDefinition",  #857 (line in Coconut source)
    "setConfig",  #858 (line in Coconut source)
    "transmuteHandlers",  #859 (line in Coconut source)
    "tryChangeConfig",  #860 (line in Coconut source)
    "trySendRegistration",  #861 (line in Coconut source)
    "unregisterCapability",  #862 (line in Coconut source)
    "VFSData",  #863 (line in Coconut source)
    "waitShuttingDown",  #864 (line in Coconut source)
    "WrongConfigSections"]  #865 (line in Coconut source)
