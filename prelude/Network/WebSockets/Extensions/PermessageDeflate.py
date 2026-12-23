#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa755fb95

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Network/WebSockets/Extensions/PermessageDeflate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.WebSockets.Extensions.PermessageDeflate: compressing messages with zlib.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
import zlib as _zlib  #6 (line in Coconut source)

from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.foldable import mapM  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Monad import foldM  #12 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #13 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import PermessageDeflate  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import SizeLimit  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import atMostSizeLimit  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import defaultPermessageDeflate  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Network.WebSockets.Extensions import Extension  #20 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.Description import ExtensionDescription  #21 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.Description import ExtensionDescriptions  #21 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.Description import ExtensionParam  #21 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.Description import encodeExtensionDescriptions  #21 (line in Coconut source)
from prelude.Network.WebSockets.Types import Binary  #27 (line in Coconut source)
from prelude.Network.WebSockets.Types import CloseRequest  #27 (line in Coconut source)
from prelude.Network.WebSockets.Types import Data  #27 (line in Coconut source)
from prelude.Network.WebSockets.Types import DataMessage  #27 (line in Coconut source)
from prelude.Network.WebSockets.Types import Message  #27 (line in Coconut source)
from prelude.Network.WebSockets.Types import ParseException  #27 (line in Coconut source)
from prelude.Network.WebSockets.Types import Text  #27 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def _to_header(deflate: PermessageDeflate) -> bytes:  #38 (line in Coconut source)
    """The header that says what the server chose."""  #39 (line in Coconut source)
    return _coconut_tail_call_of(encodeExtensionDescriptions)([ExtensionDescription(b"permessage-deflate", [  #40 (line in Coconut source)
        *([(b"server_no_context_takeover", nothing),] if deflate.serverNoContextTakeover else []),  #41 (line in Coconut source)
        *([(b"client_no_context_takeover", nothing),] if deflate.clientNoContextTakeover else []),  #42 (line in Coconut source)
        *_bits(b"server_max_window_bits", deflate.serverMaxWindowBits),  #43 (line in Coconut source)
        *_bits(b"client_max_window_bits", deflate.clientMaxWindowBits)]),])  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_header)  #38 (line in Coconut source)


def _bits(name: bytes, bits: int) -> T.List[ExtensionParam]:  #48 (line in Coconut source)
    return [(name, Just(b"%d" % bits)),] if bits != 15 else []  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bits)  #48 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def negotiateDeflate(  #52 (line in Coconut source)
    limit: SizeLimit, ours: Maybe[PermessageDeflate], offers: ExtensionDescriptions  #53 (line in Coconut source)
    ) -> Either[str, Extension]:  #54 (line in Coconut source)
    """
    negotiateDeflate :: SizeLimit -> Maybe PermessageDeflate -> ExtensionDescriptions -> Either String Extension
    -- given what this side wants (or Nothing not to compress), and what the client offers
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(_extension, limit), _choose(ours, offers))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negotiateDeflate)  #52 (line in Coconut source)


if TYPE_CHECKING:  #62 (line in Coconut source)
    _Chosen = _coconut.TypeAliasType("_Chosen", '(_coconut.typing.Tuple[T.List[bytes], Maybe[PermessageDeflate]])')  # type: _coconut.typing.TypeAlias  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    _Chosen = _coconut_type_alias('_Chosen', '(_coconut.typing.Tuple[T.List[bytes], Maybe[PermessageDeflate]])', _coconut.globals())  #62 (line in Coconut source)



if TYPE_CHECKING:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def _choose(ours: Maybe[PermessageDeflate], offers: ExtensionDescriptions) -> Either[str, _Chosen]:  #65 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut_case_item_0 = offers  #67 (line in Coconut source)
        if _coconut.isinstance(ours, Just) and _coconut.bool():  #67 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #67 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #67 (line in Coconut source)
            _coconut_case_ours_0 = _coconut.fields_of(Just)(ours)[0]  #67 (line in Coconut source)
            offer = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_0)[1:]  #67 (line in Coconut source)
            if offer.extName == b"x-webkit-deflate-frame":  #68 (line in Coconut source)
                return Right(([b"x-webkit-deflate-frame",], Just(_coconut_case_ours_0)))  #69 (line in Coconut source)
            if offer.extName == b"permessage-deflate":  #70 (line in Coconut source)
# (foldM's result is a placeholder if there are no parameters)
                chosen = (asTypeOf)(foldM(_with_param, _coconut_case_ours_0, offer.extParams), Right(_coconut_case_ours_0))  #72 (line in Coconut source)
                return fmap(lambda deflate: ([_to_header(deflate),], Just(deflate)), chosen)  #73 (line in Coconut source)
            return _choose(Just(_coconut_case_ours_0), rest)  #74 (line in Coconut source)
        return Right(([], nothing))  #75 (line in Coconut source)


else:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    @_coconut_match_params('2 ours, offers', {"ours": 'Maybe[PermessageDeflate]', "offers": 'ExtensionDescriptions', "return": 'Either[str, _Chosen]'})  #66 (line in Coconut source)
    def _choose(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #65 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #65 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #65 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #65 (line in Coconut source)
        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if _coconut_match_args_len == 2:  #67 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable)):  #67 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #67 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.list(_coconut_match_args[1])  #67 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_0, Just)) and (_coconut.len(_coconut_match_temp_1) >= 1):  #67 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
                        _coconut_match_set_name_offer = _coconut_match_temp_1[0]  #67 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #67 (line in Coconut source)
                            _coconut_match_set_name_ours = _coconut_match_temp_2[0]  #67 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_1[1:]  #67 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_3  #67 (line in Coconut source)
                            if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                ours = _coconut_match_set_name_ours  #67 (line in Coconut source)
                offer = _coconut_match_set_name_offer  #67 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #67 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #67 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _choose:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #67 (line in Coconut source)

                if offer.extName == b"x-webkit-deflate-frame":  #68 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(([b"x-webkit-deflate-frame",], Just(ours)))  #69 (line in Coconut source)
                if offer.extName == b"permessage-deflate":  #70 (line in Coconut source)

                    chosen = (asTypeOf)(foldM(_with_param, ours, offer.extParams), Right(ours))  #72 (line in Coconut source)
                    return _coconut_tail_call_of(fmap)(lambda deflate: ([_to_header(deflate),], Just(deflate)), chosen)  #73 (line in Coconut source)
                return _coconut_tail_call_of(_choose)(Just(ours), rest)  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if _coconut_match_args_len == 2:  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)

                return _coconut_tail_call_of(Right)(([], nothing))  #75 (line in Coconut source)



        if _coconut_match_check_0 is False:  #65 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _choose:', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)




if TYPE_CHECKING:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def _with_param(deflate: PermessageDeflate, param: ExtensionParam) -> Either[str, PermessageDeflate]:  #78 (line in Coconut source)

        _coconut_case_item_1 = param  #80 (line in Coconut source)
        if _coconut.bool():  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #80 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #80 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
            return Right(deflate._replace(serverNoContextTakeover=True))  #80 (line in Coconut source)
        _coconut_case_item_3 = param  #81 (line in Coconut source)
        if _coconut.bool():  #81 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #81 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #81 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)
            return Right(deflate._replace(clientNoContextTakeover=True))  #81 (line in Coconut source)
        _coconut_case_item_5 = param  #82 (line in Coconut source)
        if _coconut.bool():  #82 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #82 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #82 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #82 (line in Coconut source)
            _coconut_case_bits_0 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #82 (line in Coconut source)
            return fmap(lambda n: deflate._replace(serverMaxWindowBits=n), _parse_window(_coconut_case_bits_0))  #83 (line in Coconut source)
        _coconut_case_item_7 = param  #84 (line in Coconut source)
        if _coconut.bool():  #84 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #84 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #84 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #84 (line in Coconut source)
            _coconut_case_bits_1 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #84 (line in Coconut source)
            return fmap(lambda n: deflate._replace(clientMaxWindowBits=n), _parse_window(_coconut_case_bits_1))  #85 (line in Coconut source)
        return Right(deflate)  #86 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('2 deflate, param', {"deflate": 'PermessageDeflate', "param": 'ExtensionParam', "return": 'Either[str, PermessageDeflate]'})  #79 (line in Coconut source)
    def _with_param(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        if not _coconut_match_check_1:  #80 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("deflate" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                _coconut_match_set_name_deflate = _coconut_match_args[0]  #80 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #80 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2) and (_coconut_match_temp_4[0] == b"server_no_context_takeover"):  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_1 = True  #80 (line in Coconut source)
            if _coconut_match_check_1:  #80 (line in Coconut source)
                deflate = _coconut_match_set_name_deflate  #80 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #80 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _with_param:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)

                return _coconut_tail_call_of(Right)(deflate._replace(serverNoContextTakeover=True))  #80 (line in Coconut source)

        if not _coconut_match_check_1:  #81 (line in Coconut source)
            if not TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 2 else -1  #81 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #81 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("deflate" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                    _coconut_match_set_name_deflate = _coconut_match_args[0]  #81 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #81 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2) and (_coconut_match_temp_5[0] == b"client_no_context_takeover"):  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_1 = True  #81 (line in Coconut source)
                if _coconut_match_check_1:  #81 (line in Coconut source)
                    deflate = _coconut_match_set_name_deflate  #81 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #81 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _with_param:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #81 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(deflate._replace(clientNoContextTakeover=True))  #81 (line in Coconut source)

        if not _coconut_match_check_1:  #82 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #82 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("deflate" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                    _coconut_match_set_name_deflate = _coconut_match_args[0]  #82 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #82 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2) and (_coconut_match_temp_6[0] == b"server_max_window_bits"):  #82 (line in Coconut source)
                        _coconut_match_set_name_bits = _coconut_match_temp_6[1]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_1 = True  #82 (line in Coconut source)
                if _coconut_match_check_1:  #82 (line in Coconut source)
                    deflate = _coconut_match_set_name_deflate  #82 (line in Coconut source)
                    bits = _coconut_match_set_name_bits  #82 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #82 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _with_param:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #82 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(lambda n: deflate._replace(serverMaxWindowBits=n), _parse_window(bits))  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #84 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("deflate" not in _coconut_match_kwargs):  #84 (line in Coconut source)
                    _coconut_match_set_name_deflate = _coconut_match_args[0]  #84 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #84 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2) and (_coconut_match_temp_7[0] == b"client_max_window_bits"):  #84 (line in Coconut source)
                        _coconut_match_set_name_bits = _coconut_match_temp_7[1]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_1 = True  #84 (line in Coconut source)
                if _coconut_match_check_1:  #84 (line in Coconut source)
                    deflate = _coconut_match_set_name_deflate  #84 (line in Coconut source)
                    bits = _coconut_match_set_name_bits  #84 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #84 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _with_param:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(lambda n: deflate._replace(clientMaxWindowBits=n), _parse_window(bits))  #85 (line in Coconut source)

        if not _coconut_match_check_1:  #86 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("deflate" not in _coconut_match_kwargs):  #86 (line in Coconut source)
                _coconut_match_set_name_deflate = _coconut_match_args[0]  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_1 = True  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                deflate = _coconut_match_set_name_deflate  #86 (line in Coconut source)

                return _coconut_tail_call_of(Right)(deflate)  #86 (line in Coconut source)



        if _coconut_match_check_1 is False:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_param:', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)




if TYPE_CHECKING:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def _parse_window(bits: Maybe[bytes]) -> Either[str, int]:  #89 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #91 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #91 (line in Coconut source)
        if _coconut.is_instance(bits, _coconut_case_instance_0):  #91 (line in Coconut source)
            return Right(15)  #91 (line in Coconut source)
        if _coconut.isinstance(bits, Just):  #92 (line in Coconut source)
            _coconut_case_bits_2 = _coconut.fields_of(Just)(bits)[0]  #92 (line in Coconut source)
            if not _coconut_case_bits_2.isdigit():  #93 (line in Coconut source)
                return Left(f"Can't parse window: {_coconut_case_bits_2!r}")  #94 (line in Coconut source)
            return Right(int(_coconut_case_bits_2)) if 8 <= int(_coconut_case_bits_2) <= 15 else Left(f"Window out of bounds: {int(_coconut_case_bits_2)}")  #95 (line in Coconut source)


        raise _coconut.NotImplementedError  #89 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(bits: Maybe[bytes]) -> None:  #89 (line in Coconut source)
        if _coconut.isinstance(bits, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(bits, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #89 (line in Coconut source)
            pass  #89 (line in Coconut source)
        else:  #89 (line in Coconut source)
            _coconut.match_must_be_total(bits)  #89 (line in Coconut source)

else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('1 bits', {"bits": 'Maybe[bytes]', "return": 'Either[str, int]'})  #90 (line in Coconut source)
    def _parse_window(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
        if not _coconut_match_check_2:  #91 (line in Coconut source)
            if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing):  #91 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_2 = True  #91 (line in Coconut source)
            if _coconut_match_check_2:  #91 (line in Coconut source)

                return _coconut_tail_call_of(Right)(15)  #91 (line in Coconut source)

        if not _coconut_match_check_2:  #92 (line in Coconut source)
            if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Just):  #92 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Just, 'Just', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_bits = _coconut_match_temp_11[0]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_2 = True  #92 (line in Coconut source)
            if _coconut_match_check_2:  #92 (line in Coconut source)
                bits = _coconut_match_set_name_bits  #92 (line in Coconut source)

                if not bits.isdigit():  #93 (line in Coconut source)
                    return _coconut_tail_call_of(Left)(f"Can't parse window: {bits!r}")  #94 (line in Coconut source)
                if 8 <= int(bits) <= 15:  #95 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(int(bits))  #95 (line in Coconut source)
                return _coconut_tail_call_of(Left)(f"Window out of bounds: {int(bits)}")  #95 (line in Coconut source)



        if _coconut_match_check_2 is False:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_window:', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)




if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def _extension(limit: SizeLimit, chosen: _Chosen) -> Extension:  #98 (line in Coconut source)

        if _coconut.isinstance(chosen, _coconut.abc.Sequence) and not _coconut.isinstance(chosen, (_coconut.str, _coconut.bytes)) and _coconut.len(chosen) == 2:  #100 (line in Coconut source)
            headers = chosen[0]  # pyright: ignore[reportGeneralTypeIssues]  #100 (line in Coconut source)
            deflate = chosen[1]  # pyright: ignore[reportGeneralTypeIssues]  #100 (line in Coconut source)
            return Extension(  #100 (line in Coconut source)
                [(mk(b"Sec-WebSocket-Extensions"), header) for header in headers],  #101 (line in Coconut source)
                lambda read: fmap(lambda inflate: (bind)(read, _coconut_partial(mapM, inflate)), makeMessageInflater(limit, deflate)),  #102 (line in Coconut source)
                lambda write: fmap(lambda compress: (lambda messages: (bind)(mapM(compress, messages), write)), makeMessageDeflater(deflate)))  #103 (line in Coconut source)


        raise _coconut.NotImplementedError  #98 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(limit: SizeLimit, chosen: _Chosen) -> None:  #98 (line in Coconut source)
        if _coconut.isinstance(chosen, _coconut.tuple) and _coconut.len(chosen) == 2:  #98 (line in Coconut source)
            pass  #98 (line in Coconut source)
        else:  #98 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(chosen, chosen if not _coconut.isinstance(chosen, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #98 (line in Coconut source)

else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('2 limit, chosen', {"limit": 'SizeLimit', "chosen": '_Chosen', "return": 'Extension'})  #99 (line in Coconut source)
    def _extension(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if not _coconut_match_check_3:  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("limit" not in _coconut_match_kwargs):  #100 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #100 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2):  #100 (line in Coconut source)
                    _coconut_match_set_name_headers = _coconut_match_temp_12[0]  #100 (line in Coconut source)
                    _coconut_match_set_name_deflate = _coconut_match_temp_12[1]  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_3 = True  #100 (line in Coconut source)
            if _coconut_match_check_3:  #100 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #100 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #100 (line in Coconut source)
                deflate = _coconut_match_set_name_deflate  #100 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #100 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _extension:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)

                return _coconut_tail_call_of(Extension)(  #100 (line in Coconut source)
                    [(mk(b"Sec-WebSocket-Extensions"), header) for header in headers],  #101 (line in Coconut source)
                    lambda read: fmap(lambda inflate: (bind)(read, _coconut_partial(mapM, inflate)), makeMessageInflater(limit, deflate)),  #102 (line in Coconut source)
                    lambda write: fmap(lambda compress: (lambda messages: (bind)(mapM(compress, messages), write)), makeMessageDeflater(deflate)))  #103 (line in Coconut source)



        if _coconut_match_check_3 is False:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _extension:', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)




def _window(bits: int) -> int:  #107 (line in Coconut source)
    """The size of a window, as zlib takes it for data without a header, whose smallest size doesn't work."""  #108 (line in Coconut source)
    return -max(9, min(15, bits))  #109 (line in Coconut source)


# what flushing ends with, which isn't sent
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_window)  #107 (line in Coconut source)


_TAIL = b"\0\0\xff\xff"  #113 (line in Coconut source)


if TYPE_CHECKING:  #116 (line in Coconut source)
    def _reject(message: Message) -> Message:  #116 (line in Coconut source)
        """Raises an exception for a message that uses an extension, if there aren't any."""  #116 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Data, 'Data', 4)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        if _coconut.isinstance(message, Data):  #119 (line in Coconut source)
            rsv1 = _coconut.fields_of(Data)(message)[1]  #119 (line in Coconut source)
            rsv2 = _coconut.fields_of(Data)(message)[2]  #119 (line in Coconut source)
            rsv3 = _coconut.fields_of(Data)(message)[3]  #119 (line in Coconut source)
            if rsv1 or rsv2 or rsv3:  #119 (line in Coconut source)
                raise CloseRequest(1002, b"Protocol Error")  #120 (line in Coconut source)
        return message  #121 (line in Coconut source)


else:  #116 (line in Coconut source)
    @_coconut_match_params('0 message', {"message": 'Message', "return": 'Message'})  #116 (line in Coconut source)
    def _reject(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        """Raises an exception for a message that uses an extension, if there aren't any."""  #116 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        if not _coconut_match_check_4:  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Data):  #119 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Data, 'Data', 4)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_rsv1 = _coconut_match_temp_14[1]  #119 (line in Coconut source)
                        _coconut_match_set_name_rsv2 = _coconut_match_temp_14[2]  #119 (line in Coconut source)
                        _coconut_match_set_name_rsv3 = _coconut_match_temp_14[3]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_4 = True  #119 (line in Coconut source)
            if _coconut_match_check_4:  #119 (line in Coconut source)
                rsv1 = _coconut_match_set_name_rsv1  #119 (line in Coconut source)
                rsv2 = _coconut_match_set_name_rsv2  #119 (line in Coconut source)
                rsv3 = _coconut_match_set_name_rsv3  #119 (line in Coconut source)
                if rsv1 or rsv2 or rsv3:  #119 (line in Coconut source)

                    raise CloseRequest(1002, b"Protocol Error")  #120 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut_match_check_4 = False  #119 (line in Coconut source)

        if not _coconut_match_check_4:  #121 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("message" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("message")  #121 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_15  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_4 = True  #121 (line in Coconut source)
            if _coconut_match_check_4:  #121 (line in Coconut source)
                message = _coconut_match_set_name_message  #121 (line in Coconut source)

                return message  #121 (line in Coconut source)



        if _coconut_match_check_4 is False:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reject:', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)




if TYPE_CHECKING:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def _with_payload(message: DataMessage, payload: bytes) -> DataMessage:  #124 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Text, 'Text', 2)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Binary, 'Binary', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        if _coconut.isinstance(message, Text):  #126 (line in Coconut source)
            return Text(payload, nothing)  #126 (line in Coconut source)
        if _coconut.isinstance(message, Binary):  #127 (line in Coconut source)
            return Binary(payload)  #127 (line in Coconut source)


        raise _coconut.NotImplementedError  #124 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(message: DataMessage, payload: bytes) -> None:  #124 (line in Coconut source)
        if _coconut.isinstance(message, _coconut.unhandled_data_type(Text, 2)[0] or Text) or _coconut.isinstance(message, _coconut.unhandled_data_type(Binary, 1)[0] or Binary):  #124 (line in Coconut source)
            pass  #124 (line in Coconut source)
        else:  #124 (line in Coconut source)
            _coconut.match_must_be_total(message)  #124 (line in Coconut source)

else:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    @_coconut_match_params('1 message, payload', {"message": 'DataMessage', "payload": 'bytes', "return": 'DataMessage'})  #125 (line in Coconut source)
    def _with_payload(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #124 (line in Coconut source)
        if not _coconut_match_check_5:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("payload" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("payload")  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Text):  #126 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Text, 'Text', 2)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                    _coconut_match_set_name_payload = _coconut_match_temp_17  #126 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_5 = True  #126 (line in Coconut source)
            if _coconut_match_check_5:  #126 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #126 (line in Coconut source)

                return _coconut_tail_call_of(Text)(payload, nothing)  #126 (line in Coconut source)

        if not _coconut_match_check_5:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("payload" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #127 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("payload")  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Binary):  #127 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Binary, 'Binary', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                    _coconut_match_set_name_payload = _coconut_match_temp_20  #127 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_5 = True  #127 (line in Coconut source)
            if _coconut_match_check_5:  #127 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #127 (line in Coconut source)

                return _coconut_tail_call_of(Binary)(payload)  #127 (line in Coconut source)



        if _coconut_match_check_5 is False:  #124 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_payload:', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def _keeping(start: _coconut.typing.Callable[[], _coconut_typevar_A_0], takeover: bool) -> IO[IO[_coconut_typevar_A_0]]:  #130 (line in Coconut source)
    """What gives the state to go on with for each message: the same one, or a new one."""  #131 (line in Coconut source)
    if takeover:  #132 (line in Coconut source)
        return _coconut_tail_call_of((bind))(IO(start), (lambda state: IO.__pure__(IO(lambda: state))))  #132 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(IO(start))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keeping)  #130 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def makeMessageDeflater(deflate: Maybe[PermessageDeflate]) -> IO[_coconut.typing.Callable[[Message], IO[Message]]]:  #135 (line in Coconut source)
        """
    makeMessageDeflater :: Maybe PermessageDeflate -> IO (Message -> IO Message)
    -- compresses messages, each in terms of the ones before it
    """  #135 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #141 (line in Coconut source)
        if _coconut.is_instance(deflate, _coconut_case_instance_1):  #141 (line in Coconut source)
            return IO.__pure__(lambda message: IO(lambda: _reject(message)))  #141 (line in Coconut source)
        if _coconut.isinstance(deflate, Just):  #142 (line in Coconut source)
            _coconut_case_deflate_0 = _coconut.fields_of(Just)(deflate)[0]  #142 (line in Coconut source)
            _coconut_where_start_0 = lambda: _zlib.compressobj(  #147 (line in Coconut source)
                _coconut_case_deflate_0.pdCompressionLevel, _zlib.DEFLATED, _window(_coconut_case_deflate_0.serverMaxWindowBits))  #148 (line in Coconut source)


            return fmap(  #143 (line in Coconut source)
                lambda compressor: (lambda message: (bind)(compressor, (lambda state: IO(lambda: _deflated(state, message))))),  #144 (line in Coconut source)
                _keeping(_coconut_where_start_0, not _coconut_case_deflate_0.serverNoContextTakeover))  #145 (line in Coconut source)

        raise _coconut.NotImplementedError  #135 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(deflate: Maybe[PermessageDeflate]) -> None:  #135 (line in Coconut source)
        if _coconut.isinstance(deflate, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(deflate, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #135 (line in Coconut source)
            pass  #135 (line in Coconut source)
        else:  #135 (line in Coconut source)
            _coconut.match_must_be_total(deflate)  #135 (line in Coconut source)

else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('1 deflate', {"deflate": 'Maybe[PermessageDeflate]', "return": 'IO[_coconut.typing.Callable[[Message], IO[Message]]]'})  #139 (line in Coconut source)
    def makeMessageDeflater(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        """
    makeMessageDeflater :: Maybe PermessageDeflate -> IO (Message -> IO Message)
    -- compresses messages, each in terms of the ones before it
    """  #135 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        if not _coconut_match_check_6:  #141 (line in Coconut source)
            if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Nothing):  #141 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_6 = True  #141 (line in Coconut source)
            if _coconut_match_check_6:  #141 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(lambda message: IO(lambda: _reject(message)))  #141 (line in Coconut source)

        if not _coconut_match_check_6:  #142 (line in Coconut source)
            if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Just):  #142 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #142 (line in Coconut source)
                        _coconut_match_set_name_deflate = _coconut_match_temp_25[0]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_6 = True  #142 (line in Coconut source)
            if _coconut_match_check_6:  #142 (line in Coconut source)
                deflate = _coconut_match_set_name_deflate  #142 (line in Coconut source)

                _coconut_where_start_0 = lambda: _zlib.compressobj(  #147 (line in Coconut source)
                    deflate.pdCompressionLevel, _zlib.DEFLATED, _window(deflate.serverMaxWindowBits))  #148 (line in Coconut source)


                return _coconut_tail_call_of(fmap)(  #143 (line in Coconut source)
                    lambda compressor: (lambda message: (bind)(compressor, (lambda state: IO(lambda: _deflated(state, message))))),  #144 (line in Coconut source)
                    _keeping(_coconut_where_start_0, not deflate.serverNoContextTakeover))  #145 (line in Coconut source)


        if _coconut_match_check_6 is False:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def makeMessageDeflater:', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)




if TYPE_CHECKING:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def _deflated(state: T.Any, message: Message) -> Message:  #152 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Data, 'Data', 4)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        if _coconut.isinstance(message, Data) and _coconut.bool():  #154 (line in Coconut source)
            _coconut_case_item_9 = _coconut.fields_of(Data)(message)[1]  #154 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.bool) and _coconut_case_item_9 is False  #154 (line in Coconut source)
            _coconut_case_item_10 = _coconut.fields_of(Data)(message)[2]  #154 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.bool) and _coconut_case_item_10 is False  #154 (line in Coconut source)
            _coconut_case_item_11 = _coconut.fields_of(Data)(message)[3]  #154 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.bool) and _coconut_case_item_11 is False  #154 (line in Coconut source)
            _coconut_case_message_0 = _coconut.fields_of(Data)(message)[0]  #154 (line in Coconut source)
            _coconut_where_squeezed_0 = state.compress(_coconut_case_message_0.payload) + state.flush(_zlib.Z_SYNC_FLUSH)  #156 (line in Coconut source)
            return Data(_with_payload(_coconut_case_message_0, _coconut_where_squeezed_0.removesuffix(_TAIL)), True, False, False)  #155 (line in Coconut source)

        return message  #157 (line in Coconut source)


else:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_match_params('0 state, message', {"state": 'T.Any', "message": 'Message', "return": 'Message'})  #153 (line in Coconut source)
    def _deflated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        if not _coconut_match_check_7:  #154 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #154 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Data):  #154 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Data, 'Data', 4)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_27[1] is False) and (_coconut_match_temp_27[2] is False) and (_coconut_match_temp_27[3] is False):  #154 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_27[0]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_7 = True  #154 (line in Coconut source)
            if _coconut_match_check_7:  #154 (line in Coconut source)
                state = _coconut_match_set_name_state  #154 (line in Coconut source)
                message = _coconut_match_set_name_message  #154 (line in Coconut source)

                _coconut_where_squeezed_0 = state.compress(message.payload) + state.flush(_zlib.Z_SYNC_FLUSH)  #156 (line in Coconut source)
                return _coconut_tail_call_of(Data)(_with_payload(message, _coconut_where_squeezed_0.removesuffix(_TAIL)), True, False, False)  #155 (line in Coconut source)


        if not _coconut_match_check_7:  #157 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("message" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("message")  #157 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_28  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_7 = True  #157 (line in Coconut source)
            if _coconut_match_check_7:  #157 (line in Coconut source)
                message = _coconut_match_set_name_message  #157 (line in Coconut source)

                return message  #157 (line in Coconut source)



        if _coconut_match_check_7 is False:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _deflated:', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)




if TYPE_CHECKING:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def makeMessageInflater(limit: SizeLimit, deflate: Maybe[PermessageDeflate]) -> IO[_coconut.typing.Callable[[Message], IO[Message]]]:  #160 (line in Coconut source)
        """
    makeMessageInflater :: SizeLimit -> Maybe PermessageDeflate -> IO (Message -> IO Message)
    -- the inverse, which stops at a message that's too large when it's decompressed
    """  #160 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #166 (line in Coconut source)
        if _coconut.is_instance(deflate, _coconut_case_instance_2):  #166 (line in Coconut source)
            return IO.__pure__(lambda message: IO(lambda: _reject(message)))  #166 (line in Coconut source)
        if _coconut.isinstance(deflate, Just):  #167 (line in Coconut source)
            _coconut_case_deflate_1 = _coconut.fields_of(Just)(deflate)[0]  #167 (line in Coconut source)
            return fmap(  #168 (line in Coconut source)
                lambda decompressor: (lambda message: (bind)(decompressor, (lambda state: IO(lambda: _inflated(limit, state, message))))),  #169 (line in Coconut source)
                _keeping(  #170 (line in Coconut source)
                    lambda: _zlib.decompressobj(_window(_coconut_case_deflate_1.clientMaxWindowBits)), not _coconut_case_deflate_1.clientNoContextTakeover))  #171 (line in Coconut source)


        raise _coconut.NotImplementedError  #160 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(limit: SizeLimit, deflate: Maybe[PermessageDeflate]) -> None:  #160 (line in Coconut source)
        if _coconut.isinstance(deflate, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(deflate, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #160 (line in Coconut source)
            pass  #160 (line in Coconut source)
        else:  #160 (line in Coconut source)
            _coconut.match_must_be_total(deflate)  #160 (line in Coconut source)

else:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    @_coconut_match_params('2 limit, deflate', {"limit": 'SizeLimit', "deflate": 'Maybe[PermessageDeflate]', "return": 'IO[_coconut.typing.Callable[[Message], IO[Message]]]'})  #164 (line in Coconut source)
    def makeMessageInflater(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)
        """
    makeMessageInflater :: SizeLimit -> Maybe PermessageDeflate -> IO (Message -> IO Message)
    -- the inverse, which stops at a message that's too large when it's decompressed
    """  #160 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
        if not _coconut_match_check_8:  #166 (line in Coconut source)
            if _coconut_match_args_len == 2:  #166 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Nothing):  #166 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_8 = True  #166 (line in Coconut source)
            if _coconut_match_check_8:  #166 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(lambda message: IO(lambda: _reject(message)))  #166 (line in Coconut source)

        if not _coconut_match_check_8:  #167 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("limit" not in _coconut_match_kwargs):  #167 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_args[0]  #167 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Just):  #167 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #167 (line in Coconut source)
                        _coconut_match_set_name_deflate = _coconut_match_temp_32[0]  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_8 = True  #167 (line in Coconut source)
            if _coconut_match_check_8:  #167 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #167 (line in Coconut source)
                deflate = _coconut_match_set_name_deflate  #167 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(  #168 (line in Coconut source)
                    lambda decompressor: (lambda message: (bind)(decompressor, (lambda state: IO(lambda: _inflated(limit, state, message))))),  #169 (line in Coconut source)
                    _keeping(  #170 (line in Coconut source)
                        lambda: _zlib.decompressobj(_window(deflate.clientMaxWindowBits)), not deflate.clientNoContextTakeover))  #171 (line in Coconut source)



        if _coconut_match_check_8 is False:  #160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def makeMessageInflater:', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)




if TYPE_CHECKING:  #176 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    def _inflated(limit: SizeLimit, state: T.Any, message: Message) -> Message:  #176 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, Data, 'Data', 4)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        if _coconut.isinstance(message, Data) and _coconut.bool():  #178 (line in Coconut source)
            _coconut_case_item_12 = _coconut.fields_of(Data)(message)[1]  #178 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.bool) and _coconut_case_item_12 is True  #178 (line in Coconut source)
            _coconut_case_message_1 = _coconut.fields_of(Data)(message)[0]  #178 (line in Coconut source)
            rsv2 = _coconut.fields_of(Data)(message)[2]  #178 (line in Coconut source)
            rsv3 = _coconut.fields_of(Data)(message)[3]  #178 (line in Coconut source)
            return Data(_with_payload(_coconut_case_message_1, _inflate(limit, state, _coconut_case_message_1.payload + _TAIL)), False, rsv2, rsv3)  #179 (line in Coconut source)
        return message  #180 (line in Coconut source)


else:  #176 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    @_coconut_match_params('0 limit, state, message', {"limit": 'SizeLimit', "state": 'T.Any', "message": 'Message', "return": 'Message'})  #177 (line in Coconut source)
    def _inflated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #176 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
        if not _coconut_match_check_9:  #178 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("limit" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_args[0]  #178 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #178 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Data):  #178 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Data, 'Data', 4)  # type: _coconut_matched_fields  #178 (line in Coconut source)
                    if (_coconut_match_temp_34 is not None) and (_coconut_match_temp_34[1] is True):  #178 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_34[0]  #178 (line in Coconut source)
                        _coconut_match_set_name_rsv2 = _coconut_match_temp_34[2]  #178 (line in Coconut source)
                        _coconut_match_set_name_rsv3 = _coconut_match_temp_34[3]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_9 = True  #178 (line in Coconut source)
            if _coconut_match_check_9:  #178 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #178 (line in Coconut source)
                state = _coconut_match_set_name_state  #178 (line in Coconut source)
                message = _coconut_match_set_name_message  #178 (line in Coconut source)
                rsv2 = _coconut_match_set_name_rsv2  #178 (line in Coconut source)
                rsv3 = _coconut_match_set_name_rsv3  #178 (line in Coconut source)

                return _coconut_tail_call_of(Data)(_with_payload(message, _inflate(limit, state, message.payload + _TAIL)), False, rsv2, rsv3)  #179 (line in Coconut source)

        if not _coconut_match_check_9:  #180 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("message" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("message")  #180 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_35  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_9 = True  #180 (line in Coconut source)
            if _coconut_match_check_9:  #180 (line in Coconut source)
                message = _coconut_match_set_name_message  #180 (line in Coconut source)

                return message  #180 (line in Coconut source)



        if _coconut_match_check_9 is False:  #176 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inflated:', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)




def _inflate(limit: SizeLimit, state: T.Any, data: bytes) -> bytes:  #183 (line in Coconut source)
    def step(at: _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, int])]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, int])]])]:  #184 (line in Coconut source)
        if at is None:  #185 (line in Coconut source)
            return None  #186 (line in Coconut source)
        left, before = at  #187 (line in Coconut source)
        piece = state.decompress(left, 65536)  #188 (line in Coconut source)
        size = before + len(piece)  #189 (line in Coconut source)
        if not atMostSizeLimit(size, limit):  #190 (line in Coconut source)
            raise ParseException(f"Message of size {size} exceeded limit")  #191 (line in Coconut source)
# (there can be more to come even when there's none of the input left)
        return (piece, (state.unconsumed_tail, size) if piece else None)  #193 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "bytes": lambda: bytes, "int": lambda: int})  #184 (line in Coconut source)


    try:  #195 (line in Coconut source)
        return b"".join(unfold(step, (data, 0)))  #196 (line in Coconut source)
    except _zlib.error as err:  #197 (line in Coconut source)
        raise CloseRequest(1002, str(err).encode()) from None  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inflate)  #183 (line in Coconut source)


__all__ = [  #201 (line in Coconut source)
    "PermessageDeflate",  #202 (line in Coconut source)
    "defaultPermessageDeflate",  #203 (line in Coconut source)
    "negotiateDeflate",  #204 (line in Coconut source)
    "makeMessageDeflater",  #205 (line in Coconut source)
    "makeMessageInflater"]  #206 (line in Coconut source)
