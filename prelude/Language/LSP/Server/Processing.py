#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc88bb8f9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Language/LSP/Server/Processing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Server.Processing: what happens to each message from the client:
what the server does by itself, such as keeping the documents up to date, and
then the handler for it.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.foldable import mapM_  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import either  #13 (line in Coconut source)
from prelude.base.types import error  #13 (line in Coconut source)
from prelude.base.types import maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Control.Concurrent.Extra import newBarrier  #24 (line in Coconut source)
from prelude.Control.Concurrent.Extra import signalBarrier  #24 (line in Coconut source)
from prelude.Control.Concurrent.Extra import waitBarrierMaybe  #24 (line in Coconut source)
from prelude.Control.Exception import try_  #25 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #26 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #26 (line in Coconut source)
from prelude.Data.Aeson import Null  #27 (line in Coconut source)
from prelude.Data.Aeson import Object  #27 (line in Coconut source)
from prelude.Data.Aeson import Value  #27 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #27 (line in Coconut source)
from prelude.Data.IORef import newIORef  #28 (line in Coconut source)
from prelude.Data.IORef import readIORef  #28 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #28 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #29 (line in Coconut source)
from prelude.Data.Maybe import fromMaybeNone  #29 (line in Coconut source)
from prelude.Data.Maybe import isJust  #29 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #29 (line in Coconut source)
from prelude.Data.Maybe import maybeToList  #29 (line in Coconut source)
from prelude.Language.LSP.LogAction import LogAction  #30 (line in Coconut source)
from prelude.Language.LSP.LogAction import Severity  #30 (line in Coconut source)
from prelude.Language.LSP.LogAction import WithSeverity  #30 (line in Coconut source)
from prelude.Language.LSP.LogAction import mapLog  #30 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Message")  # NOQA (every kind of message)  #36 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import *  # NOQA (every kind of message)  #36 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every kind of message)  #36 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Language.LSP.Protocol.Types")  # NOQA (every kind of options)  #37 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import *  # NOQA (every kind of options)  #37 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (every kind of options)  #37 (line in Coconut source)
from prelude.Language.LSP.Server.Core import ConfigurationParseError  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import Handlers  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import Iso  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import LanguageContextEnv  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import LanguageContextState  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import LspCoreLog  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import NewConfig  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import Options  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import ServerDefinition  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import VFSData  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import _stating  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import getLspEnv  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import requestConfigUpdate  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import runLspT  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import sendToClient  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import transmuteHandlers  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import tryChangeConfig  #38 (line in Coconut source)
from prelude.Language.LSP.Server.Core import trySendRegistration  #38 (line in Coconut source)
from prelude.Language.LSP.VFS import VFS  #58 (line in Coconut source)
from prelude.Language.LSP.VFS import VfsLog  #58 (line in Coconut source)
from prelude.Language.LSP.VFS import changeFromClientVFS  #58 (line in Coconut source)
from prelude.Language.LSP.VFS import closeVFS  #58 (line in Coconut source)
from prelude.Language.LSP.VFS import openVFS  #58 (line in Coconut source)


class _coconut_union_LspProcessingLog(_coconut.union_base):  #67 (line in Coconut source)
    """
    data LspProcessingLog = ...
    """  #70 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    if TYPE_CHECKING:  #67 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OfVfs], _coconut.typing.Type[OfLspCore], _coconut.typing.Type[MessageProcessingError], _coconut.typing.Type[MissingHandler], _coconut.typing.Type[ProgressCancel], _coconut.typing.Type[MessageDuringShutdown], _coconut.typing.Type[ShuttingDown], _coconut.typing.Type[Exiting]], ...]]'  #67 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LspProcessingLog]]'  #67 (line in Coconut source)
    else:  #67 (line in Coconut source)
        _coconut_union_variants = ('OfVfs', 'OfLspCore', 'MessageProcessingError', 'MissingHandler', 'ProgressCancel', 'MessageDuringShutdown', 'ShuttingDown', 'Exiting')  #67 (line in Coconut source)

    if TYPE_CHECKING:  #81 (line in Coconut source)
        @_coconut_tco  #81 (line in Coconut source)
        def __pretty__(self: LspProcessingLog) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #81 (line in Coconut source)
                if _coconut.isinstance(self, OfVfs) or _coconut.isinstance(self, OfLspCore) or _coconut.isinstance(self, MessageProcessingError) or _coconut.isinstance(self, MissingHandler) or _coconut.isinstance(self, ProgressCancel) or _coconut.isinstance(self, MessageDuringShutdown) or _coconut.isinstance(self, ShuttingDown) or _coconut.isinstance(self, Exiting):  #81 (line in Coconut source)
                    pass  #81 (line in Coconut source)
                else:  #81 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #81 (line in Coconut source)
            if _coconut.isinstance(self, OfVfs):  #83 (line in Coconut source)
                _coconut_case_log_0 = self.log  #83 (line in Coconut source)
                return _coconut_case_log_0.__pretty__()  #83 (line in Coconut source)
            if _coconut.isinstance(self, OfLspCore):  #84 (line in Coconut source)
                _coconut_case_log_1 = self.log  #84 (line in Coconut source)
                return _coconut_case_log_1.__pretty__()  #84 (line in Coconut source)
            if _coconut.isinstance(self, MessageProcessingError):  #85 (line in Coconut source)
                message = self.message  #85 (line in Coconut source)
                problem = self.problem  #85 (line in Coconut source)
                return "\n".join([  #85 (line in Coconut source)
                        "LSP: incoming message parse error:",  #87 (line in Coconut source)
                        problem,  #88 (line in Coconut source)
                        "when processing",  #89 (line in Coconut source)
                        message.decode(errors="replace")])  #90 (line in Coconut source)
            if _coconut.isinstance(self, MissingHandler):  #93 (line in Coconut source)
                _coconut_case_m_0 = self.method  #93 (line in Coconut source)
                return f"LSP: no handler for: {_coconut_case_m_0.method}"  #93 (line in Coconut source)
            if _coconut.isinstance(self, ProgressCancel):  #94 (line in Coconut source)
                token = self.token  #94 (line in Coconut source)
                return f"LSP: cancelling action for token: {token}"  #94 (line in Coconut source)
            if _coconut.isinstance(self, MessageDuringShutdown):  #95 (line in Coconut source)
                _coconut_case_m_1 = self.method  #95 (line in Coconut source)
                return f"LSP: received message during shutdown: {_coconut_case_m_1.method}"  #96 (line in Coconut source)
            if _coconut.isinstance(self, ShuttingDown):  #97 (line in Coconut source)
                return "LSP: received shutdown"  #97 (line in Coconut source)
            if _coconut.isinstance(self, Exiting):  #98 (line in Coconut source)
                return "LSP: received exit"  #98 (line in Coconut source)


            raise _coconut.NotImplementedError  #81 (line in Coconut source)
    else:  #81 (line in Coconut source)
        @_coconut_tco  #81 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #81 (line in Coconut source)
        def __pretty__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #81 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #81 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
            if not _coconut_match_check_0:  #83 (line in Coconut source)
                if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #83 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, OfVfs if TYPE_CHECKING or _coconut_type(OfVfs) is _coconut_type else _coconut_checkable(OfVfs)):  #83 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is OfVfs and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, OfVfs, 'OfVfs', 1)  #83 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #83 (line in Coconut source)
                            _coconut_match_set_name_log = _coconut_match_temp_1[0]  #83 (line in Coconut source)
                            if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                _coconut_match_check_0 = True  #83 (line in Coconut source)
                if _coconut_match_check_0:  #83 (line in Coconut source)
                    log = _coconut_match_set_name_log  #83 (line in Coconut source)

                    return _coconut_tail_call_of(log.__pretty__)()  #83 (line in Coconut source)

            if not _coconut_match_check_0:  #84 (line in Coconut source)
                if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #84 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, OfLspCore if TYPE_CHECKING or _coconut_type(OfLspCore) is _coconut_type else _coconut_checkable(OfLspCore)):  #84 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is OfLspCore and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, OfLspCore, 'OfLspCore', 1)  #84 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #84 (line in Coconut source)
                            _coconut_match_set_name_log = _coconut_match_temp_3[0]  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_0 = True  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    log = _coconut_match_set_name_log  #84 (line in Coconut source)

                    return _coconut_tail_call_of(log.__pretty__)()  #84 (line in Coconut source)

            if not _coconut_match_check_0:  #85 (line in Coconut source)
                if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #85 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, MessageProcessingError if TYPE_CHECKING or _coconut_type(MessageProcessingError) is _coconut_type else _coconut_checkable(MessageProcessingError)):  #85 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is MessageProcessingError and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, MessageProcessingError, 'MessageProcessingError', 2)  #85 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #85 (line in Coconut source)
                            _coconut_match_set_name_message = _coconut_match_temp_5[0]  #85 (line in Coconut source)
                            _coconut_match_set_name_problem = _coconut_match_temp_5[1]  #85 (line in Coconut source)
                            if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                _coconut_match_check_0 = True  #85 (line in Coconut source)
                if _coconut_match_check_0:  #85 (line in Coconut source)
                    message = _coconut_match_set_name_message  #85 (line in Coconut source)
                    problem = _coconut_match_set_name_problem  #85 (line in Coconut source)

                    return "\n".join([  #85 (line in Coconut source)
                            "LSP: incoming message parse error:",  #87 (line in Coconut source)
                            problem,  #88 (line in Coconut source)
                            "when processing",  #89 (line in Coconut source)
                            message.decode(errors="replace")])  #90 (line in Coconut source)

            if not _coconut_match_check_0:  #93 (line in Coconut source)
                if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #93 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, MissingHandler if TYPE_CHECKING or _coconut_type(MissingHandler) is _coconut_type else _coconut_checkable(MissingHandler)):  #93 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is MissingHandler and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, MissingHandler, 'MissingHandler', 2)  #93 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #93 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_7[1]  #93 (line in Coconut source)
                            if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                _coconut_match_check_0 = True  #93 (line in Coconut source)
                if _coconut_match_check_0:  #93 (line in Coconut source)
                    m = _coconut_match_set_name_m  #93 (line in Coconut source)

                    return f"LSP: no handler for: {m.method}"  #93 (line in Coconut source)

            if not _coconut_match_check_0:  #94 (line in Coconut source)
                if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #94 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, ProgressCancel if TYPE_CHECKING or _coconut_type(ProgressCancel) is _coconut_type else _coconut_checkable(ProgressCancel)):  #94 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is ProgressCancel and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, ProgressCancel, 'ProgressCancel', 1)  #94 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #94 (line in Coconut source)
                            _coconut_match_set_name_token = _coconut_match_temp_9[0]  #94 (line in Coconut source)
                            if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                _coconut_match_check_0 = True  #94 (line in Coconut source)
                if _coconut_match_check_0:  #94 (line in Coconut source)
                    token = _coconut_match_set_name_token  #94 (line in Coconut source)

                    return f"LSP: cancelling action for token: {token}"  #94 (line in Coconut source)

            if not _coconut_match_check_0:  #95 (line in Coconut source)
                if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #95 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, MessageDuringShutdown if TYPE_CHECKING or _coconut_type(MessageDuringShutdown) is _coconut_type else _coconut_checkable(MessageDuringShutdown)):  #95 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is MessageDuringShutdown and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, MessageDuringShutdown, 'MessageDuringShutdown', 1)  #95 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #95 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_11[0]  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_0 = True  #95 (line in Coconut source)
                if _coconut_match_check_0:  #95 (line in Coconut source)
                    m = _coconut_match_set_name_m  #95 (line in Coconut source)

                    return f"LSP: received message during shutdown: {m.method}"  #96 (line in Coconut source)

            if not _coconut_match_check_0:  #97 (line in Coconut source)
                if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #97 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, ShuttingDown if TYPE_CHECKING or _coconut_type(ShuttingDown) is _coconut_type else _coconut_checkable(ShuttingDown)):  #97 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is ShuttingDown and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, ShuttingDown, 'ShuttingDown', 0)  #97 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #97 (line in Coconut source)
                            if not _coconut_match_kwargs:  #97 (line in Coconut source)
                                _coconut_match_check_0 = True  #97 (line in Coconut source)
                if _coconut_match_check_0:  #97 (line in Coconut source)

                    return "LSP: received shutdown"  #97 (line in Coconut source)

            if not _coconut_match_check_0:  #98 (line in Coconut source)
                if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #98 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Exiting if TYPE_CHECKING or _coconut_type(Exiting) is _coconut_type else _coconut_checkable(Exiting)):  #98 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Exiting and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, Exiting, 'Exiting', 0)  #98 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #98 (line in Coconut source)
                            if not _coconut_match_kwargs:  #98 (line in Coconut source)
                                _coconut_match_check_0 = True  #98 (line in Coconut source)
                if _coconut_match_check_0:  #98 (line in Coconut source)

                    return "LSP: received exit"  #98 (line in Coconut source)



            if _coconut_match_check_0 is False:  #81 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pretty__', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #67 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_LspProcessingLog = _coconut.class_named(_coconut_py_str('LspProcessingLog'))(_coconut_union_LspProcessingLog)  #67 (line in Coconut source)
class OfVfs(_coconut_union_LspProcessingLog, _coconut.NamedTuple("OfVfs", [("log", 'VfsLog')]), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('log',)  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        log: VfsLog  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (log,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('log',))  #71 (line in Coconut source)
class OfLspCore(_coconut_union_LspProcessingLog, _coconut.NamedTuple("OfLspCore", [("log", 'LspCoreLog')]), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('log',)  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        log: LspCoreLog  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (log,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('log',))  #72 (line in Coconut source)
class MessageProcessingError(_coconut_union_LspProcessingLog, _coconut.NamedTuple("MessageProcessingError", [("message", 'bytes'), ("problem", 'str')]), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('message', 'problem')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        message: bytes  #73 (line in Coconut source)
        problem: str  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message, problem,) = _coconut.data_field_getters(2)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message', 'problem'))  #73 (line in Coconut source)
class MissingHandler(_coconut_union_LspProcessingLog, _coconut.NamedTuple("MissingHandler", [("optional", 'bool'), ("method", 'Method')]), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('optional', 'method')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        optional: bool  #74 (line in Coconut source)
        method: Method  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (optional, method,) = _coconut.data_field_getters(2)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('optional', 'method'))  #74 (line in Coconut source)
class ProgressCancel(_coconut_union_LspProcessingLog, _coconut.NamedTuple("ProgressCancel", [("token", 'ProgressToken')]), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('token',)  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        token: ProgressToken  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (token,) = _coconut.data_field_getters(1)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('token',))  #75 (line in Coconut source)
class MessageDuringShutdown(_coconut_union_LspProcessingLog, _coconut.NamedTuple("MessageDuringShutdown", [("method", 'Method')]), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('method',)  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        method: Method  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method',))  #76 (line in Coconut source)
class ShuttingDown(_coconut_union_LspProcessingLog, _coconut.collections.namedtuple("ShuttingDown", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

class Exiting(_coconut_union_LspProcessingLog, _coconut.collections.namedtuple("Exiting", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)


if TYPE_CHECKING:  #67 (line in Coconut source)
    LspProcessingLog: _coconut.typing.TypeAlias = OfVfs | OfLspCore | MessageProcessingError | MissingHandler | ProgressCancel | MessageDuringShutdown | ShuttingDown | Exiting  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    _coconut_union_LspProcessingLog.__union_variants__ = (OfVfs, OfLspCore, MessageProcessingError, MissingHandler, ProgressCancel, MessageDuringShutdown, ShuttingDown, Exiting)  #67 (line in Coconut source)
    _coconut_union_LspProcessingLog.__union__ = _coconut_union_LspProcessingLog  #67 (line in Coconut source)
    LspProcessingLog = _coconut_union_LspProcessingLog  #67 (line in Coconut source)

if TYPE_CHECKING:  #101 (line in Coconut source)
    _Logger = _coconut.TypeAliasType("_Logger", 'LogAction[LspProcessingLog]')  # type: _coconut.typing.TypeAlias  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    _Logger = _coconut_type_alias('_Logger', 'LogAction[LspProcessingLog]', _coconut.globals())  #101 (line in Coconut source)



@_coconut_tco  #104 (line in Coconut source)
def processMessage(logger: _Logger, message: bytes) -> T.Any:  #104 (line in Coconut source)
    """
    processMessage :: (m ~ LspM config) => LogAction m (WithSeverity LspProcessingLog) -> ByteString -> m ()
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLspEnv,  #108 (line in Coconut source)
        (lambda env: (bind)(liftIO(readTVarIO(env.resState.resPendingResponses)),  #109 (line in Coconut source)
            (lambda pending: either(  #110 (line in Coconut source)
                lambda problem: logger(  #111 (line in Coconut source)
                    WithSeverity(  #112 (line in Coconut source)
                        MessageProcessingError(message, problem), Severity.Error)),  #113 (line in Coconut source)
                _coconut_partial(_process, logger),  #116 (line in Coconut source)
                eitherDecode(Value, message).__bind__(  #117 (line in Coconut source)
                    _coconut_lambda_partial(parseClientMessage,  #118 (line in Coconut source)
                        lambda i: Just(pending[i]) if i in pending else nothing)))))))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(processMessage)  #104 (line in Coconut source)


if TYPE_CHECKING:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def _process(logger: _Logger, message: FromClientMessage[T.Any]) -> T.Any:  #127 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #127 (line in Coconut source)
            if _coconut.isinstance(message, _coconut.unhandled_data_type(FromClientMess, 2)[0] or FromClientMess) or _coconut.isinstance(message, _coconut.unhandled_data_type(FromClientRsp, 2)[0] or FromClientRsp):  #127 (line in Coconut source)
                pass  #127 (line in Coconut source)
            else:  #127 (line in Coconut source)
                _coconut.match_must_be_total(message)  #127 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, FromClientMess, 'FromClientMess', 2)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, FromClientRsp, 'FromClientRsp', 2)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        if _coconut.isinstance(message, FromClientMess):  #129 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(FromClientMess)(message))[0]  #129 (line in Coconut source)
            _coconut_case_message_0 = _coconut.data_fields_tuple(_coconut.fields_of(FromClientMess)(message))[1]  #129 (line in Coconut source)
            return handle(logger, m, _coconut_case_message_0)  #129 (line in Coconut source)
        if _coconut.isinstance(message, FromClientRsp):  #130 (line in Coconut source)
            callback = _coconut.data_fields_tuple(_coconut.fields_of(FromClientRsp)(message))[0]  #130 (line in Coconut source)
            response = _coconut.data_fields_tuple(_coconut.fields_of(FromClientRsp)(message))[1]  #130 (line in Coconut source)
            return (bind)((seqM)(_stating(  #131 (line in Coconut source)
                ((lambda _coconut_obj: _coconut_obj.resPendingResponses) if TYPE_CHECKING else _coconut.operator.attrgetter("resPendingResponses")),  #132 (line in Coconut source)
                lambda pending: ((),  #133 (line in Coconut source)
                    frozendict({i: p for i, p in pending.items() if i != response.id_}))),  #135 (line in Coconut source)
                _shutting_down),  #137 (line in Coconut source)
                (lambda stopping: pure(()) if stopping else liftIO(callback(response.result))))  #138 (line in Coconut source)


        raise _coconut.NotImplementedError  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    @_coconut_match_params('2 logger, message', {"logger": '_Logger', "message": 'FromClientMessage[T.Any]', "return": 'T.Any'})  #127 (line in Coconut source)
    def _process(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        if not _coconut_match_check_1:  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("logger" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                _coconut_match_set_name_logger = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, FromClientMess if TYPE_CHECKING or _coconut_type(FromClientMess) is _coconut_type else _coconut_checkable(FromClientMess)):  #129 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, FromClientMess, 'FromClientMess', 2)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_17[0]  #129 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_17[1]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_1 = True  #129 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #129 (line in Coconut source)
                        _coconut_match_check_1 = None  #129 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, FromClientMess, 'FromClientMess', 2, ())  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                logger = _coconut_match_set_name_logger  #129 (line in Coconut source)
                m = _coconut_match_set_name_m  #129 (line in Coconut source)
                message = _coconut_match_set_name_message  #129 (line in Coconut source)

                return _coconut_tail_call_of(handle)(logger, m, message)  #129 (line in Coconut source)

        if not _coconut_match_check_1:  #130 (line in Coconut source)
            if _coconut_match_args_len == 2:  #130 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, FromClientRsp if TYPE_CHECKING or _coconut_type(FromClientRsp) is _coconut_type else _coconut_checkable(FromClientRsp)):  #130 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, FromClientRsp, 'FromClientRsp', 2)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_callback = _coconut_match_temp_19[0]  #130 (line in Coconut source)
                        _coconut_match_set_name_response = _coconut_match_temp_19[1]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_1 = True  #130 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #130 (line in Coconut source)
                        _coconut_match_check_1 = None  #130 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, FromClientRsp, 'FromClientRsp', 2, ())  #130 (line in Coconut source)
            if _coconut_match_check_1:  #130 (line in Coconut source)
                callback = _coconut_match_set_name_callback  #130 (line in Coconut source)
                response = _coconut_match_set_name_response  #130 (line in Coconut source)

                return _coconut_tail_call_of((bind))((seqM)(  #137 (line in Coconut source)
                    _stating(  #131 (line in Coconut source)
                    ((lambda _coconut_obj: _coconut_obj.resPendingResponses) if TYPE_CHECKING else _coconut.operator.attrgetter("resPendingResponses")),  #132 (line in Coconut source)
                    lambda pending: ((),  #133 (line in Coconut source)
                        frozendict({i: p for i, p in pending.items() if i != response.id_}))),  #135 (line in Coconut source)
                    _shutting_down),  #137 (line in Coconut source)
                    (lambda stopping: pure(()) if stopping else liftIO(callback(response.result))))  #138 (line in Coconut source)



        if not _coconut_match_check_1:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _process', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #127 (line in Coconut source)




_shutting_down: T.Any = (bind)(getLspEnv,  #142 (line in Coconut source)
    (lambda env: liftIO(waitBarrierMaybe(env.resState.resShutdown).__fmap__(isJust))))  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)


# Starting


@_coconut_tco  #150 (line in Coconut source)
def initializeRequestHandler(  #150 (line in Coconut source)
    logger: _Logger,  #151 (line in Coconut source)
    definition: ServerDefinition[T.Any],  #152 (line in Coconut source)
    vfs: VFS,  #153 (line in Coconut source)
    send: _coconut.typing.Callable[[FromServerMessage[T.Any]], IO[T.Any]],  #154 (line in Coconut source)
    waitSender: IO[T.Any],  #155 (line in Coconut source)
    request: TRequestMessage[InitializeParams]  #156 (line in Coconut source)
    ) -> IO[Maybe[LanguageContextEnv[T.Any]]]:  #157 (line in Coconut source)
    """
    initializeRequestHandler :: LogAction IO (WithSeverity LspProcessingLog) -> ServerDefinition config -> VFS -> (FromServerMessage -> IO ()) -> IO () -> TMessage Method_Initialize -> IO (Maybe (LanguageContextEnv config))
    -- answers the first request. Nothing if the server can't start
    """  #161 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def _coconut_where_respond_0(result: Either[T.Any, T.Any]) -> IO[T.Any]:  #162 (line in Coconut source)
        return _coconut_tail_call_of(send)(  #181 (line in Coconut source)
            FromServerRsp(SMethod_Initialize, TResponseMessage(request.id_, result)))  #182 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_respond_0, None, lambda: {"Either": lambda: Either, "T": lambda: T, "IO": lambda: IO})  #181 (line in Coconut source)


    if TYPE_CHECKING:  #162 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_coconut_where_respond_0(Right(result)).__fmap__(const(Just(env)))) for  #176 (line in Coconut source)
                        [env, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #175 (line in Coconut source)
    else:  #162 (line in Coconut source)
        @_coconut_tco  #162 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #162 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_set_name_env = _coconut.unmatched  #162 (line in Coconut source)
                _coconut_match_set_name_result = _coconut.unmatched  #162 (line in Coconut source)
                env = _coconut.unmatched  #162 (line in Coconut source)
                result = _coconut.unmatched  #162 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #162 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((env, result))', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_args[0]  #162 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #162 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((env, result))', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)
            _coconut_match_set_name_env = _coconut_match_temp_20[0]  #162 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_20[1]  #162 (line in Coconut source)
            if _coconut_match_kwargs:  #162 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((env, result))', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)
            env = _coconut_match_set_name_env  #162 (line in Coconut source)
            result = _coconut_match_set_name_result  #162 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #162 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((env, result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #162 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_respond_0(Right(result)).__fmap__)(const(Just(env)))  #176 (line in Coconut source)

    return _coconut_tail_call_of(try_(_initialize(logger, definition, vfs, send, waitSender, request))  #163 (line in Coconut source)
        .__bind__)(_coconut_lambda_partial(  #164 (line in Coconut source)
            either,  #165 (line in Coconut source)
                lambda exc: _coconut_where_respond_0(  #166 (line in Coconut source)
                    Left(  #167 (line in Coconut source)
                        TResponseError(  #168 (line in Coconut source)
                            ErrorCodes.InternalError, f"Error on initialize: {exc}"))  #169 (line in Coconut source)
                ).__fmap__(const(nothing)),  #172 (line in Coconut source)
                _coconut_lambda_partial(either,  #173 (line in Coconut source)
                    lambda problem: _coconut_where_respond_0(Left(problem)).__fmap__(const(nothing)), (  #174 (line in Coconut source)
                        ((lambda _coconut_lambda_arg_0: ([(_coconut_where_respond_0(Right(result)).__fmap__(const(Just(env)))) for  #176 (line in Coconut source)
                    [env, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))))  #175 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(initializeRequestHandler)  #150 (line in Coconut source)


@do  #186 (line in Coconut source)
@_coconut_lazy_annotated  #187 (line in Coconut source)
async def _initialize(  #187 (line in Coconut source)
    logger: _Logger,  #188 (line in Coconut source)
    definition: ServerDefinition[T.Any],  #189 (line in Coconut source)
    vfs: VFS,  #190 (line in Coconut source)
    send: _coconut.typing.Callable[[FromServerMessage[T.Any]], IO[T.Any]],  #191 (line in Coconut source)
    waitSender: IO[T.Any],  #192 (line in Coconut source)
    request: TRequestMessage[InitializeParams]  #193 (line in Coconut source)
    ) -> IO[Either[TResponseError[T.Any], (_coconut.typing.Tuple[LanguageContextEnv[T.Any], InitializeResult])]]:  #194 (line in Coconut source)
    params = request.params  #195 (line in Coconut source)
    config, logs = _first_config(definition, params)  #196 (line in Coconut source)
    await mapM_(logger, logs)  #197 (line in Coconut source)
    state: LanguageContextState[T.Any] = LanguageContextState(  #198 (line in Coconut source)
        await newTVarIO(VFSData(vfs)),  #199 (line in Coconut source)
        await newTVarIO(T.cast(T.Any, _coconut_frozendict())),  #200 (line in Coconut source)
        await newTVarIO(config),  #201 (line in Coconut source)
        await newTVarIO(T.cast(T.Any, ((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := fromMaybe((), params.workspaceFolders)) else () if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else () if (__coconut_none_coalesce_0__ := fromMaybe((), params.workspaceFolders)) is None else __coconut_none_coalesce_0__))),  #202 (line in Coconut source)
        await newTVarIO(0),  #203 (line in Coconut source)
        await newTVarIO(T.cast(T.Any, _coconut_frozendict())),  #204 (line in Coconut source)
        await newTVarIO(T.cast(T.Any, _coconut_frozendict())),  #205 (line in Coconut source)
        await newTVarIO(T.cast(T.Any, _coconut_frozendict())),  #206 (line in Coconut source)
        await newTVarIO(0),  #207 (line in Coconut source)
        await newBarrier,  #208 (line in Coconut source)
        await newBarrier)  #209 (line in Coconut source)
    # The handlers are part of the environment that what runs them is made
    # from, so that's only looked up when they're called.
    found = await newIORef(T.cast(T.Any, None))  #213 (line in Coconut source)

    @_coconut_tco  #215 (line in Coconut source)
    def interpreter() -> Iso:  #215 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(readIORef(found))  #216 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpreter, None, lambda: {"Iso": lambda: Iso})  #215 (line in Coconut source)


    handlers = transmuteHandlers(  #218 (line in Coconut source)
        Iso(lambda m: interpreter().forward(m), lambda m: interpreter().backward(m)),  #219 (line in Coconut source)
        definition.staticHandlers(params.capabilities))  #220 (line in Coconut source)
    env: LanguageContextEnv[T.Any] = LanguageContextEnv(  #222 (line in Coconut source)
        handlers,  #223 (line in Coconut source)
        definition.configSection,  #224 (line in Coconut source)
        definition.parseConfig,  #225 (line in Coconut source)
        _coconut_base_compose(definition.onConfigChange, ((lambda m: interpreter().forward(m)), 0, False)),  #226 (line in Coconut source)
        send,  #227 (line in Coconut source)
        state,  #228 (line in Coconut source)
        params.capabilities,  #229 (line in Coconut source)
        listToMaybe([*(  #230 (line in Coconut source)
                    path  #233 (line in Coconut source)
                    for uri in ([] if params.rootUri is None else [params.rootUri,])  #234 (line in Coconut source)
                    for path in maybeToList(uriToFilePath(uri))),  #235 (line in Coconut source)
                *(path for path in maybeToList(params.rootPath) if path is not None)]),  #237 (line in Coconut source)
        definition.options.optProgressStartDelay,  #240 (line in Coconut source)
        definition.options.optProgressUpdateDelay,  #241 (line in Coconut source)
        waitSender)  #242 (line in Coconut source)
    result = await definition.doInitialize(env, request)  #244 (line in Coconut source)
    await writeIORef(found, either(const(None), definition.interpretHandler, result))  #245 (line in Coconut source)
    return pure(  #246 (line in Coconut source)
        either(  #247 (line in Coconut source)
            Left,  #248 (line in Coconut source)
            lambda _: Right((  #249 (line in Coconut source)
                    env,  #251 (line in Coconut source)
                    InitializeResult(  #252 (line in Coconut source)
                        inferServerCapabilities(  #253 (line in Coconut source)
                            params.capabilities, definition.options, handlers),  #254 (line in Coconut source)
                        definition.options.optServerInfo))),  #256 (line in Coconut source)
            result))  #260 (line in Coconut source)



@_coconut_tco  #265 (line in Coconut source)
def _first_config(  #265 (line in Coconut source)
    definition: ServerDefinition[T.Any],  #266 (line in Coconut source)
    params: InitializeParams) -> (  #267 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[WithSeverity[LspProcessingLog]]]):  #268 (line in Coconut source)
    """The settings that the client starts with, and what there is to log about them."""  #269 (line in Coconut source)
    _coconut_where_default_0 = definition.defaultConfig  #289 (line in Coconut source)
    _coconut_where_given_0 = maybe(  #290 (line in Coconut source)
        Null(),  #291 (line in Coconut source)
        _coconut_partial(lookForConfigSection, definition.configSection),  #292 (line in Coconut source)
        params.initializationOptions)  #293 (line in Coconut source)


    if (isinstance)(_coconut_where_given_0, Null):  #272 (line in Coconut source)
        return (_coconut_where_default_0, [])  #272 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #273 (line in Coconut source)
            lambda problem:  #274 (line in Coconut source)
                (_coconut_where_default_0, [  #275 (line in Coconut source)
                    WithSeverity(  #277 (line in Coconut source)
                        OfLspCore(ConfigurationParseError(_coconut_where_given_0, problem)),  #278 (line in Coconut source)
                        Severity.Warning),]),  #279 (line in Coconut source)
            lambda config: (  #283 (line in Coconut source)
                config, [WithSeverity(OfLspCore(NewConfig(_coconut_where_given_0)), Severity.Debug),]),  #284 (line in Coconut source)
            definition.parseConfig(_coconut_where_default_0, _coconut_where_given_0))  #286 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_config)  #265 (line in Coconut source)


if TYPE_CHECKING:  #297 (line in Coconut source)
    def lookForConfigSection(section: str, v: Value) -> Value:  #297 (line in Coconut source)
        """
    lookForConfigSection :: Text -> Value -> Value
    -- the part of some settings that's for this server, or all of them if none is
    """  #297 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        if _coconut.isinstance(v, Object):  #303 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(Object)(v))[0]  #303 (line in Coconut source)
            if section in items:  #303 (line in Coconut source)
                return items[section]  #303 (line in Coconut source)
        return v  #304 (line in Coconut source)


else:  #297 (line in Coconut source)
    @_coconut_match_params('0 section, v', {"section": 'str', "v": 'Value', "return": 'Value'})  #297 (line in Coconut source)
    def lookForConfigSection(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)
        """
    lookForConfigSection :: Text -> Value -> Value
    -- the part of some settings that's for this server, or all of them if none is
    """  #297 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #297 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #297 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #297 (line in Coconut source)
        if not _coconut_match_check_2:  #303 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("section" not in _coconut_match_kwargs):  #303 (line in Coconut source)
                _coconut_match_set_name_section = _coconut_match_args[0]  #303 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #303 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #303 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Object, 'Object', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #303 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_22[0]  #303 (line in Coconut source)
                        if not _coconut_match_kwargs:  #303 (line in Coconut source)
                            _coconut_match_check_2 = True  #303 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #303 (line in Coconut source)
                        _coconut_match_check_2 = None  #303 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, Object, 'Object', 1, ())  #303 (line in Coconut source)
            if _coconut_match_check_2:  #303 (line in Coconut source)
                section = _coconut_match_set_name_section  #303 (line in Coconut source)
                items = _coconut_match_set_name_items  #303 (line in Coconut source)
                if section in items:  #303 (line in Coconut source)

                    return items[section]  #303 (line in Coconut source)
                else:  #303 (line in Coconut source)
                    _coconut_match_check_2 = False  #303 (line in Coconut source)

        if not _coconut_match_check_2:  #304 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #304 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_23  #304 (line in Coconut source)
                if not _coconut_match_kwargs:  #304 (line in Coconut source)
                    _coconut_match_check_2 = True  #304 (line in Coconut source)
            if _coconut_match_check_2:  #304 (line in Coconut source)
                v = _coconut_match_set_name_v  #304 (line in Coconut source)

                return v  #304 (line in Coconut source)



        if not _coconut_match_check_2:  #297 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lookForConfigSection', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #297 (line in Coconut source)




@_coconut_tco  #307 (line in Coconut source)
def inferServerCapabilities(  #307 (line in Coconut source)
    _caps: ClientCapabilities,  #308 (line in Coconut source)
    options: Options,  #309 (line in Coconut source)
    handlers: Handlers  #310 (line in Coconut source)
    ) -> ServerCapabilities:  #311 (line in Coconut source)
    """
    inferServerCapabilities :: ClientCapabilities -> Options -> Handlers m -> ServerCapabilities
    -- what the server can do, from what it has handlers for
    """  #315 (line in Coconut source)
    _coconut_where_progress_0 = Just(options.optSupportClientInitiatedProgress)  #486 (line in Coconut source)

    def _coconut_where_handled_0(m: Method) -> bool:  #488 (line in Coconut source)
        return m.method in handlers.reqHandlers or m.method in handlers.notHandlers  #489 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_handled_0, None, lambda: {"Method": lambda: Method, "bool": lambda: bool})  #488 (line in Coconut source)


    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #491 (line in Coconut source)

    @_coconut_tco  #492 (line in Coconut source)
    def _coconut_where_having_0(m: Method, options: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> Maybe[_coconut_typevar_A_0]:  #491 (line in Coconut source)
        if _coconut_where_handled_0(m):  #492 (line in Coconut source)
            return _coconut_tail_call_of(Just)(options())  #492 (line in Coconut source)
        return nothing  #492 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_having_0, None, lambda: {"Method": lambda: Method, "_coconut": lambda: _coconut, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0, "Maybe": lambda: Maybe})  #491 (line in Coconut source)


    return _coconut_tail_call_of(ServerCapabilities)(  #316 (line in Coconut source)
        positionEncoding=Just(PositionEncodingKind.UTF16),  #317 (line in Coconut source)
        textDocumentSync=options.optTextDocumentSync,  #318 (line in Coconut source)
        hoverProvider=_coconut_where_having_0(SMethod_TextDocumentHover, lambda: HoverOptions(_coconut_where_progress_0)),  #319 (line in Coconut source)
        completionProvider=_coconut_where_having_0(  #320 (line in Coconut source)
            SMethod_TextDocumentCompletion,  #321 (line in Coconut source)
            lambda: CompletionOptions(  #322 (line in Coconut source)
                workDoneProgress=_coconut_where_progress_0,  #323 (line in Coconut source)
                triggerCharacters=options.optCompletionTriggerCharacters,  #324 (line in Coconut source)
                allCommitCharacters=options.optCompletionAllCommitCharacters,  #325 (line in Coconut source)
                resolveProvider=Just(_coconut_where_handled_0(SMethod_CompletionItemResolve)))),  #326 (line in Coconut source)
        inlayHintProvider=_coconut_where_having_0(  #329 (line in Coconut source)
            SMethod_TextDocumentInlayHint,  #330 (line in Coconut source)
            lambda: InlayHintOptions(_coconut_where_progress_0, Just(_coconut_where_handled_0(SMethod_InlayHintResolve)))),  #331 (line in Coconut source)
        declarationProvider=_coconut_where_having_0(  #333 (line in Coconut source)
            SMethod_TextDocumentDeclaration,  #334 (line in Coconut source)
            lambda: DeclarationOptions(_coconut_where_progress_0)),  #335 (line in Coconut source)
        signatureHelpProvider=_coconut_where_having_0(  #337 (line in Coconut source)
            SMethod_TextDocumentSignatureHelp,  #338 (line in Coconut source)
            lambda: SignatureHelpOptions(  #339 (line in Coconut source)
                workDoneProgress=_coconut_where_progress_0,  #340 (line in Coconut source)
                triggerCharacters=options.optSignatureHelpTriggerCharacters,  #341 (line in Coconut source)
                retriggerCharacters=options.optSignatureHelpRetriggerCharacters)),  #342 (line in Coconut source)
        definitionProvider=_coconut_where_having_0(  #345 (line in Coconut source)
            SMethod_TextDocumentDefinition,  #346 (line in Coconut source)
            lambda: DefinitionOptions(_coconut_where_progress_0)),  #347 (line in Coconut source)
        typeDefinitionProvider=_coconut_where_having_0(  #349 (line in Coconut source)
            SMethod_TextDocumentTypeDefinition,  #350 (line in Coconut source)
            lambda: TypeDefinitionOptions(_coconut_where_progress_0)),  #351 (line in Coconut source)
        implementationProvider=_coconut_where_having_0(  #353 (line in Coconut source)
            SMethod_TextDocumentImplementation,  #354 (line in Coconut source)
            lambda: ImplementationOptions(_coconut_where_progress_0)),  #355 (line in Coconut source)
        referencesProvider=_coconut_where_having_0(  #357 (line in Coconut source)
            SMethod_TextDocumentReferences,  #358 (line in Coconut source)
            lambda: ReferenceOptions(_coconut_where_progress_0)),  #359 (line in Coconut source)
        documentHighlightProvider=_coconut_where_having_0(  #361 (line in Coconut source)
            SMethod_TextDocumentDocumentHighlight,  #362 (line in Coconut source)
            lambda: DocumentHighlightOptions(_coconut_where_progress_0)),  #363 (line in Coconut source)
        documentSymbolProvider=_coconut_where_having_0(  #365 (line in Coconut source)
            SMethod_TextDocumentDocumentSymbol,  #366 (line in Coconut source)
            lambda: DocumentSymbolOptions(_coconut_where_progress_0)),  #367 (line in Coconut source)
        codeActionProvider=_coconut_where_having_0(  #369 (line in Coconut source)
            SMethod_TextDocumentCodeAction,  #370 (line in Coconut source)
            lambda: CodeActionOptions(  #371 (line in Coconut source)
                workDoneProgress=_coconut_where_progress_0,  #372 (line in Coconut source)
                codeActionKinds=options.optCodeActionKinds,  #373 (line in Coconut source)
                resolveProvider=Just(_coconut_where_handled_0(SMethod_CodeActionResolve)))),  #374 (line in Coconut source)
        codeLensProvider=_coconut_where_having_0(  #377 (line in Coconut source)
            SMethod_TextDocumentCodeLens,  #378 (line in Coconut source)
            lambda: CodeLensOptions(_coconut_where_progress_0, Just(_coconut_where_handled_0(SMethod_CodeLensResolve)))),  #379 (line in Coconut source)
        documentFormattingProvider=_coconut_where_having_0(  #381 (line in Coconut source)
            SMethod_TextDocumentFormatting,  #382 (line in Coconut source)
            lambda: DocumentFormattingOptions(_coconut_where_progress_0)),  #383 (line in Coconut source)
        documentRangeFormattingProvider=_coconut_where_having_0(  #385 (line in Coconut source)
            SMethod_TextDocumentRangeFormatting,  #386 (line in Coconut source)
            lambda: DocumentRangeFormattingOptions(workDoneProgress=_coconut_where_progress_0)),  #387 (line in Coconut source)
        documentOnTypeFormattingProvider=_coconut_where_having_0(  #389 (line in Coconut source)
            SMethod_TextDocumentOnTypeFormatting,  #390 (line in Coconut source)
            lambda: _trigger_characters(  #391 (line in Coconut source)
                options.optDocumentOnTypeFormattingTriggerCharacters)),  #392 (line in Coconut source)
        renameProvider=_coconut_where_having_0(  #395 (line in Coconut source)
            SMethod_TextDocumentRename,  #396 (line in Coconut source)
            lambda: RenameOptions(  #397 (line in Coconut source)
                _coconut_where_progress_0, Just(_coconut_where_handled_0(SMethod_TextDocumentPrepareRename)))),  #398 (line in Coconut source)
        documentLinkProvider=_coconut_where_having_0(  #401 (line in Coconut source)
            SMethod_TextDocumentDocumentLink,  #402 (line in Coconut source)
            lambda: DocumentLinkOptions(  #403 (line in Coconut source)
                _coconut_where_progress_0, Just(_coconut_where_handled_0(SMethod_DocumentLinkResolve)))),  #404 (line in Coconut source)
        colorProvider=_coconut_where_having_0(  #407 (line in Coconut source)
            SMethod_TextDocumentDocumentColor,  #408 (line in Coconut source)
            lambda: DocumentColorOptions(_coconut_where_progress_0)),  #409 (line in Coconut source)
        foldingRangeProvider=_coconut_where_having_0(  #411 (line in Coconut source)
            SMethod_TextDocumentFoldingRange,  #412 (line in Coconut source)
            lambda: FoldingRangeOptions(_coconut_where_progress_0)),  #413 (line in Coconut source)
        executeCommandProvider=_coconut_where_having_0(  #415 (line in Coconut source)
            SMethod_WorkspaceExecuteCommand,  #416 (line in Coconut source)
            lambda: ExecuteCommandOptions(  #417 (line in Coconut source)
                commands=((__coconut_none_coalesce_1__ if (__coconut_none_coalesce_1__ := fromMaybeNone(options.optExecuteCommandCommands)) else  #418 (line in Coconut source)
                error(  #419 (line in Coconut source)
                    "optExecuteCommandCommands has to be set if there's a handler for workspace/executeCommand") if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else  #420 (line in Coconut source)
                error(  #419 (line in Coconut source)
                    "optExecuteCommandCommands has to be set if there's a handler for workspace/executeCommand") if  #420 (line in Coconut source)
                (__coconut_none_coalesce_1__ := fromMaybeNone(options.optExecuteCommandCommands)) is None else __coconut_none_coalesce_1__),  #418 (line in Coconut source)
                workDoneProgress=_coconut_where_progress_0)),  #422 (line in Coconut source)
        selectionRangeProvider=_coconut_where_having_0(  #425 (line in Coconut source)
            SMethod_TextDocumentSelectionRange,  #426 (line in Coconut source)
            lambda: SelectionRangeOptions(_coconut_where_progress_0)),  #427 (line in Coconut source)
        callHierarchyProvider=_coconut_where_having_0(  #429 (line in Coconut source)
            SMethod_TextDocumentPrepareCallHierarchy,  #430 (line in Coconut source)
            lambda: CallHierarchyOptions(_coconut_where_progress_0)),  #431 (line in Coconut source)
        semanticTokensProvider=Just(  #433 (line in Coconut source)
            SemanticTokensOptions(  #434 (line in Coconut source)
                defaultSemanticTokensLegend,  #435 (line in Coconut source)
                _coconut_where_progress_0, _coconut_where_having_0(SMethod_TextDocumentSemanticTokensRange, lambda: True),  #437 (line in Coconut source)
                _coconut_where_having_0(  #438 (line in Coconut source)
                    SMethod_TextDocumentSemanticTokensFull,  #439 (line in Coconut source)
                    lambda: SemanticTokensFullDelta(  #440 (line in Coconut source)
                        Just(_coconut_where_handled_0(SMethod_TextDocumentSemanticTokensFullDelta)))))),  #441 (line in Coconut source)
        workspaceSymbolProvider=_coconut_where_having_0(  #446 (line in Coconut source)
            SMethod_WorkspaceSymbol,  #447 (line in Coconut source)
            lambda: WorkspaceSymbolOptions(  #448 (line in Coconut source)
                _coconut_where_progress_0, Just(_coconut_where_handled_0(SMethod_WorkspaceSymbolResolve)))),  #449 (line in Coconut source)
        linkedEditingRangeProvider=_coconut_where_having_0(  #452 (line in Coconut source)
            SMethod_TextDocumentLinkedEditingRange,  #453 (line in Coconut source)
            lambda: LinkedEditingRangeOptions(_coconut_where_progress_0)),  #454 (line in Coconut source)
        monikerProvider=_coconut_where_having_0(  #456 (line in Coconut source)
            SMethod_TextDocumentMoniker,  #457 (line in Coconut source)
            lambda: MonikerOptions(_coconut_where_progress_0)),  #458 (line in Coconut source)
        typeHierarchyProvider=_coconut_where_having_0(  #460 (line in Coconut source)
            SMethod_TextDocumentPrepareTypeHierarchy,  #461 (line in Coconut source)
            lambda: TypeHierarchyOptions(_coconut_where_progress_0)),  #462 (line in Coconut source)
        inlineValueProvider=_coconut_where_having_0(  #464 (line in Coconut source)
            SMethod_TextDocumentInlineValue,  #465 (line in Coconut source)
            lambda: InlineValueOptions(_coconut_where_progress_0)),  #466 (line in Coconut source)
        diagnosticProvider=_coconut_where_having_0(  #468 (line in Coconut source)
            SMethod_TextDocumentDiagnostic,  #469 (line in Coconut source)
            lambda: DiagnosticOptions(  #470 (line in Coconut source)
                interFileDependencies=True,  #471 (line in Coconut source)
                workspaceDiagnostics=_coconut_where_handled_0(SMethod_WorkspaceDiagnostic),  #472 (line in Coconut source)
                workDoneProgress=_coconut_where_progress_0)),  #473 (line in Coconut source)
        workspace=Just(  #476 (line in Coconut source)
            WorkspaceOptions(  #477 (line in Coconut source)
                _coconut_where_having_0(  #478 (line in Coconut source)
                    SMethod_WorkspaceDidChangeWorkspaceFolders,  #479 (line in Coconut source)
                    lambda: WorkspaceFoldersServerCapabilities(Just(True), Just(True))),  #480 (line in Coconut source)
                Just(_file_operations(options, _coconut_where_handled_0)))))  #482 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inferServerCapabilities)  #307 (line in Coconut source)


if TYPE_CHECKING:  #495 (line in Coconut source)
    @_coconut_tco  #495 (line in Coconut source)
    def _trigger_characters(chars: Maybe[_coconut.typing.Sequence[str]]) -> DocumentOnTypeFormattingOptions:  #495 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #497 (line in Coconut source)
        if _coconut.isinstance(chars, Just):  #497 (line in Coconut source)
            _coconut_case_chars_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(chars))[0]  #497 (line in Coconut source)
            if _coconut_case_chars_0:  #497 (line in Coconut source)
                return DocumentOnTypeFormattingOptions(_coconut_case_chars_0[0], Just(_coconut_case_chars_0[1:]))  #498 (line in Coconut source)
        return error(  #499 (line in Coconut source)
            "optDocumentOnTypeFormattingTriggerCharacters has to be set if there's a handler for textDocument/onTypeFormatting")  #500 (line in Coconut source)


else:  #495 (line in Coconut source)
    @_coconut_tco  #495 (line in Coconut source)
    @_coconut_match_params('1 chars', {"chars": 'Maybe[_coconut.typing.Sequence[str]]', "return": 'DocumentOnTypeFormattingOptions'})  #495 (line in Coconut source)
    def _trigger_characters(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #495 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #495 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #495 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #495 (line in Coconut source)
        if not _coconut_match_check_3:  #497 (line in Coconut source)
            if _coconut_match_args_len == 1:  #497 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #497 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #497 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  # type: _coconut_matched_fields  #497 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #497 (line in Coconut source)
                        _coconut_match_set_name_chars = _coconut_match_temp_25[0]  #497 (line in Coconut source)
                        if not _coconut_match_kwargs:  #497 (line in Coconut source)
                            _coconut_match_check_3 = True  #497 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #497 (line in Coconut source)
                        _coconut_match_check_3 = None  #497 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_24, Just, 'Just', 1, ())  #497 (line in Coconut source)
            if _coconut_match_check_3:  #497 (line in Coconut source)
                chars = _coconut_match_set_name_chars  #497 (line in Coconut source)
                if chars:  #497 (line in Coconut source)

                    return _coconut_tail_call_of(DocumentOnTypeFormattingOptions)(chars[0], Just(chars[1:]))  #498 (line in Coconut source)
                else:  #497 (line in Coconut source)
                    _coconut_match_check_3 = False  #497 (line in Coconut source)

        if not _coconut_match_check_3:  #499 (line in Coconut source)
            if _coconut_match_args_len == 1:  #499 (line in Coconut source)
                if not _coconut_match_kwargs:  #499 (line in Coconut source)
                    _coconut_match_check_3 = True  #499 (line in Coconut source)
            if _coconut_match_check_3:  #499 (line in Coconut source)

                return _coconut_tail_call_of(error)(  #499 (line in Coconut source)
                    "optDocumentOnTypeFormattingTriggerCharacters has to be set if there's a handler for textDocument/onTypeFormatting")  #500 (line in Coconut source)



        if not _coconut_match_check_3:  #495 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _trigger_characters', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #495 (line in Coconut source)




@_coconut_tco  #504 (line in Coconut source)
def _file_operations(options: Options, handled: _coconut.typing.Callable[[Method], bool]) -> FileOperationOptions:  #504 (line in Coconut source)
    return _coconut_tail_call_of(FileOperationOptions)(  #505 (line in Coconut source)
        didCreate=options.optWorkspaceDidCreateFileOperationRegistrationOptions  #506 (line in Coconut source)
        if handled(SMethod_WorkspaceDidCreateFiles)  #507 (line in Coconut source)
        else nothing,  #508 (line in Coconut source)
        willCreate=options.optWorkspaceWillCreateFileOperationRegistrationOptions  #509 (line in Coconut source)
        if handled(SMethod_WorkspaceWillCreateFiles)  #510 (line in Coconut source)
        else nothing,  #511 (line in Coconut source)
        didRename=options.optWorkspaceDidRenameFileOperationRegistrationOptions  #512 (line in Coconut source)
        if handled(SMethod_WorkspaceDidRenameFiles)  #513 (line in Coconut source)
        else nothing,  #514 (line in Coconut source)
        willRename=options.optWorkspaceWillRenameFileOperationRegistrationOptions  #515 (line in Coconut source)
        if handled(SMethod_WorkspaceWillRenameFiles)  #516 (line in Coconut source)
        else nothing,  #517 (line in Coconut source)
        didDelete=options.optWorkspaceDidDeleteFileOperationRegistrationOptions  #518 (line in Coconut source)
        if handled(SMethod_WorkspaceDidDeleteFiles)  #519 (line in Coconut source)
        else nothing,  #520 (line in Coconut source)
        willDelete=options.optWorkspaceWillDeleteFileOperationRegistrationOptions  #521 (line in Coconut source)
        if handled(SMethod_WorkspaceWillDeleteFiles)  #522 (line in Coconut source)
        else nothing)  #523 (line in Coconut source)


# Handling


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_operations)  #504 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def handle(logger: _Logger, m: Method, message: TMessage) -> T.Any:  #530 (line in Coconut source)
    """
    handle :: (m ~ LspM config) => LogAction m (WithSeverity LspProcessingLog) -> SClientMethod meth -> TClientMessage meth -> m ()
    """  #533 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_shutting_down,  #534 (line in Coconut source)
        (lambda stopping: _refuse(logger, m, message)  #535 (line in Coconut source)
        if stopping and m != SMethod_Exit  #536 (line in Coconut source)
        else (seqM)(_by_itself(logger, m, message), _call_handler(logger, m, message))))  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #530 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def _by_itself(logger: _Logger, m: Method, message: TMessage) -> T.Any:  #541 (line in Coconut source)
    """What the server does about a message, before any handler."""  #542 (line in Coconut source)
    _coconut_where_action_0 = _ACTIONS.get(m.method)  #544 (line in Coconut source)


    if _coconut_where_action_0 is None:  #543 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #543 (line in Coconut source)
    return _coconut_tail_call_of(_coconut_where_action_0)(logger, message.params)  #543 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_itself)  #541 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def _call_handler(logger: _Logger, m: Method, message: TMessage) -> T.Any:  #547 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLspEnv,  #548 (line in Coconut source)
        (lambda env: (bind)(liftIO(readTVarIO(env.resState.resRegistrations)),  #549 (line in Coconut source)
            (lambda known: _call(  #550 (line in Coconut source)
                logger,  #551 (line in Coconut source)
                m,  #552 (line in Coconut source)
                message,  #553 (line in Coconut source)
                env,  #554 (line in Coconut source)
                _handlers_for(message, known[m.method]).get(m.method)  #555 (line in Coconut source)
                if m.method in known  #556 (line in Coconut source)
                else _handlers_for(message, env.resHandlers).get(m.method))))))  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_handler)  #547 (line in Coconut source)


def _handlers_for(message: TMessage, handlers: Handlers) -> T.Mapping[str, T.Any]:  #563 (line in Coconut source)
    return (handlers.reqHandlers  #564 (line in Coconut source)
        if (isinstance)(message, TRequestMessage)  #565 (line in Coconut source)
        else handlers.notHandlers)  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handlers_for)  #563 (line in Coconut source)


if TYPE_CHECKING:  #570 (line in Coconut source)
    @_coconut_tco  #570 (line in Coconut source)
    def _call(logger: _Logger, m: Method, message: TMessage, env: LanguageContextEnv[T.Any], handler: _coconut.typing.Optional[(_coconut.typing.Callable[..., T.Any])]) -> T.Any:  #570 (line in Coconut source)

        _coconut_case_item_0 = handler  #578 (line in Coconut source)
        if _coconut.bool():  #578 (line in Coconut source)
            assert _coconut_case_item_0 is None  #578 (line in Coconut source)
            return pure(())  #578 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(TNotificationMessage, _coconut.typing.cast(TNotificationMessage, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #579 (line in Coconut source)
        _coconut_case_item_1 = handler  #579 (line in Coconut source)
        if _coconut.is_instance(message, _coconut_case_instance_0) and _coconut.bool():  #579 (line in Coconut source)
            assert _coconut_case_item_1 is None  #579 (line in Coconut source)
            _coconut_where_optional_0 = isOptionalMethod(m)  #585 (line in Coconut source)
            return logger(  #579 (line in Coconut source)
                WithSeverity(  #580 (line in Coconut source)
                    MissingHandler(_coconut_where_optional_0, m),  #581 (line in Coconut source)
                    Severity.Warning if _coconut_where_optional_0 else Severity.Error))  #582 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(TNotificationMessage, _coconut.typing.cast(TNotificationMessage, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #586 (line in Coconut source)
        if _coconut.is_instance(message, _coconut_case_instance_1):  #586 (line in Coconut source)
            _coconut_case_handler_0 = _coconut_sentinel  #586 (line in Coconut source)
            _coconut_case_message_1 = message  #586 (line in Coconut source)
            return liftIO(_coconut_case_handler_0(_coconut_case_message_1))  #587 (line in Coconut source)
        _coconut_case_item_2 = handler  #588 (line in Coconut source)
        if _coconut.bool():  #588 (line in Coconut source)
            assert _coconut_case_item_2 is None  #588 (line in Coconut source)
            _coconut_case_request_0 = message  #588 (line in Coconut source)
            return _respond(_coconut_case_request_0, Right(None))  #588 (line in Coconut source)
        if handler is None:  #589 (line in Coconut source)
            _coconut_case_request_1 = message  #589 (line in Coconut source)
            return (seqM)(logger(WithSeverity(MissingHandler(False, m), Severity.Error)), _respond(  #590 (line in Coconut source)
                _coconut_case_request_1,  #591 (line in Coconut source)
                Left(  #592 (line in Coconut source)
                    TResponseError(ErrorCodes.MethodNotFound, f"No handler for: {m.method}"))))  #593 (line in Coconut source)
        _coconut_case_request_2 = message  #596 (line in Coconut source)
        return liftIO(  #596 (line in Coconut source)
            handler(_coconut_case_request_2, _coconut_base_compose(_coconut_partial(_respond, _coconut_case_request_2), (_coconut_partial(runLspT, env), 0, False))).__bind__(  #597 (line in Coconut source)
                lambda _: env.resWaitSender if m == SMethod_Shutdown else IO.__pure__(())))  #598 (line in Coconut source)


else:  #570 (line in Coconut source)
    @_coconut_tco  #570 (line in Coconut source)
    @_coconut_match_params('0 logger, m, message, env, handler', {"logger": '_Logger', "m": 'Method', "message": 'TMessage', "env": 'LanguageContextEnv[T.Any]', "handler": '_coconut.typing.Optional[(_coconut.typing.Callable[..., T.Any])]', "return": 'T.Any'})  #570 (line in Coconut source)
    def _call(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #570 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #570 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #570 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #570 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #570 (line in Coconut source)
        if not _coconut_match_check_4:  #578 (line in Coconut source)
            if _coconut_match_args_len == 5:  #578 (line in Coconut source)
                if (_coconut_match_args[1] == SMethod_Exit) and (_coconut_match_args[4] is None):  #578 (line in Coconut source)
                    if not _coconut_match_kwargs:  #578 (line in Coconut source)
                        _coconut_match_check_4 = True  #578 (line in Coconut source)
            if _coconut_match_check_4:  #578 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #578 (line in Coconut source)

        if not _coconut_match_check_4:  #579 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("logger" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs):  #579 (line in Coconut source)
                if _coconut_match_args[4] is None:  #579 (line in Coconut source)
                    _coconut_match_set_name_logger = _coconut_match_args[0]  #579 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[1]  #579 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[2], TNotificationMessage):  #579 (line in Coconut source)
                        if not _coconut_match_kwargs:  #579 (line in Coconut source)
                            _coconut_match_check_4 = True  #579 (line in Coconut source)
            if _coconut_match_check_4:  #579 (line in Coconut source)
                logger = _coconut_match_set_name_logger  #579 (line in Coconut source)
                m = _coconut_match_set_name_m  #579 (line in Coconut source)

                _coconut_where_optional_0 = isOptionalMethod(m)  #585 (line in Coconut source)
                return _coconut_tail_call_of(logger)(  #579 (line in Coconut source)
                    WithSeverity(  #580 (line in Coconut source)
                        MissingHandler(_coconut_where_optional_0, m),  #581 (line in Coconut source)
                        Severity.Warning if _coconut_where_optional_0 else Severity.Error))  #582 (line in Coconut source)


        if not _coconut_match_check_4:  #586 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #586 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("message" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("handler" in _coconut_match_kwargs)):  #586 (line in Coconut source)
                if (isinstance)(_coconut_match_args[2], TNotificationMessage):  #586 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_args[2]  #586 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("handler")  #586 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_26  #586 (line in Coconut source)
                    if not _coconut_match_kwargs:  #586 (line in Coconut source)
                        _coconut_match_check_4 = True  #586 (line in Coconut source)
            if _coconut_match_check_4:  #586 (line in Coconut source)
                message = _coconut_match_set_name_message  #586 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #586 (line in Coconut source)

                return _coconut_tail_call_of(liftIO)(handler(message))  #587 (line in Coconut source)

        if not _coconut_match_check_4:  #588 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #588 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("request" not in _coconut_match_kwargs):  #588 (line in Coconut source)
                if (_coconut_match_args[1] == SMethod_Shutdown) and (_coconut_match_args[4] is None):  #588 (line in Coconut source)
                    _coconut_match_set_name_request = _coconut_match_args[2]  #588 (line in Coconut source)
                    if not _coconut_match_kwargs:  #588 (line in Coconut source)
                        _coconut_match_check_4 = True  #588 (line in Coconut source)
            if _coconut_match_check_4:  #588 (line in Coconut source)
                request = _coconut_match_set_name_request  #588 (line in Coconut source)

                return _coconut_tail_call_of(_respond)(request, Right(None))  #588 (line in Coconut source)

        if not _coconut_match_check_4:  #589 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #589 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("logger" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs) and ("request" not in _coconut_match_kwargs):  #589 (line in Coconut source)
                if _coconut_match_args[4] is None:  #589 (line in Coconut source)
                    _coconut_match_set_name_logger = _coconut_match_args[0]  #589 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[1]  #589 (line in Coconut source)
                    _coconut_match_set_name_request = _coconut_match_args[2]  #589 (line in Coconut source)
                    if not _coconut_match_kwargs:  #589 (line in Coconut source)
                        _coconut_match_check_4 = True  #589 (line in Coconut source)
            if _coconut_match_check_4:  #589 (line in Coconut source)
                logger = _coconut_match_set_name_logger  #589 (line in Coconut source)
                m = _coconut_match_set_name_m  #589 (line in Coconut source)
                request = _coconut_match_set_name_request  #589 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(logger(WithSeverity(MissingHandler(False, m), Severity.Error)), _respond(  #590 (line in Coconut source)
                    request,  #591 (line in Coconut source)
                    Left(  #592 (line in Coconut source)
                        TResponseError(ErrorCodes.MethodNotFound, f"No handler for: {m.method}"))))  #593 (line in Coconut source)

        if not _coconut_match_check_4:  #596 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #596 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("request" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("env" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("handler" in _coconut_match_kwargs)):  #596 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #596 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("request")  #596 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("env")  #596 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("handler")  #596 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_27  #596 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_28  #596 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_29  #596 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_30  #596 (line in Coconut source)
                if not _coconut_match_kwargs:  #596 (line in Coconut source)
                    _coconut_match_check_4 = True  #596 (line in Coconut source)
            if _coconut_match_check_4:  #596 (line in Coconut source)
                m = _coconut_match_set_name_m  #596 (line in Coconut source)
                request = _coconut_match_set_name_request  #596 (line in Coconut source)
                env = _coconut_match_set_name_env  #596 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #596 (line in Coconut source)

                return _coconut_tail_call_of(liftIO)(  #596 (line in Coconut source)
                    handler(request, _coconut_base_compose(_coconut_partial(_respond, request), (_coconut_partial(runLspT, env), 0, False))).__bind__(  #597 (line in Coconut source)
                        lambda _: env.resWaitSender if m == SMethod_Shutdown else IO.__pure__(())))  #598 (line in Coconut source)



        if _coconut_match_check_4 is False:  #570 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _call', _coconut_match_args, _coconut_match_kwargs)  #570 (line in Coconut source)




@_coconut_tco  #603 (line in Coconut source)
def _respond(request: T.Any, result: Either[TResponseError[T.Any], T.Any]) -> T.Any:  #603 (line in Coconut source)
    return _coconut_tail_call_of(sendToClient)(FromServerRsp(request.method, TResponseMessage(request.id_, result)))  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respond)  #603 (line in Coconut source)


@_coconut_tco  #607 (line in Coconut source)
def _refuse(logger: _Logger, m: Method, message: TMessage) -> T.Any:  #607 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(logger(WithSeverity(MessageDuringShutdown(m), Severity.Warning)), (  #608 (line in Coconut source)
        _respond(  #609 (line in Coconut source)
            message,  #610 (line in Coconut source)
            Left(TResponseError(ErrorCodes.InvalidRequest, "Server is shutdown"))) if  #611 (line in Coconut source)
        (isinstance)(message, TRequestMessage)  #613 (line in Coconut source)
        else pure(())))  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refuse)  #607 (line in Coconut source)


@_coconut_tco  #618 (line in Coconut source)
def _signal(  #618 (line in Coconut source)
    barrier: _coconut.typing.Callable[[LanguageContextState[T.Any]], T.Any],  #619 (line in Coconut source)
    note: LspProcessingLog,  #620 (line in Coconut source)
    logger: _Logger,  #621 (line in Coconut source)
    _params: T.Any  #622 (line in Coconut source)
    ) -> T.Any:  #623 (line in Coconut source)
    return _coconut_tail_call_of((bind))((seqM)(logger(WithSeverity(note, Severity.Info)), getLspEnv),  #624 (line in Coconut source)
        (lambda env: liftIO(signalBarrier(barrier(env.resState), ()))))  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signal)  #618 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def _change_vfs(  #629 (line in Coconut source)
    change: _coconut.typing.Callable[[T.Any, VFS], (_coconut.typing.Tuple[_coconut.typing.Sequence[WithSeverity[VfsLog]], VFS])],  #630 (line in Coconut source)
    logger: _Logger,  #631 (line in Coconut source)
    params: T.Any  #632 (line in Coconut source)
    ) -> T.Any:  #633 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_stating(((lambda _coconut_obj: _coconut_obj.resVFS) if TYPE_CHECKING else _coconut.operator.attrgetter("resVFS")), _coconut_partial(_changed_vfs, change, params)), _coconut_partial(mapM_, mapLog(OfVfs, logger)))  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_vfs)  #629 (line in Coconut source)


def _changed_vfs(  #637 (line in Coconut source)
    change: _coconut.typing.Callable[[T.Any, VFS], (_coconut.typing.Tuple[_coconut.typing.Sequence[WithSeverity[VfsLog]], VFS])],  #638 (line in Coconut source)
    params: T.Any,  #639 (line in Coconut source)
    files: VFSData) -> (  #640 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Sequence[WithSeverity[VfsLog]], VFSData]):  #641 (line in Coconut source)
    _coconut_where_logs_0, _coconut_where_new_0 = change(params, files.vfsData)  #643 (line in Coconut source)


    return (_coconut_where_logs_0, files._replace(vfsData=_coconut_where_new_0))  #642 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed_vfs)  #637 (line in Coconut source)


@_coconut_tco  #646 (line in Coconut source)
def _update_folders(  #646 (line in Coconut source)
    _logger: _Logger,  #647 (line in Coconut source)
    params: DidChangeWorkspaceFoldersParams  #648 (line in Coconut source)
    ) -> T.Any:  #649 (line in Coconut source)
    return _coconut_tail_call_of(_stating)(  #650 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.resWorkspaceFolders) if TYPE_CHECKING else _coconut.operator.attrgetter("resWorkspaceFolders")),  #651 (line in Coconut source)
        lambda folders: ((), (  #652 (line in Coconut source)
                *(f for f in folders if f not in params.event.removed),  #655 (line in Coconut source)
                *params.event.added)))  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_update_folders)  #646 (line in Coconut source)


@_coconut_tco  #662 (line in Coconut source)
def _cancel_progress(logger: _Logger, params: WorkDoneProgressCancelParams) -> T.Any:  #662 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLspEnv,  #663 (line in Coconut source)
        (lambda env: (bind)(liftIO(readTVarIO(env.resState.resProgressCancel)),  #664 (line in Coconut source)
            (lambda cancels:  #665 (line in Coconut source)
            (seqM)(  #667 (line in Coconut source)
            logger(  #665 (line in Coconut source)
                WithSeverity(ProgressCancel(params.token), Severity.Debug)),  #666 (line in Coconut source)
            liftIO(cancels[params.token]))  #667 (line in Coconut source)
            if params.token in cancels  #668 (line in Coconut source)
            else pure(())))))  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cancel_progress)  #662 (line in Coconut source)


@_coconut_tco  #674 (line in Coconut source)
def _started(logger: _Logger, _params: T.Any) -> T.Any:  #674 (line in Coconut source)
    """Asks to be told about changes of the settings, and for what they are now."""  #675 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((bind)(getLspEnv,  #676 (line in Coconut source)
        (lambda env: trySendRegistration(  #677 (line in Coconut source)
            mapLog(OfLspCore, logger),  #678 (line in Coconut source)
            SMethod_WorkspaceDidChangeConfiguration,  #679 (line in Coconut source)
            DidChangeConfigurationRegistrationOptions(Just(env.resConfigSection))))),  #680 (line in Coconut source)
        requestConfigUpdate(mapLog(OfLspCore, logger)))  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_started)  #674 (line in Coconut source)


@_coconut_tco  #685 (line in Coconut source)
def _config_changed(  #685 (line in Coconut source)
    logger: _Logger,  #686 (line in Coconut source)
    params: DidChangeConfigurationParams  #687 (line in Coconut source)
    ) -> T.Any:  #688 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((bind)(getLspEnv,  #689 (line in Coconut source)
        (lambda env: tryChangeConfig(  #690 (line in Coconut source)
            mapLog(OfLspCore, logger),  #691 (line in Coconut source)
            lookForConfigSection(env.resConfigSection, params.settings)))),  #692 (line in Coconut source)
        requestConfigUpdate(mapLog(OfLspCore, logger)))  #694 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_config_changed)  #685 (line in Coconut source)


_ACTIONS: T.Mapping[str, _coconut.typing.Callable[[_Logger, T.Any], T.Any]] = {  #697 (line in Coconut source)
    SMethod_WorkspaceDidChangeWorkspaceFolders.method: _update_folders,  #698 (line in Coconut source)
    SMethod_WorkspaceDidChangeConfiguration.method: _config_changed,  #699 (line in Coconut source)
    SMethod_Initialized.method: _started,  #700 (line in Coconut source)
    SMethod_Exit.method: _coconut_lambda_partial(_signal, ((lambda _coconut_obj: _coconut_obj.resExit) if TYPE_CHECKING else _coconut.operator.attrgetter("resExit")), Exiting()),  #701 (line in Coconut source)
    SMethod_Shutdown.method: _coconut_lambda_partial(_signal, ((lambda _coconut_obj: _coconut_obj.resShutdown) if TYPE_CHECKING else _coconut.operator.attrgetter("resShutdown")), ShuttingDown()),  #702 (line in Coconut source)
    SMethod_TextDocumentDidOpen.method: _coconut_partial(_change_vfs, openVFS),  #703 (line in Coconut source)
    SMethod_TextDocumentDidChange.method: _coconut_partial(_change_vfs, changeFromClientVFS),  #704 (line in Coconut source)
    SMethod_TextDocumentDidClose.method: _coconut_partial(_change_vfs, closeVFS),  #705 (line in Coconut source)
    SMethod_WindowWorkDoneProgressCancel.method: _cancel_progress}  #706 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #697 (line in Coconut source)


__all__ = [  #710 (line in Coconut source)
    "Exiting",  #711 (line in Coconut source)
    "handle",  #712 (line in Coconut source)
    "inferServerCapabilities",  #713 (line in Coconut source)
    "initializeRequestHandler",  #714 (line in Coconut source)
    "lookForConfigSection",  #715 (line in Coconut source)
    "LspProcessingLog",  #716 (line in Coconut source)
    "MessageDuringShutdown",  #717 (line in Coconut source)
    "MessageProcessingError",  #718 (line in Coconut source)
    "MissingHandler",  #719 (line in Coconut source)
    "OfLspCore",  #720 (line in Coconut source)
    "OfVfs",  #721 (line in Coconut source)
    "processMessage",  #722 (line in Coconut source)
    "ProgressCancel",  #723 (line in Coconut source)
    "ShuttingDown"]  #724 (line in Coconut source)
