#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd2da5a51

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/HTTP2/H2/Headers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP2.H2.Headers: which header fields HTTP/2 allows (RFC 9113,
section 8), and how they're sent.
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



from prelude.base.io import unIO  #6 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import Nothing  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Network.HPACK.HeaderBlock import decodeTokenHeader  #8 (line in Coconut source)
from prelude.Network.HPACK.HeaderBlock import encodeTokenHeader  #8 (line in Coconut source)
from prelude.Network.HPACK.Table import DynamicTable  #9 (line in Coconut source)
from prelude.Network.HPACK.Types import DecodeError  #10 (line in Coconut source)
from prelude.Network.HPACK.Types import EncodeStrategy  #10 (line in Coconut source)
from prelude.Network.HPACK.Types import IllegalHeaderName  #10 (line in Coconut source)
from prelude.Network.HPACK.Types import Linear  #10 (line in Coconut source)
from prelude.Network.HPACK.Types import TooLargeHeader  #10 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeader  #13 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeaderList  #13 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeaderTable  #13 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import ValueTable  #13 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import Token  #16 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import isMaxTokenIx  #16 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import toToken  #16 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenAuthority  #16 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenConnection  #16 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenContentLength  #16 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenFoldedKey  #16 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenHost  #16 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenMethod  #16 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenPath  #16 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenScheme  #16 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenStatus  #16 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenTE  #16 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenTransferEncoding  #16 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #32 (line in Coconut source)
from prelude.Network.HTTP2.Frame import CompressionError  #33 (line in Coconut source)
from prelude.Network.HTTP2.Frame import ContinuationFrame  #33 (line in Coconut source)
from prelude.Network.HTTP2.Frame import EncodeInfo  #33 (line in Coconut source)
from prelude.Network.HTTP2.Frame import HeadersFrame  #33 (line in Coconut source)
from prelude.Network.HTTP2.Frame import ProtocolError  #33 (line in Coconut source)
from prelude.Network.HTTP2.Frame import Priority  #33 (line in Coconut source)
from prelude.Network.HTTP2.Frame import PushPromiseFrame  #33 (line in Coconut source)
from prelude.Network.HTTP2.Frame import StreamId  #33 (line in Coconut source)
from prelude.Network.HTTP2.Frame import encodeFrame  #33 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionErrorIsSent  #44 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import StreamErrorIsSent  #44 (line in Coconut source)


_CONNECTION_SPECIFIC = _coconut.frozenset([b"keep-alive", b"proxy-connection", b"upgrade"])  #47 (line in Coconut source)
_REMOVED = _CONNECTION_SPECIFIC | _coconut.frozenset([b"connection", b"transfer-encoding"])  #48 (line in Coconut source)
_FORBIDDEN = _coconut.frozenset([0, 10, 13])  #49 (line in Coconut source)
_REQUEST_PSEUDOS = (tokenMethod, tokenScheme, tokenPath, tokenAuthority)  #50 (line in Coconut source)


def tokenHeaders(headers: _coconut.typing.Sequence[Header]) -> TokenHeaderList:  #53 (line in Coconut source)
    """The fields of a message to send, without those that are about a connection."""  #54 (line in Coconut source)
    return [  #55 (line in Coconut source)
        (toToken(name.foldedCase), value)  #56 (line in Coconut source)
        for name, value in headers  #57 (line in Coconut source)
        if name.foldedCase not in _REMOVED]  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokenHeaders)  #53 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _value(token: Token, table: ValueTable) -> _coconut.typing.Optional[bytes]:  #62 (line in Coconut source)
    return _coconut_tail_call_of(table.get)(token.tokenKey)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #62 (line in Coconut source)


def _is_visible(value: _coconut.typing.Optional[bytes]) -> bool:  #65 (line in Coconut source)
    return value is None or all([w > 32 and w != 127 for w in value])  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_visible)  #65 (line in Coconut source)


if TYPE_CHECKING:  #69 (line in Coconut source)
    def _is_valid_field(field: TokenHeader) -> bool:  #69 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((field,)))  #71 (line in Coconut source)
        _coconut_case_item_0 = field  #71 (line in Coconut source)
        if _coconut.bool():  #71 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #71 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #71 (line in Coconut source)
            _coconut_case_value_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)
            if not _FORBIDDEN.isdisjoint(_coconut_case_value_0):  #71 (line in Coconut source)
                return False  #71 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((field,)))  #72 (line in Coconut source)
        _coconut_case_item_1 = field  #72 (line in Coconut source)
        if _coconut.bool():  #72 (line in Coconut source)
            _coconut_case_value_1 = _coconut_sentinel  #72 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #72 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #72 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
            return _coconut_case_value_1 == b"trailers"  #72 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((field,)))  #73 (line in Coconut source)
        _coconut_case_item_3 = field  #73 (line in Coconut source)
        if _coconut.bool():  #73 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #73 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #73 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
            return False  #73 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((field,)))  #74 (line in Coconut source)
        _coconut_case_item_5 = field  #74 (line in Coconut source)
        if _coconut.bool():  #74 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #74 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #74 (line in Coconut source)
            token = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)
            if isMaxTokenIx(token.tokenIx):  #74 (line in Coconut source)
                _coconut_where_name_0 = tokenFoldedKey(token)  #78 (line in Coconut source)
                return (_coconut_where_name_0 not in _CONNECTION_SPECIFIC  #75 (line in Coconut source)
                    and all([32 < w < 127 and w != 58 for w in _coconut_where_name_0]))  #76 (line in Coconut source)

        return True  #79 (line in Coconut source)


else:  #69 (line in Coconut source)
    @_coconut_match_params('1 field', {"field": 'TokenHeader', "return": 'bool'})  #69 (line in Coconut source)
    def _is_valid_field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if not TYPE_CHECKING:  #71 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #71 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #71 (line in Coconut source)
                if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #71 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #71 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_0[1]  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_0 = True  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)
                    value = _coconut_match_set_name_value  #71 (line in Coconut source)
                    if not _FORBIDDEN.isdisjoint(value):  #71 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #71 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, value) if not _FORBIDDEN.isdisjoint(value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #71 (line in Coconut source)

                        return False  #71 (line in Coconut source)
                    else:  #71 (line in Coconut source)
                        _coconut_match_check_0 = False  #71 (line in Coconut source)
                        if not TYPE_CHECKING:  #71 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #72 (line in Coconut source)
                if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #72 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2) and (_coconut_match_temp_1[0] == tokenTE):  #72 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_1[1]  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    value = _coconut_match_set_name_value  #72 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #72 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((==tokenTE, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #72 (line in Coconut source)

                    return value == b"trailers"  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #73 (line in Coconut source)
                if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #73 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #73 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[0]  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    _coconut_match_check_0 = False  #73 (line in Coconut source)
                    if not _coconut_match_check_0:  #73 (line in Coconut source)
                        if _coconut_match_temp_3 == tokenConnection:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)

                    if not _coconut_match_check_0:  #73 (line in Coconut source)
                        if _coconut_match_temp_3 == tokenTransferEncoding:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)

                if _coconut_match_check_0:  #73 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #73 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((==tokenConnection or ==tokenTransferEncoding, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #73 (line in Coconut source)

                    return False  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #74 (line in Coconut source)
                if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #74 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #74 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_4[0]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_0 = True  #74 (line in Coconut source)
                if _coconut_match_check_0:  #74 (line in Coconut source)
                    token = _coconut_match_set_name_token  #74 (line in Coconut source)
                    if isMaxTokenIx(token.tokenIx):  #74 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #74 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((token, _) if isMaxTokenIx(token.tokenIx))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)

                        _coconut_where_name_0 = tokenFoldedKey(token)  #78 (line in Coconut source)
                        return (_coconut_where_name_0 not in _CONNECTION_SPECIFIC  #75 (line in Coconut source)
                            and all([32 < w < 127 and w != 58 for w in _coconut_where_name_0]))  #76 (line in Coconut source)

                    else:  #74 (line in Coconut source)
                        _coconut_match_check_0 = False  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)

                return True  #79 (line in Coconut source)



        if _coconut_match_check_0 is False:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_valid_field', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)




def _has_valid_length(fields: TokenHeaderList) -> bool:  #82 (line in Coconut source)
    _coconut_where_lengths_0 = [value for token, value in fields if token is tokenContentLength]  #86 (line in Coconut source)


    return (not _coconut_where_lengths_0 or (_coconut_where_lengths_0[0].isdigit() and len(_coconut_where_lengths_0[0]) < 20 and len(set(_coconut_where_lengths_0)) == 1))  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_valid_length)  #82 (line in Coconut source)


def isValidRequest(headers: TokenHeaderTable) -> bool:  #89 (line in Coconut source)
    """Whether a request has what it has to, and nothing that it mustn't."""  #90 (line in Coconut source)
    fields, table = headers  #91 (line in Coconut source)
    method, scheme, path, authority = [  #92 (line in Coconut source)
        _value(token, table) for token in _REQUEST_PSEUDOS]  #93 (line in Coconut source)
    host = _value(tokenHost, table)  #95 (line in Coconut source)
    return (  #96 (line in Coconut source)
        method is not None  #97 (line in Coconut source)
        and _value(tokenStatus, table) is None  #98 (line in Coconut source)
        and all(map(_is_visible, (method, scheme, path, authority)))  #99 (line in Coconut source)
        and all(map(_is_valid_field, fields))  #100 (line in Coconut source)
        and _has_valid_length(fields)  #101 (line in Coconut source)
        and (  #102 (line in Coconut source)
            path is None and scheme is None and authority is not None  #103 (line in Coconut source)
            if method == b"CONNECT"  #104 (line in Coconut source)
            else scheme is not None and bool(path) and ((host if authority is None else authority)) is not None)  #105 (line in Coconut source)
        and (authority is None or host is None or authority == host))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValidRequest)  #89 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def isValidResponse(headers: TokenHeaderTable) -> bool:  #111 (line in Coconut source)
    fields, table = headers  #112 (line in Coconut source)
    status = _value(tokenStatus, table)  #113 (line in Coconut source)
    if TYPE_CHECKING:  #114 (line in Coconut source)
        return (status is not None  #115 (line in Coconut source)
            and len(status) == 3  #116 (line in Coconut source)
            and status.isdigit()  #117 (line in Coconut source)
            and all([_value(token, table) is None for token in _REQUEST_PSEUDOS])  #118 (line in Coconut source)
            and all(map(_is_valid_field, fields))  #119 (line in Coconut source)
            and _has_valid_length(fields))  #120 (line in Coconut source)
    else:  #115 (line in Coconut source)
        if not (status is not None):  #115 (line in Coconut source)
            return False  #115 (line in Coconut source)
        _coconut_tail_operand_0 = len(status) == 3  #116 (line in Coconut source)
        if not _coconut_tail_operand_0:  #117 (line in Coconut source)
            return _coconut_tail_operand_0  #117 (line in Coconut source)
        _coconut_tail_operand_0 = status.isdigit()  #117 (line in Coconut source)
        if not _coconut_tail_operand_0:  #118 (line in Coconut source)
            return _coconut_tail_operand_0  #118 (line in Coconut source)
        _coconut_tail_operand_0 = all([_value(token, table) is None for token in _REQUEST_PSEUDOS])  #118 (line in Coconut source)
        if not _coconut_tail_operand_0:  #119 (line in Coconut source)
            return _coconut_tail_operand_0  #119 (line in Coconut source)
        _coconut_tail_operand_0 = all(map(_is_valid_field, fields))  #119 (line in Coconut source)
        if not _coconut_tail_operand_0:  #120 (line in Coconut source)
            return _coconut_tail_operand_0  #120 (line in Coconut source)
        return _coconut_tail_call_of(_has_valid_length)(fields)  #120 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValidResponse)  #111 (line in Coconut source)


def isValidTrailer(headers: TokenHeaderTable) -> bool:  #124 (line in Coconut source)
    fields, _ = headers  #125 (line in Coconut source)
    return all([not token.isPseudo for token, _ in fields]) and all(  #126 (line in Coconut source)
        map(_is_valid_field, fields))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValidTrailer)  #124 (line in Coconut source)


def decodeHeaders(  #131 (line in Coconut source)
    decoder: DynamicTable,  #132 (line in Coconut source)
    streamId: StreamId,  #133 (line in Coconut source)
    block: bytes,  #134 (line in Coconut source)
    isValid: _coconut.typing.Callable[[TokenHeaderTable], bool],  #135 (line in Coconut source)
    reason: bytes  #136 (line in Coconut source)
    ) -> TokenHeaderTable:  #137 (line in Coconut source)
    """The fields of a block, or a StreamErrorIsSent or ConnectionErrorIsSent."""  #138 (line in Coconut source)
    try:  #139 (line in Coconut source)
        table = unIO(decodeTokenHeader(decoder, block))  #140 (line in Coconut source)
    except TooLargeHeader as err:  #141 (line in Coconut source)
        raise StreamErrorIsSent(  #142 (line in Coconut source)
            ProtocolError, streamId, b"header list too large"  #143 (line in Coconut source)
            ) from err  #144 (line in Coconut source)
    except IllegalHeaderName as err:  #145 (line in Coconut source)
        raise StreamErrorIsSent(ProtocolError, streamId, reason) from err  #146 (line in Coconut source)
    except DecodeError as err:  #147 (line in Coconut source)
        raise ConnectionErrorIsSent(  #148 (line in Coconut source)
            CompressionError, streamId, repr(err).encode()  #149 (line in Coconut source)
            ) from err  #150 (line in Coconut source)
    if not isValid(table):  #151 (line in Coconut source)
        raise StreamErrorIsSent(ProtocolError, streamId, reason)  #152 (line in Coconut source)
    return table  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHeaders)  #131 (line in Coconut source)


def discardHeaders(decoder: DynamicTable, streamId: StreamId, block: bytes) -> None:  #156 (line in Coconut source)
    """Reads a block only for what it adds to the decoder's table."""  #157 (line in Coconut source)
    try:  #158 (line in Coconut source)
        decodeHeaders(decoder, streamId, block, const(True), b"illegal header")  #159 (line in Coconut source)
    except StreamErrorIsSent:  #160 (line in Coconut source)
        pass  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discardHeaders)  #156 (line in Coconut source)


_STRATEGY = EncodeStrategy(Linear(), False)  #164 (line in Coconut source)


def encodeHeaders(  #167 (line in Coconut source)
    encoder: DynamicTable,  #168 (line in Coconut source)
    maxFrame: int,  #169 (line in Coconut source)
    streamId: StreamId,  #170 (line in Coconut source)
    fields: TokenHeaderList,  #171 (line in Coconut source)
    isLast: bool,  #172 (line in Coconut source)
    promised: Maybe[StreamId]  #173 (line in Coconut source)
    ) -> bytes:  #174 (line in Coconut source)
    """A block in as many frames as it takes: HEADERS, or PUSH_PROMISE, and CONTINUATION."""  #175 (line in Coconut source)
    block, _ = unIO(encodeTokenHeader(2**30, _STRATEGY, True, encoder, fields))  #176 (line in Coconut source)
    room = maxFrame - (4 if (isinstance)(promised, Just) else 0)  #177 (line in Coconut source)
    rest = [block[i:i + maxFrame] for i in range(room, len(block), maxFrame)]  #178 (line in Coconut source)
    return b"".join([  #179 (line in Coconut source)
        encodeFrame(  #180 (line in Coconut source)
            EncodeInfo((0 if rest else 4) | (1 if isLast else 0), streamId, nothing),  #181 (line in Coconut source)
            _first_frame(promised, block[:room])), *[  #182 (line in Coconut source)
            encodeFrame(  #185 (line in Coconut source)
                EncodeInfo(4 if i == len(rest) else 0, streamId, nothing),  #186 (line in Coconut source)
                ContinuationFrame(piece))  #187 (line in Coconut source)
            for i, piece in enumerate(rest, 1)]])  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeHeaders)  #167 (line in Coconut source)


_no_priority: Maybe[Priority] = Nothing()  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)


if TYPE_CHECKING:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    def _first_frame(promised: Maybe[StreamId], fragment: bytes) -> _coconut.typing.Union[HeadersFrame, PushPromiseFrame]:  #197 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #197 (line in Coconut source)
            if _coconut.isinstance(promised, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(promised, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #197 (line in Coconut source)
                pass  #197 (line in Coconut source)
            else:  #197 (line in Coconut source)
                _coconut.match_must_be_total(promised)  #197 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #200 (line in Coconut source)
        if _coconut.isinstance(promised, Just):  #199 (line in Coconut source)
            _coconut_case_promised_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(promised))[0]  #199 (line in Coconut source)
            return PushPromiseFrame(_coconut_case_promised_0, fragment)  #199 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #200 (line in Coconut source)
        if _coconut.is_instance(promised, _coconut_case_instance_0):  #200 (line in Coconut source)
            return HeadersFrame(_no_priority, fragment)  #200 (line in Coconut source)

        raise _coconut.NotImplementedError  #197 (line in Coconut source)
else:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    @_coconut_match_params('1 promised, fragment', {"promised": 'Maybe[StreamId]', "fragment": 'bytes', "return": '_coconut.typing.Union[HeadersFrame, PushPromiseFrame]'})  #197 (line in Coconut source)
    def _first_frame(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #197 (line in Coconut source)
        if not _coconut_match_check_1:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("fragment" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #199 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fragment")  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #199 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    _coconut_match_set_name_fragment = _coconut_match_temp_6  #199 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #199 (line in Coconut source)
                        _coconut_match_set_name_promised = _coconut_match_temp_7[0]  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_1 = True  #199 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #199 (line in Coconut source)
                        _coconut_match_check_1 = None  #199 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Just, 'Just', 1, ())  #199 (line in Coconut source)
            if _coconut_match_check_1:  #199 (line in Coconut source)
                promised = _coconut_match_set_name_promised  #199 (line in Coconut source)
                fragment = _coconut_match_set_name_fragment  #199 (line in Coconut source)

                return _coconut_tail_call_of(PushPromiseFrame)(promised, fragment)  #199 (line in Coconut source)

        if not _coconut_match_check_1:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("fragment" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #200 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fragment")  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #200 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                    _coconut_match_set_name_fragment = _coconut_match_temp_9  #200 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #200 (line in Coconut source)
                            _coconut_match_check_1 = True  #200 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #200 (line in Coconut source)
                        _coconut_match_check_1 = None  #200 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Nothing, 'Nothing', 0, ())  #200 (line in Coconut source)
            if _coconut_match_check_1:  #200 (line in Coconut source)
                fragment = _coconut_match_set_name_fragment  #200 (line in Coconut source)

                return _coconut_tail_call_of(HeadersFrame)(_no_priority, fragment)  #200 (line in Coconut source)


        if not _coconut_match_check_1:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _first_frame', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #197 (line in Coconut source)
