#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xee3fefe5

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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
from prelude.Network.WebSockets.Connection.Options import PermessageDeflate  #14 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import SizeLimit  #14 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import atMostSizeLimit  #14 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import defaultPermessageDeflate  #14 (line in Coconut source)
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
    return _coconut_tail_call_of(encodeExtensionDescriptions)([ExtensionDescription(b"permessage-deflate", [*(  #40 (line in Coconut source)
            [(b"server_no_context_takeover", nothing),]  #42 (line in Coconut source)
            if deflate.serverNoContextTakeover  #43 (line in Coconut source)
            else []), *(  #44 (line in Coconut source)
            [(b"client_no_context_takeover", nothing),]  #47 (line in Coconut source)
            if deflate.clientNoContextTakeover  #48 (line in Coconut source)
            else []),  #49 (line in Coconut source)
        *_bits(b"server_max_window_bits", deflate.serverMaxWindowBits),  #51 (line in Coconut source)
        *_bits(b"client_max_window_bits", deflate.clientMaxWindowBits)]),])  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_header)  #38 (line in Coconut source)


def _bits(name: bytes, bits: int) -> T.List[ExtensionParam]:  #56 (line in Coconut source)
    return [(name, Just(b"%d" % bits)),] if bits != 15 else []  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bits)  #56 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def negotiateDeflate(  #60 (line in Coconut source)
    limit: SizeLimit,  #61 (line in Coconut source)
    ours: Maybe[PermessageDeflate],  #62 (line in Coconut source)
    offers: ExtensionDescriptions  #63 (line in Coconut source)
    ) -> Either[str, Extension]:  #64 (line in Coconut source)
    """
    negotiateDeflate :: SizeLimit -> Maybe PermessageDeflate -> ExtensionDescriptions -> Either String Extension
    -- given what this side wants (or Nothing not to compress), and what the client offers
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(_extension, limit), _choose(ours, offers))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negotiateDeflate)  #60 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    _Chosen = _coconut.TypeAliasType("_Chosen", '(_coconut.typing.Tuple[T.List[bytes], Maybe[PermessageDeflate]])')  # type: _coconut.typing.TypeAlias  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    _Chosen = _coconut_type_alias('_Chosen', '(_coconut.typing.Tuple[T.List[bytes], Maybe[PermessageDeflate]])', _coconut.globals())  #72 (line in Coconut source)



if TYPE_CHECKING:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def _choose(ours: Maybe[PermessageDeflate], offers: ExtensionDescriptions) -> Either[str, _Chosen]:  #75 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((offers,)))  #80 (line in Coconut source)
        _coconut_case_item_0 = offers  #80 (line in Coconut source)
        if _coconut.isinstance(ours, Just) and _coconut.bool():  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #80 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #80 (line in Coconut source)
            _coconut_case_ours_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(ours))[0]  #80 (line in Coconut source)
            offer = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_0)[1:]  #80 (line in Coconut source)
            if offer.extName == b"x-webkit-deflate-frame":  #81 (line in Coconut source)
                return Right(([b"x-webkit-deflate-frame",], Just(_coconut_case_ours_0)))  #82 (line in Coconut source)
            if offer.extName == b"permessage-deflate":  #83 (line in Coconut source)
                # (foldM's result is a placeholder if there are no parameters)
                chosen = (asTypeOf)(foldM(_with_param, _coconut_case_ours_0, offer.extParams), Right(_coconut_case_ours_0))  #85 (line in Coconut source)
                return fmap(lambda deflate: ([_to_header(deflate),], Just(deflate)), chosen)  #86 (line in Coconut source)
            return _choose(Just(_coconut_case_ours_0), rest)  #87 (line in Coconut source)
        return Right(([], nothing))  #88 (line in Coconut source)


else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_match_params('2 ours, offers', {"ours": 'Maybe[PermessageDeflate]', "offers": 'ExtensionDescriptions', "return": 'Either[str, _Chosen]'})  #75 (line in Coconut source)
    def _choose(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if _coconut_match_args_len == 2:  #80 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #80 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #80 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.list(_coconut_match_args[1]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #80 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.len(_coconut_match_temp_1) >= 1):  #80 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                        _coconut_match_set_name_offer = _coconut_match_temp_1[0]  #80 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #80 (line in Coconut source)
                            _coconut_match_set_name_ours = _coconut_match_temp_2[0]  #80 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_1[1:]  #80 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_3  #80 (line in Coconut source)
                            if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                _coconut_match_check_0 = True  #80 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #80 (line in Coconut source)
                            _coconut_match_check_0 = None  #80 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                ours = _coconut_match_set_name_ours  #80 (line in Coconut source)
                offer = _coconut_match_set_name_offer  #80 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #80 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #80 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Just(ours), [offer, *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)

                if offer.extName == b"x-webkit-deflate-frame":  #81 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(([b"x-webkit-deflate-frame",], Just(ours)))  #82 (line in Coconut source)
                if offer.extName == b"permessage-deflate":  #83 (line in Coconut source)

                    chosen = (asTypeOf)(foldM(_with_param, ours, offer.extParams), Right(ours))  #85 (line in Coconut source)
                    return _coconut_tail_call_of(fmap)(lambda deflate: ([_to_header(deflate),], Just(deflate)), chosen)  #86 (line in Coconut source)
                return _coconut_tail_call_of(_choose)(Just(ours), rest)  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 2:  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)

                return _coconut_tail_call_of(Right)(([], nothing))  #88 (line in Coconut source)



        if not _coconut_match_check_0:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _choose', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #75 (line in Coconut source)




if TYPE_CHECKING:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def _with_param(deflate: PermessageDeflate, param: ExtensionParam) -> Either[str, PermessageDeflate]:  #91 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((param,)))  #96 (line in Coconut source)
        _coconut_case_item_1 = param  #96 (line in Coconut source)
        if _coconut.bool():  #96 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #96 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #96 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #96 (line in Coconut source)
            return Right(  #96 (line in Coconut source)
                deflate._replace(serverNoContextTakeover=True))  #97 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((param,)))  #99 (line in Coconut source)
        _coconut_case_item_3 = param  #99 (line in Coconut source)
        if _coconut.bool():  #99 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #99 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #99 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #99 (line in Coconut source)
            return Right(  #99 (line in Coconut source)
                deflate._replace(clientNoContextTakeover=True))  #100 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((param,)))  #102 (line in Coconut source)
        _coconut_case_item_5 = param  #102 (line in Coconut source)
        if _coconut.bool():  #102 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #102 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #102 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #102 (line in Coconut source)
            _coconut_case_bits_0 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #102 (line in Coconut source)
            return fmap(lambda n: deflate._replace(serverMaxWindowBits=n), _parse_window(_coconut_case_bits_0))  #103 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((param,)))  #104 (line in Coconut source)
        _coconut_case_item_7 = param  #104 (line in Coconut source)
        if _coconut.bool():  #104 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #104 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #104 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            _coconut_case_bits_1 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            return fmap(lambda n: deflate._replace(clientMaxWindowBits=n), _parse_window(_coconut_case_bits_1))  #105 (line in Coconut source)
        return Right(deflate)  #106 (line in Coconut source)


else:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    @_coconut_match_params('2 deflate, param', {"deflate": 'PermessageDeflate', "param": 'ExtensionParam', "return": 'Either[str, PermessageDeflate]'})  #91 (line in Coconut source)
    def _with_param(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #91 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
        if not _coconut_match_check_1:  #96 (line in Coconut source)
            if not TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #96 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #96 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("deflate" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                    _coconut_match_set_name_deflate = _coconut_match_args[0]  #96 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #96 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2) and (_coconut_match_temp_4[0] == b"server_no_context_takeover"):  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_1 = True  #96 (line in Coconut source)
                if _coconut_match_check_1:  #96 (line in Coconut source)
                    deflate = _coconut_match_set_name_deflate  #96 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #96 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(deflate, (b"server_no_context_takeover", _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(  #96 (line in Coconut source)
                        deflate._replace(serverNoContextTakeover=True))  #97 (line in Coconut source)

        if not _coconut_match_check_1:  #99 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #99 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("deflate" not in _coconut_match_kwargs):  #99 (line in Coconut source)
                    _coconut_match_set_name_deflate = _coconut_match_args[0]  #99 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #99 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2) and (_coconut_match_temp_5[0] == b"client_no_context_takeover"):  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_1 = True  #99 (line in Coconut source)
                if _coconut_match_check_1:  #99 (line in Coconut source)
                    deflate = _coconut_match_set_name_deflate  #99 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #99 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(deflate, (b"client_no_context_takeover", _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(  #99 (line in Coconut source)
                        deflate._replace(clientNoContextTakeover=True))  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #102 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #102 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("deflate" not in _coconut_match_kwargs):  #102 (line in Coconut source)
                    _coconut_match_set_name_deflate = _coconut_match_args[0]  #102 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #102 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2) and (_coconut_match_temp_6[0] == b"server_max_window_bits"):  #102 (line in Coconut source)
                        _coconut_match_set_name_bits = _coconut_match_temp_6[1]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_1 = True  #102 (line in Coconut source)
                if _coconut_match_check_1:  #102 (line in Coconut source)
                    deflate = _coconut_match_set_name_deflate  #102 (line in Coconut source)
                    bits = _coconut_match_set_name_bits  #102 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #102 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(deflate, (b"server_max_window_bits", bits))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #102 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(lambda n: deflate._replace(serverMaxWindowBits=n), _parse_window(bits))  #103 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #104 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("deflate" not in _coconut_match_kwargs):  #104 (line in Coconut source)
                    _coconut_match_set_name_deflate = _coconut_match_args[0]  #104 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #104 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2) and (_coconut_match_temp_7[0] == b"client_max_window_bits"):  #104 (line in Coconut source)
                        _coconut_match_set_name_bits = _coconut_match_temp_7[1]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_1 = True  #104 (line in Coconut source)
                if _coconut_match_check_1:  #104 (line in Coconut source)
                    deflate = _coconut_match_set_name_deflate  #104 (line in Coconut source)
                    bits = _coconut_match_set_name_bits  #104 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #104 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(deflate, (b"client_max_window_bits", bits))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(lambda n: deflate._replace(clientMaxWindowBits=n), _parse_window(bits))  #105 (line in Coconut source)

        if not _coconut_match_check_1:  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("deflate" not in _coconut_match_kwargs):  #106 (line in Coconut source)
                _coconut_match_set_name_deflate = _coconut_match_args[0]  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_1 = True  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)
                deflate = _coconut_match_set_name_deflate  #106 (line in Coconut source)

                return _coconut_tail_call_of(Right)(deflate)  #106 (line in Coconut source)



        if _coconut_match_check_1 is False:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_param', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)




if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def _parse_window(bits: Maybe[bytes]) -> Either[str, int]:  #109 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #109 (line in Coconut source)
            if _coconut.isinstance(bits, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(bits, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #109 (line in Coconut source)
                pass  #109 (line in Coconut source)
            else:  #109 (line in Coconut source)
                _coconut.match_must_be_total(bits)  #109 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #111 (line in Coconut source)
        if _coconut.is_instance(bits, _coconut_case_instance_0):  #111 (line in Coconut source)
            return Right(15)  #111 (line in Coconut source)
        if _coconut.isinstance(bits, Just):  #112 (line in Coconut source)
            _coconut_case_bits_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(bits))[0]  #112 (line in Coconut source)
            if not _coconut_case_bits_2.isdigit():  #113 (line in Coconut source)
                return Left(f"Can't parse window: {_coconut_case_bits_2!r}")  #114 (line in Coconut source)
            return (  #115 (line in Coconut source)
                Right(int(_coconut_case_bits_2))  #116 (line in Coconut source)
                if 8 <= int(_coconut_case_bits_2) <= 15  #117 (line in Coconut source)
                else Left(f"Window out of bounds: {int(_coconut_case_bits_2)}"))  #118 (line in Coconut source)


        raise _coconut.NotImplementedError  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_match_params('1 bits', {"bits": 'Maybe[bytes]', "return": 'Either[str, int]'})  #109 (line in Coconut source)
    def _parse_window(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        if not _coconut_match_check_2:  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #111 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_2 = True  #111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #111 (line in Coconut source)
                        _coconut_match_check_2 = None  #111 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Nothing, 'Nothing', 0, ())  #111 (line in Coconut source)
            if _coconut_match_check_2:  #111 (line in Coconut source)

                return _coconut_tail_call_of(Right)(15)  #111 (line in Coconut source)

        if not _coconut_match_check_2:  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #112 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Just, 'Just', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_bits = _coconut_match_temp_11[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_2 = True  #112 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #112 (line in Coconut source)
                        _coconut_match_check_2 = None  #112 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, Just, 'Just', 1, ())  #112 (line in Coconut source)
            if _coconut_match_check_2:  #112 (line in Coconut source)
                bits = _coconut_match_set_name_bits  #112 (line in Coconut source)

                if not bits.isdigit():  #113 (line in Coconut source)
                    return _coconut_tail_call_of(Left)(f"Can't parse window: {bits!r}")  #114 (line in Coconut source)
                if 8 <= int(bits) <= 15:  #117 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(int(bits))  #116 (line in Coconut source)
                return _coconut_tail_call_of(Left)(f"Window out of bounds: {int(bits)}")  #118 (line in Coconut source)



        if not _coconut_match_check_2:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_window', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #109 (line in Coconut source)




if TYPE_CHECKING:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def _extension(limit: SizeLimit, chosen: _Chosen) -> Extension:  #122 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #122 (line in Coconut source)
            if _coconut.isinstance(chosen, _coconut.tuple) and _coconut.len(chosen) == 2:  #122 (line in Coconut source)
                pass  #122 (line in Coconut source)
            else:  #122 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(chosen, chosen if not _coconut.isinstance(chosen, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #122 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((chosen,)))  #124 (line in Coconut source)
        if _coconut.isinstance(chosen, _coconut.abc.Sequence) and not _coconut.isinstance(chosen, (_coconut.str, _coconut.bytes)) and _coconut.len(chosen) == 2:  #124 (line in Coconut source)
            headers = chosen[0]  # pyright: ignore[reportGeneralTypeIssues]  #124 (line in Coconut source)
            deflate = chosen[1]  # pyright: ignore[reportGeneralTypeIssues]  #124 (line in Coconut source)
            return Extension(  #124 (line in Coconut source)
                [(mk(b"Sec-WebSocket-Extensions"), header) for header in headers],  #125 (line in Coconut source)
                lambda read: fmap(  #126 (line in Coconut source)
                    lambda inflate: (bind)(read, _coconut_partial(mapM, inflate)), makeMessageInflater(limit, deflate)),  #127 (line in Coconut source)
                lambda write: fmap(  #129 (line in Coconut source)
                    lambda compress: (lambda messages: (bind)(mapM(compress, messages), write)),  #130 (line in Coconut source)
                    makeMessageDeflater(deflate)))  #131 (line in Coconut source)


        raise _coconut.NotImplementedError  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    @_coconut_match_params('2 limit, chosen', {"limit": 'SizeLimit', "chosen": '_Chosen', "return": 'Extension'})  #122 (line in Coconut source)
    def _extension(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        if not _coconut_match_check_3:  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("limit" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #124 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2):  #124 (line in Coconut source)
                    _coconut_match_set_name_headers = _coconut_match_temp_12[0]  #124 (line in Coconut source)
                    _coconut_match_set_name_deflate = _coconut_match_temp_12[1]  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_3 = True  #124 (line in Coconut source)
            if _coconut_match_check_3:  #124 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #124 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #124 (line in Coconut source)
                deflate = _coconut_match_set_name_deflate  #124 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #124 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(limit, (headers, deflate))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)

                return _coconut_tail_call_of(Extension)(  #124 (line in Coconut source)
                    [(mk(b"Sec-WebSocket-Extensions"), header) for header in headers],  #125 (line in Coconut source)
                    lambda read: fmap(  #126 (line in Coconut source)
                        lambda inflate: (bind)(read, _coconut_partial(mapM, inflate)), makeMessageInflater(limit, deflate)),  #127 (line in Coconut source)
                    lambda write: fmap(  #129 (line in Coconut source)
                        lambda compress: (lambda messages: (bind)(mapM(compress, messages), write)),  #130 (line in Coconut source)
                        makeMessageDeflater(deflate)))  #131 (line in Coconut source)



        if _coconut_match_check_3 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _extension', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)




def _window(bits: int) -> int:  #136 (line in Coconut source)
    """The size of a window, as zlib takes it for data without a header, whose smallest size doesn't work."""  #137 (line in Coconut source)
    return -max(9, min(15, bits))  #138 (line in Coconut source)


# what flushing ends with, which isn't sent
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_window)  #136 (line in Coconut source)


_TAIL = b"\0\0\xff\xff"  #142 (line in Coconut source)


if TYPE_CHECKING:  #145 (line in Coconut source)
    def _reject(message: Message) -> Message:  #145 (line in Coconut source)
        """Raises an exception for a message that uses an extension, if there aren't any."""  #145 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Data, 'Data', 4)  # type: _coconut_matched_fields  #148 (line in Coconut source)
        if _coconut.isinstance(message, Data):  #148 (line in Coconut source)
            rsv1 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[1]  #148 (line in Coconut source)
            rsv2 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[2]  #148 (line in Coconut source)
            rsv3 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[3]  #148 (line in Coconut source)
            if rsv1 or rsv2 or rsv3:  #148 (line in Coconut source)
                raise CloseRequest(1002, b"Protocol Error")  #149 (line in Coconut source)
        return message  #150 (line in Coconut source)


else:  #145 (line in Coconut source)
    @_coconut_match_params('0 message', {"message": 'Message', "return": 'Message'})  #145 (line in Coconut source)
    def _reject(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)
        """Raises an exception for a message that uses an extension, if there aren't any."""  #145 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #145 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
        if not _coconut_match_check_4:  #148 (line in Coconut source)
            if _coconut_match_args_len == 1:  #148 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Data if TYPE_CHECKING or _coconut_type(Data) is _coconut_type else _coconut_checkable(Data)):  #148 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Data, 'Data', 4)  # type: _coconut_matched_fields  #148 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #148 (line in Coconut source)
                        _coconut_match_set_name_rsv1 = _coconut_match_temp_14[1]  #148 (line in Coconut source)
                        _coconut_match_set_name_rsv2 = _coconut_match_temp_14[2]  #148 (line in Coconut source)
                        _coconut_match_set_name_rsv3 = _coconut_match_temp_14[3]  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_4 = True  #148 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #148 (line in Coconut source)
                        _coconut_match_check_4 = None  #148 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_13, Data, 'Data', 4, ())  #148 (line in Coconut source)
            if _coconut_match_check_4:  #148 (line in Coconut source)
                rsv1 = _coconut_match_set_name_rsv1  #148 (line in Coconut source)
                rsv2 = _coconut_match_set_name_rsv2  #148 (line in Coconut source)
                rsv3 = _coconut_match_set_name_rsv3  #148 (line in Coconut source)
                if rsv1 or rsv2 or rsv3:  #148 (line in Coconut source)

                    raise CloseRequest(1002, b"Protocol Error")  #149 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut_match_check_4 = False  #148 (line in Coconut source)

        if not _coconut_match_check_4:  #150 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("message" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("message")  #150 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_15  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_4 = True  #150 (line in Coconut source)
            if _coconut_match_check_4:  #150 (line in Coconut source)
                message = _coconut_match_set_name_message  #150 (line in Coconut source)

                return message  #150 (line in Coconut source)



        if not _coconut_match_check_4:  #145 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reject', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #145 (line in Coconut source)




if TYPE_CHECKING:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def _with_payload(message: DataMessage, payload: bytes) -> DataMessage:  #153 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #153 (line in Coconut source)
            if _coconut.isinstance(message, _coconut.unhandled_data_type(Text, 2)[0] or Text) or _coconut.isinstance(message, _coconut.unhandled_data_type(Binary, 1)[0] or Binary):  #153 (line in Coconut source)
                pass  #153 (line in Coconut source)
            else:  #153 (line in Coconut source)
                _coconut.match_must_be_total(message)  #153 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Text, 'Text', 2)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Binary, 'Binary', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        if _coconut.isinstance(message, Text):  #155 (line in Coconut source)
            return Text(payload, nothing)  #155 (line in Coconut source)
        if _coconut.isinstance(message, Binary):  #156 (line in Coconut source)
            return Binary(payload)  #156 (line in Coconut source)


        raise _coconut.NotImplementedError  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    @_coconut_match_params('1 message, payload', {"message": 'DataMessage', "payload": 'bytes', "return": 'DataMessage'})  #153 (line in Coconut source)
    def _with_payload(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #153 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #153 (line in Coconut source)
        if not _coconut_match_check_5:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("payload" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #155 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("payload")  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Text if TYPE_CHECKING or _coconut_type(Text) is _coconut_type else _coconut_checkable(Text)):  #155 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Text, 'Text', 2)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                    _coconut_match_set_name_payload = _coconut_match_temp_17  #155 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_5 = True  #155 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #155 (line in Coconut source)
                        _coconut_match_check_5 = None  #155 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_16, Text, 'Text', 2, ())  #155 (line in Coconut source)
            if _coconut_match_check_5:  #155 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #155 (line in Coconut source)

                return _coconut_tail_call_of(Text)(payload, nothing)  #155 (line in Coconut source)

        if not _coconut_match_check_5:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("payload" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #156 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("payload")  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Binary if TYPE_CHECKING or _coconut_type(Binary) is _coconut_type else _coconut_checkable(Binary)):  #156 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Binary, 'Binary', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                    _coconut_match_set_name_payload = _coconut_match_temp_20  #156 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_5 = True  #156 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #156 (line in Coconut source)
                        _coconut_match_check_5 = None  #156 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_19, Binary, 'Binary', 1, ())  #156 (line in Coconut source)
            if _coconut_match_check_5:  #156 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #156 (line in Coconut source)

                return _coconut_tail_call_of(Binary)(payload)  #156 (line in Coconut source)



        if not _coconut_match_check_5:  #153 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_payload', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_3)  #153 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def _keeping(start: _coconut.typing.Callable[[], _coconut_typevar_A_0], takeover: bool) -> IO[IO[_coconut_typevar_A_0]]:  #159 (line in Coconut source)
    """What gives the state to go on with for each message: the same one, or a new one."""  #160 (line in Coconut source)
    if takeover:  #163 (line in Coconut source)
        return _coconut_tail_call_of((bind))(IO(start), (lambda state: IO.__pure__(IO(lambda: state))))  #162 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(IO(start))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keeping)  #159 (line in Coconut source)


if TYPE_CHECKING:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    def makeMessageDeflater(deflate: Maybe[PermessageDeflate]) -> IO[_coconut.typing.Callable[[Message], IO[Message]]]:  #168 (line in Coconut source)
        """
    makeMessageDeflater :: Maybe PermessageDeflate -> IO (Message -> IO Message)
    -- compresses messages, each in terms of the ones before it
    """  #168 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #168 (line in Coconut source)
            if _coconut.isinstance(deflate, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(deflate, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #168 (line in Coconut source)
                pass  #168 (line in Coconut source)
            else:  #168 (line in Coconut source)
                _coconut.match_must_be_total(deflate)  #168 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #174 (line in Coconut source)
        if _coconut.is_instance(deflate, _coconut_case_instance_1):  #174 (line in Coconut source)
            return IO.__pure__(lambda message: IO(lambda: _reject(message)))  #174 (line in Coconut source)
        if _coconut.isinstance(deflate, Just):  #175 (line in Coconut source)
            _coconut_case_deflate_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(deflate))[0]  #175 (line in Coconut source)
            _coconut_where_start_0 = lambda: _zlib.compressobj(  #184 (line in Coconut source)
                _coconut_case_deflate_0.pdCompressionLevel,  #185 (line in Coconut source)
                _zlib.DEFLATED,  #186 (line in Coconut source)
                _window(_coconut_case_deflate_0.serverMaxWindowBits))  #187 (line in Coconut source)


            return fmap(  #176 (line in Coconut source)
                lambda compressor:  #177 (line in Coconut source)
                    (lambda message: (bind)(compressor,  #178 (line in Coconut source)
                        (lambda state: IO(lambda: _deflated(state, message))))),  #179 (line in Coconut source)
                _keeping(_coconut_where_start_0, not _coconut_case_deflate_0.serverNoContextTakeover))  #182 (line in Coconut source)

        raise _coconut.NotImplementedError  #168 (line in Coconut source)
else:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    @_coconut_match_params('1 deflate', {"deflate": 'Maybe[PermessageDeflate]', "return": 'IO[_coconut.typing.Callable[[Message], IO[Message]]]'})  #168 (line in Coconut source)
    def makeMessageDeflater(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)
        """
    makeMessageDeflater :: Maybe PermessageDeflate -> IO (Message -> IO Message)
    -- compresses messages, each in terms of the ones before it
    """  #168 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #168 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
        if not _coconut_match_check_6:  #174 (line in Coconut source)
            if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #174 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_6 = True  #174 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #174 (line in Coconut source)
                        _coconut_match_check_6 = None  #174 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_22, Nothing, 'Nothing', 0, ())  #174 (line in Coconut source)
            if _coconut_match_check_6:  #174 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(lambda message: IO(lambda: _reject(message)))  #174 (line in Coconut source)

        if not _coconut_match_check_6:  #175 (line in Coconut source)
            if _coconut_match_args_len == 1:  #175 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #175 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #175 (line in Coconut source)
                        _coconut_match_set_name_deflate = _coconut_match_temp_25[0]  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_6 = True  #175 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #175 (line in Coconut source)
                        _coconut_match_check_6 = None  #175 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_24, Just, 'Just', 1, ())  #175 (line in Coconut source)
            if _coconut_match_check_6:  #175 (line in Coconut source)
                deflate = _coconut_match_set_name_deflate  #175 (line in Coconut source)

                _coconut_where_start_0 = lambda: _zlib.compressobj(  #184 (line in Coconut source)
                    deflate.pdCompressionLevel,  #185 (line in Coconut source)
                    _zlib.DEFLATED,  #186 (line in Coconut source)
                    _window(deflate.serverMaxWindowBits))  #187 (line in Coconut source)


                return _coconut_tail_call_of(fmap)(  #176 (line in Coconut source)
                    lambda compressor:  #177 (line in Coconut source)
                        (lambda message: (bind)(compressor,  #178 (line in Coconut source)
                            (lambda state: IO(lambda: _deflated(state, message))))),  #179 (line in Coconut source)
                    _keeping(_coconut_where_start_0, not deflate.serverNoContextTakeover))  #182 (line in Coconut source)


        if not _coconut_match_check_6:  #168 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def makeMessageDeflater', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_4)  #168 (line in Coconut source)




if TYPE_CHECKING:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def _deflated(state: T.Any, message: Message) -> Message:  #191 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Data, 'Data', 4)  # type: _coconut_matched_fields  #193 (line in Coconut source)
        if _coconut.isinstance(message, Data) and _coconut.bool():  #193 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[1]  #193 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.bool) and _coconut_case_item_9 is False  #193 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[2]  #193 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.bool) and _coconut_case_item_10 is False  #193 (line in Coconut source)
            _coconut_case_item_11 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[3]  #193 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.bool) and _coconut_case_item_11 is False  #193 (line in Coconut source)
            _coconut_case_message_0 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[0]  #193 (line in Coconut source)
            _coconut_where_squeezed_0 = state.compress(_coconut_case_message_0.payload) + state.flush(_zlib.Z_SYNC_FLUSH)  #197 (line in Coconut source)
            return Data(  #194 (line in Coconut source)
                _with_payload(_coconut_case_message_0, _coconut_where_squeezed_0.removesuffix(_TAIL)), True, False, False)  #195 (line in Coconut source)

        return message  #198 (line in Coconut source)


else:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    @_coconut_match_params('0 state, message', {"state": 'T.Any', "message": 'Message', "return": 'Message'})  #191 (line in Coconut source)
    def _deflated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #191 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #191 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
        if not _coconut_match_check_7:  #193 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #193 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #193 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Data if TYPE_CHECKING or _coconut_type(Data) is _coconut_type else _coconut_checkable(Data)):  #193 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Data, 'Data', 4)  # type: _coconut_matched_fields  #193 (line in Coconut source)
                    if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_27[1] is False) and (_coconut_match_temp_27[2] is False) and (_coconut_match_temp_27[3] is False):  #193 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_27[0]  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_7 = True  #193 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #193 (line in Coconut source)
                        _coconut_match_check_7 = None  #193 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_26, Data, 'Data', 4, ())  #193 (line in Coconut source)
            if _coconut_match_check_7:  #193 (line in Coconut source)
                state = _coconut_match_set_name_state  #193 (line in Coconut source)
                message = _coconut_match_set_name_message  #193 (line in Coconut source)

                _coconut_where_squeezed_0 = state.compress(message.payload) + state.flush(_zlib.Z_SYNC_FLUSH)  #197 (line in Coconut source)
                return _coconut_tail_call_of(Data)(  #194 (line in Coconut source)
                    _with_payload(message, _coconut_where_squeezed_0.removesuffix(_TAIL)), True, False, False)  #195 (line in Coconut source)


        if not _coconut_match_check_7:  #198 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("message" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("message")  #198 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_28  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_7 = True  #198 (line in Coconut source)
            if _coconut_match_check_7:  #198 (line in Coconut source)
                message = _coconut_match_set_name_message  #198 (line in Coconut source)

                return message  #198 (line in Coconut source)



        if not _coconut_match_check_7:  #191 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _deflated', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_5)  #191 (line in Coconut source)




if TYPE_CHECKING:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def makeMessageInflater(limit: SizeLimit, deflate: Maybe[PermessageDeflate]) -> IO[_coconut.typing.Callable[[Message], IO[Message]]]:  #201 (line in Coconut source)
        """
    makeMessageInflater :: SizeLimit -> Maybe PermessageDeflate -> IO (Message -> IO Message)
    -- the inverse, which stops at a message that's too large when it's decompressed
    """  #201 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #201 (line in Coconut source)
            if _coconut.isinstance(deflate, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(deflate, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #201 (line in Coconut source)
                pass  #201 (line in Coconut source)
            else:  #201 (line in Coconut source)
                _coconut.match_must_be_total(deflate)  #201 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #210 (line in Coconut source)
        if _coconut.is_instance(deflate, _coconut_case_instance_2):  #210 (line in Coconut source)
            return IO.__pure__(lambda message: IO(lambda: _reject(message)))  #210 (line in Coconut source)
        if _coconut.isinstance(deflate, Just):  #211 (line in Coconut source)
            _coconut_case_deflate_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(deflate))[0]  #211 (line in Coconut source)
            return fmap(  #212 (line in Coconut source)
                lambda decompressor:  #213 (line in Coconut source)
                    (lambda message: (bind)(decompressor,  #214 (line in Coconut source)
                        (lambda state: IO(lambda: _inflated(limit, state, message))))),  #215 (line in Coconut source)
                _keeping(  #218 (line in Coconut source)
                    lambda: _zlib.decompressobj(_window(_coconut_case_deflate_1.clientMaxWindowBits)),  #219 (line in Coconut source)
                    not _coconut_case_deflate_1.clientNoContextTakeover))  #220 (line in Coconut source)


        raise _coconut.NotImplementedError  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    @_coconut_match_params('2 limit, deflate', {"limit": 'SizeLimit', "deflate": 'Maybe[PermessageDeflate]', "return": 'IO[_coconut.typing.Callable[[Message], IO[Message]]]'})  #201 (line in Coconut source)
    def makeMessageInflater(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)
        """
    makeMessageInflater :: SizeLimit -> Maybe PermessageDeflate -> IO (Message -> IO Message)
    -- the inverse, which stops at a message that's too large when it's decompressed
    """  #201 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        if not _coconut_match_check_8:  #210 (line in Coconut source)
            if _coconut_match_args_len == 2:  #210 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #210 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_8 = True  #210 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #210 (line in Coconut source)
                        _coconut_match_check_8 = None  #210 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_29, Nothing, 'Nothing', 0, ())  #210 (line in Coconut source)
            if _coconut_match_check_8:  #210 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(lambda message: IO(lambda: _reject(message)))  #210 (line in Coconut source)

        if not _coconut_match_check_8:  #211 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("limit" not in _coconut_match_kwargs):  #211 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_args[0]  #211 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #211 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_deflate = _coconut_match_temp_32[0]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_8 = True  #211 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #211 (line in Coconut source)
                        _coconut_match_check_8 = None  #211 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_31, Just, 'Just', 1, ())  #211 (line in Coconut source)
            if _coconut_match_check_8:  #211 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #211 (line in Coconut source)
                deflate = _coconut_match_set_name_deflate  #211 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(  #212 (line in Coconut source)
                    lambda decompressor:  #213 (line in Coconut source)
                        (lambda message: (bind)(decompressor,  #214 (line in Coconut source)
                            (lambda state: IO(lambda: _inflated(limit, state, message))))),  #215 (line in Coconut source)
                    _keeping(  #218 (line in Coconut source)
                        lambda: _zlib.decompressobj(_window(deflate.clientMaxWindowBits)),  #219 (line in Coconut source)
                        not deflate.clientNoContextTakeover))  #220 (line in Coconut source)



        if not _coconut_match_check_8:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def makeMessageInflater', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_6)  #201 (line in Coconut source)




if TYPE_CHECKING:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def _inflated(limit: SizeLimit, state: T.Any, message: Message) -> Message:  #225 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, Data, 'Data', 4)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        if _coconut.isinstance(message, Data) and _coconut.bool():  #227 (line in Coconut source)
            _coconut_case_item_12 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[1]  #227 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.bool) and _coconut_case_item_12 is True  #227 (line in Coconut source)
            _coconut_case_message_1 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[0]  #227 (line in Coconut source)
            rsv2 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[2]  #227 (line in Coconut source)
            rsv3 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[3]  #227 (line in Coconut source)
            return Data(  #228 (line in Coconut source)
                _with_payload(_coconut_case_message_1, _inflate(limit, state, _coconut_case_message_1.payload + _TAIL)),  #229 (line in Coconut source)
                False,  #230 (line in Coconut source)
                rsv2,  #231 (line in Coconut source)
                rsv3)  #232 (line in Coconut source)
        return message  #234 (line in Coconut source)


else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('0 limit, state, message', {"limit": 'SizeLimit', "state": 'T.Any', "message": 'Message', "return": 'Message'})  #225 (line in Coconut source)
    def _inflated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        if not _coconut_match_check_9:  #227 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("limit" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs):  #227 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_args[0]  #227 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #227 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Data if TYPE_CHECKING or _coconut_type(Data) is _coconut_type else _coconut_checkable(Data)):  #227 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Data, 'Data', 4)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                    if (_coconut_match_temp_34 is not None) and (_coconut_match_temp_34[1] is True):  #227 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_34[0]  #227 (line in Coconut source)
                        _coconut_match_set_name_rsv2 = _coconut_match_temp_34[2]  #227 (line in Coconut source)
                        _coconut_match_set_name_rsv3 = _coconut_match_temp_34[3]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_9 = True  #227 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #227 (line in Coconut source)
                        _coconut_match_check_9 = None  #227 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_33, Data, 'Data', 4, ())  #227 (line in Coconut source)
            if _coconut_match_check_9:  #227 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #227 (line in Coconut source)
                state = _coconut_match_set_name_state  #227 (line in Coconut source)
                message = _coconut_match_set_name_message  #227 (line in Coconut source)
                rsv2 = _coconut_match_set_name_rsv2  #227 (line in Coconut source)
                rsv3 = _coconut_match_set_name_rsv3  #227 (line in Coconut source)

                return _coconut_tail_call_of(Data)(  #228 (line in Coconut source)
                    _with_payload(message, _inflate(limit, state, message.payload + _TAIL)),  #229 (line in Coconut source)
                    False,  #230 (line in Coconut source)
                    rsv2,  #231 (line in Coconut source)
                    rsv3)  #232 (line in Coconut source)

        if not _coconut_match_check_9:  #234 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("message" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("message")  #234 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_35  #234 (line in Coconut source)
                if not _coconut_match_kwargs:  #234 (line in Coconut source)
                    _coconut_match_check_9 = True  #234 (line in Coconut source)
            if _coconut_match_check_9:  #234 (line in Coconut source)
                message = _coconut_match_set_name_message  #234 (line in Coconut source)

                return message  #234 (line in Coconut source)



        if not _coconut_match_check_9:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inflated', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_7)  #225 (line in Coconut source)




def _inflate(limit: SizeLimit, state: T.Any, data: bytes) -> bytes:  #237 (line in Coconut source)
    def step(at: _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, int])]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, int])]])]:  #238 (line in Coconut source)
        if at is None:  #239 (line in Coconut source)
            return None  #240 (line in Coconut source)
        left, before = at  #241 (line in Coconut source)
        piece = state.decompress(left, 65536)  #242 (line in Coconut source)
        size = before + len(piece)  #243 (line in Coconut source)
        if not atMostSizeLimit(size, limit):  #244 (line in Coconut source)
            raise ParseException(f"Message of size {size} exceeded limit")  #245 (line in Coconut source)
        # (there can be more to come even when there's none of the input left)
        return (piece, (state.unconsumed_tail, size) if piece else None)  #247 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "bytes": lambda: bytes, "int": lambda: int})  #238 (line in Coconut source)


    try:  #249 (line in Coconut source)
        return b"".join(unfold(step, (data, 0)))  #250 (line in Coconut source)
    except _zlib.error as err:  #251 (line in Coconut source)
        raise CloseRequest(1002, str(err).encode()) from None  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inflate)  #237 (line in Coconut source)


__all__ = [  #255 (line in Coconut source)
    "PermessageDeflate",  #256 (line in Coconut source)
    "defaultPermessageDeflate",  #257 (line in Coconut source)
    "negotiateDeflate",  #258 (line in Coconut source)
    "makeMessageDeflater",  #259 (line in Coconut source)
    "makeMessageInflater"]  #260 (line in Coconut source)
