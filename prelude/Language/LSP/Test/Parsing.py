#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6ae96345

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/LSP/Test/Parsing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Test.Parsing: sessions that wait for some message. They fail if
the next one is another, so skipManyTill(anyMessage, message(...)) is what
waits for one that may come later.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import alt  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import CustomMethod  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import FromServerMess  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import FromServerMessage  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import FromServerRsp  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import LspId  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import Method  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import Request  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import SMethod_TextDocumentPublishDiagnostics  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import SMethod_WindowLogMessage  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import SMethod_WindowShowDocument  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import SMethod_WindowShowMessage  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import SMethod_WindowShowMessageRequest  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import SMethod_WorkspaceConfiguration  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import TNotificationMessage  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import TRequestMessage  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import TResponseMessage  #11 (line in Coconut source)
from prelude.Language.LSP.Test.Session import Session  #29 (line in Coconut source)
from prelude.Language.LSP.Test.Session import named  #29 (line in Coconut source)
from prelude.Language.LSP.Test.Session import satisfyMaybe  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def satisfy(  #32 (line in Coconut source)
    pred: _coconut.typing.Callable[[FromServerMessage[T.Any]], bool]  #33 (line in Coconut source)
    ) -> Session[FromServerMessage[T.Any]]:  #34 (line in Coconut source)
    """
    satisfy :: (FromServerMessage -> Bool) -> Session FromServerMessage
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(satisfyMaybe)(lambda message: Just(message) if pred(message) else nothing)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #32 (line in Coconut source)


if TYPE_CHECKING:  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def _sent(m: Method, kind: T.Any, message: FromServerMessage[T.Any]) -> Maybe[T.Any]:  #41 (line in Coconut source)
        """The request or notification of some method, if that's what a message is."""  #41 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, FromServerMess, 'FromServerMess', 2)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        if _coconut.isinstance(message, FromServerMess):  #44 (line in Coconut source)
            found = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(message))[0]  #44 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(FromServerMess)(message))[1]  #44 (line in Coconut source)
            return Just(x) if found == m and (isinstance)(x, kind) else nothing  #45 (line in Coconut source)
        return nothing  #46 (line in Coconut source)


else:  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    @_coconut_match_params('3 m, kind, message', {"m": 'Method', "kind": 'T.Any', "message": 'FromServerMessage[T.Any]', "return": 'Maybe[T.Any]'})  #41 (line in Coconut source)
    def _sent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)
        """The request or notification of some method, if that's what a message is."""  #41 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs) and ("kind" not in _coconut_match_kwargs):  #44 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #44 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[1]  #44 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, FromServerMess if TYPE_CHECKING or _coconut_type(FromServerMess) is _coconut_type else _coconut_checkable(FromServerMess)):  #44 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, FromServerMess, 'FromServerMess', 2)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #44 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_1[0]  #44 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[1]  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_0 = True  #44 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #44 (line in Coconut source)
                        _coconut_match_check_0 = None  #44 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, FromServerMess, 'FromServerMess', 2, ())  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                m = _coconut_match_set_name_m  #44 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #44 (line in Coconut source)
                found = _coconut_match_set_name_found  #44 (line in Coconut source)
                x = _coconut_match_set_name_x  #44 (line in Coconut source)

                if found == m and (isinstance)(x, kind):  #45 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(x)  #45 (line in Coconut source)
                return nothing  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            if _coconut_match_args_len == 3:  #46 (line in Coconut source)
                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                    _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)

                return nothing  #46 (line in Coconut source)



        if not _coconut_match_check_0:  #41 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sent', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #41 (line in Coconut source)




@_coconut_tco  #49 (line in Coconut source)
def message(m: Method) -> Session[T.Any]:  #49 (line in Coconut source)
    """
    message :: SServerMethod m -> Session (TMessage m)
    -- a request or a notification
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(named)(f"Request for: {m}", satisfyMaybe(_coconut_partial(_sent, m, object)))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(message)  #49 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def customRequest(name: str) -> Session[TRequestMessage[T.Any]]:  #57 (line in Coconut source)
    """
    customRequest :: KnownSymbol s => Proxy s -> Session (TMessage (Method_CustomMethod s))
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(named)(name, satisfyMaybe(_coconut_partial(_sent, CustomMethod(name), TRequestMessage)))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customRequest)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def customNotification(name: str) -> Session[TNotificationMessage[T.Any]]:  #64 (line in Coconut source)
    """
    customNotification :: KnownSymbol s => Proxy s -> Session (TMessage (Method_CustomMethod s))
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(named)(name, satisfyMaybe(_coconut_partial(_sent, CustomMethod(name), TNotificationMessage)))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customNotification)  #64 (line in Coconut source)


def _is_sent(kind: T.Any, message: FromServerMessage[T.Any]) -> bool:  #71 (line in Coconut source)
    return (isinstance)(message, FromServerMess) and ((isinstance)(message.message, kind))  #72 (line in Coconut source)


#: anyNotification :: Session FromServerMessage
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_sent)  #71 (line in Coconut source)


anyNotification = named("Any notification", satisfy(_coconut_partial(_is_sent, TNotificationMessage)))  #76 (line in Coconut source)

#: anyRequest :: Session FromServerMessage
anyRequest = named("Any request", satisfy(_coconut_partial(_is_sent, TRequestMessage)))  #79 (line in Coconut source)

#: anyResponse :: Session FromServerMessage
anyResponse = named("Any response", satisfy(_coconut_complex_partial(isinstance, {1: FromServerRsp}, 2, ())))  #82 (line in Coconut source)

#: anyMessage :: Session FromServerMessage
anyMessage = satisfy(const(True))  #85 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def _answers(m: _coconut.typing.Union[Request[T.Any, T.Any], CustomMethod], i: _coconut.typing.Optional[LspId], message: FromServerMessage[T.Any]) -> Maybe[T.Any]:  #88 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, FromServerRsp, 'FromServerRsp', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        if _coconut.isinstance(message, FromServerRsp):  #94 (line in Coconut source)
            found = _coconut.data_fields_tuple(_coconut.fields_of(FromServerRsp)(message))[0]  #94 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(FromServerRsp)(message))[1]  #94 (line in Coconut source)
            return Just(x) if found == m and (i is None or x.id_ == i) else nothing  #95 (line in Coconut source)
        return nothing  #96 (line in Coconut source)


else:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_match_params('3 m, i, message', {"m": '_coconut.typing.Union[Request[T.Any, T.Any], CustomMethod]', "i": '_coconut.typing.Optional[LspId]', "message": 'FromServerMessage[T.Any]', "return": 'Maybe[T.Any]'})  #88 (line in Coconut source)
    def _answers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        if not _coconut_match_check_1:  #94 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs):  #94 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[1]  #94 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, FromServerRsp if TYPE_CHECKING or _coconut_type(FromServerRsp) is _coconut_type else _coconut_checkable(FromServerRsp)):  #94 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, FromServerRsp, 'FromServerRsp', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_3[0]  #94 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[1]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_1 = True  #94 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #94 (line in Coconut source)
                        _coconut_match_check_1 = None  #94 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_2, FromServerRsp, 'FromServerRsp', 2, ())  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                m = _coconut_match_set_name_m  #94 (line in Coconut source)
                i = _coconut_match_set_name_i  #94 (line in Coconut source)
                found = _coconut_match_set_name_found  #94 (line in Coconut source)
                x = _coconut_match_set_name_x  #94 (line in Coconut source)

                if found == m and (i is None or x.id_ == i):  #95 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(x)  #95 (line in Coconut source)
                return nothing  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            if _coconut_match_args_len == 3:  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)

                return nothing  #96 (line in Coconut source)



        if not _coconut_match_check_1:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _answers', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #88 (line in Coconut source)




_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def response(  #99 (line in Coconut source)
    m: _coconut.typing.Union[Request[T.Any, _coconut_typevar_R_0], CustomMethod]  #100 (line in Coconut source)
    ) -> Session[TResponseMessage[_coconut_typevar_R_0]]:  #101 (line in Coconut source)
    """
    response :: SMethod m -> Session (TResponseMessage m)
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(named)(f"Response for: {m}", satisfyMaybe(_coconut_partial(_answers, m, None)))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(response)  #99 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def responseForId(  #108 (line in Coconut source)
    m: _coconut.typing.Union[Request[T.Any, _coconut_typevar_R_1], CustomMethod],  #109 (line in Coconut source)
    i: LspId  #110 (line in Coconut source)
    ) -> Session[TResponseMessage[_coconut_typevar_R_1]]:  #111 (line in Coconut source)
    """
    responseForId :: SMethod m -> LspId m -> Session (TResponseMessage m)
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(named)(f"Response for id: {i}", satisfyMaybe(_coconut_partial(_answers, m, i)))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseForId)  #108 (line in Coconut source)


def _is_one_of(methods: _coconut.typing.Sequence[Method], message: FromServerMessage[T.Any]) -> bool:  #118 (line in Coconut source)
    return (isinstance)(message, FromServerMess) and message.method in methods  #119 (line in Coconut source)


#: loggingNotification :: Session FromServerMessage
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_one_of)  #118 (line in Coconut source)


loggingNotification = named(  #123 (line in Coconut source)
    "Logging notification",  #124 (line in Coconut source)
    satisfy(  #125 (line in Coconut source)
        _coconut_partial(_is_one_of, (  #126 (line in Coconut source)
                SMethod_WindowLogMessage,  #128 (line in Coconut source)
                SMethod_WindowShowMessage,  #129 (line in Coconut source)
                SMethod_WindowShowMessageRequest,  #130 (line in Coconut source)
                SMethod_WindowShowDocument))))  #131 (line in Coconut source)

#: configurationRequest :: Session FromServerMessage
configurationRequest = named(  #138 (line in Coconut source)
    "Configuration request",  #139 (line in Coconut source)
    satisfy(_coconut_partial(_is_one_of, (SMethod_WorkspaceConfiguration,))))  #140 (line in Coconut source)

#: loggingOrConfiguration :: Session FromServerMessage
loggingOrConfiguration = (alt)(loggingNotification, configurationRequest)  #144 (line in Coconut source)

#: publishDiagnosticsNotification :: Session (TMessage Method_TextDocumentPublishDiagnostics)
publishDiagnosticsNotification = named(  #147 (line in Coconut source)
    "Publish diagnostics notification",  #148 (line in Coconut source)
    satisfyMaybe(  #149 (line in Coconut source)
        _coconut_partial(_sent, SMethod_TextDocumentPublishDiagnostics, TNotificationMessage)))  #150 (line in Coconut source)


__all__ = [  #155 (line in Coconut source)
    "anyMessage",  #156 (line in Coconut source)
    "anyNotification",  #157 (line in Coconut source)
    "anyRequest",  #158 (line in Coconut source)
    "anyResponse",  #159 (line in Coconut source)
    "configurationRequest",  #160 (line in Coconut source)
    "customNotification",  #161 (line in Coconut source)
    "customRequest",  #162 (line in Coconut source)
    "loggingNotification",  #163 (line in Coconut source)
    "loggingOrConfiguration",  #164 (line in Coconut source)
    "message",  #165 (line in Coconut source)
    "publishDiagnosticsNotification",  #166 (line in Coconut source)
    "response",  #167 (line in Coconut source)
    "responseForId",  #168 (line in Coconut source)
    "satisfy"]  #169 (line in Coconut source)
