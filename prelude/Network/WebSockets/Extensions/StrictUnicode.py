#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x27df5181

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/WebSockets/Extensions/StrictUnicode.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.WebSockets.Extensions.StrictUnicode: checking that text is UTF-8 when it's
received, rather than when it's used. (Nothing is said about this to the client, so it
isn't an extension of the protocol.)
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



from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.Network.WebSockets.Extensions import Extension  #10 (line in Coconut source)
from prelude.Network.WebSockets.Types import Close  #11 (line in Coconut source)
from prelude.Network.WebSockets.Types import Control  #11 (line in Coconut source)
from prelude.Network.WebSockets.Types import Data  #11 (line in Coconut source)
from prelude.Network.WebSockets.Types import Message  #11 (line in Coconut source)
from prelude.Network.WebSockets.Types import Text  #11 (line in Coconut source)
from prelude.Network.WebSockets.Types import decodeUtf8Strict  #11 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    def _checked(message: Message) -> Message:  #21 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Data, 'Data', 4)  # type: _coconut_matched_fields  #23 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Text, 'Text', 2)  # type: _coconut_matched_fields  #23 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Control, 'Control', 1)  # type: _coconut_matched_fields  #25 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Close, 'Close', 2)  # type: _coconut_matched_fields  #25 (line in Coconut source)
        if _coconut.isinstance(message, Data) and _coconut.bool():  #23 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[0]  #23 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Text)  #23 (line in Coconut source)
            payload = _coconut.data_fields_tuple(_coconut.fields_of(Text)(_coconut_case_item_0))[0]  #23 (line in Coconut source)
            rsv1 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[1]  #23 (line in Coconut source)
            rsv2 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[2]  #23 (line in Coconut source)
            rsv3 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[3]  #23 (line in Coconut source)
            return Data(Text(payload, Just(decodeUtf8Strict(payload))), rsv1, rsv2, rsv3)  #24 (line in Coconut source)
        if _coconut.isinstance(message, Control) and _coconut.bool():  #25 (line in Coconut source)
            _coconut_case_message_0 = _coconut_sentinel  #25 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Control)(message))[0]  #25 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Close)  #25 (line in Coconut source)
            reason = _coconut.data_fields_tuple(_coconut.fields_of(Close)(_coconut_case_item_1))[1]  #25 (line in Coconut source)
            decodeUtf8Strict(reason)  #26 (line in Coconut source)
            return _coconut_case_message_0  #27 (line in Coconut source)
        _coconut_case_message_1 = _coconut_sentinel  #28 (line in Coconut source)
        return _coconut_case_message_1  #28 (line in Coconut source)


#: strictUnicode :: Extension
else:  #21 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    @_coconut_match_params('0 message', {"message": 'Message', "return": 'Message'})  #21 (line in Coconut source)
    def _checked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #21 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #21 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #21 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #21 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #21 (line in Coconut source)
        if not _coconut_match_check_0:  #23 (line in Coconut source)
            if _coconut_match_args_len == 1:  #23 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #23 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Data if TYPE_CHECKING or _coconut_type(Data) is _coconut_type else _coconut_checkable(Data)):  #23 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Data, 'Data', 4)  # type: _coconut_matched_fields  #23 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #23 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #23 (line in Coconut source)
                        _coconut_match_set_name_rsv1 = _coconut_match_temp_1[1]  #23 (line in Coconut source)
                        _coconut_match_set_name_rsv2 = _coconut_match_temp_1[2]  #23 (line in Coconut source)
                        _coconut_match_set_name_rsv3 = _coconut_match_temp_1[3]  #23 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Text if TYPE_CHECKING or _coconut_type(Text) is _coconut_type else _coconut_checkable(Text)):  #23 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Text, 'Text', 2)  # type: _coconut_matched_fields  #23 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #23 (line in Coconut source)
                                _coconut_match_set_name_payload = _coconut_match_temp_3[0]  #23 (line in Coconut source)
                                if not _coconut_match_kwargs:  #23 (line in Coconut source)
                                    _coconut_match_check_0 = True  #23 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #23 (line in Coconut source)
                                _coconut_match_check_0 = None  #23 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_2, Text, 'Text', 2, ())  #23 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #23 (line in Coconut source)
                        _coconut_match_check_0 = None  #23 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Data, 'Data', 4, ())  #23 (line in Coconut source)
            if _coconut_match_check_0:  #23 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #23 (line in Coconut source)
                rsv1 = _coconut_match_set_name_rsv1  #23 (line in Coconut source)
                rsv2 = _coconut_match_set_name_rsv2  #23 (line in Coconut source)
                rsv3 = _coconut_match_set_name_rsv3  #23 (line in Coconut source)

                return _coconut_tail_call_of(Data)(Text(payload, Just(decodeUtf8Strict(payload))), rsv1, rsv2, rsv3)  #24 (line in Coconut source)

        if not _coconut_match_check_0:  #25 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #25 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("message" in _coconut_match_kwargs)):  #25 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("message")  #25 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Control if TYPE_CHECKING or _coconut_type(Control) is _coconut_type else _coconut_checkable(Control)):  #25 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_4  #25 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Control, 'Control', 1)  # type: _coconut_matched_fields  #25 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #25 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #25 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Close if TYPE_CHECKING or _coconut_type(Close) is _coconut_type else _coconut_checkable(Close)):  #25 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Close, 'Close', 2)  # type: _coconut_matched_fields  #25 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #25 (line in Coconut source)
                                _coconut_match_set_name_reason = _coconut_match_temp_7[1]  #25 (line in Coconut source)
                                if not _coconut_match_kwargs:  #25 (line in Coconut source)
                                    _coconut_match_check_0 = True  #25 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #25 (line in Coconut source)
                                _coconut_match_check_0 = None  #25 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_6, Close, 'Close', 2, ())  #25 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #25 (line in Coconut source)
                        _coconut_match_check_0 = None  #25 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Control, 'Control', 1, ())  #25 (line in Coconut source)
            if _coconut_match_check_0:  #25 (line in Coconut source)
                message = _coconut_match_set_name_message  #25 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #25 (line in Coconut source)

                decodeUtf8Strict(reason)  #26 (line in Coconut source)
                return message  #27 (line in Coconut source)

        if not _coconut_match_check_0:  #28 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #28 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("message" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("message")  #28 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_8  #28 (line in Coconut source)
                if not _coconut_match_kwargs:  #28 (line in Coconut source)
                    _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                message = _coconut_match_set_name_message  #28 (line in Coconut source)

                return message  #28 (line in Coconut source)




        if not _coconut_match_check_0:  #21 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _checked', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #21 (line in Coconut source)




strictUnicode: Extension = Extension([],  #32 (line in Coconut source)
    lambda read: IO.__pure__(  #34 (line in Coconut source)
        (bind)(read, (lambda found: IO(lambda: fmap(_checked, found))))),  #35 (line in Coconut source)
    IO.__pure__)  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)


__all__ = ["strictUnicode",]  #41 (line in Coconut source)
