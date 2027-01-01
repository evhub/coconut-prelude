#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x406a7d8d

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Network/Wai/RateLimit/Redis.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.RateLimit.Redis (the wai-rate-limit-redis package): keeps how often
something was used in Redis, for several programs to share.

    conn = unIO(checkedConnect(defaultConnectInfo))
    strategy = fixedWindow(redisBackend(conn), 30, 50, client_of)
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



from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.Control.Exception import throwIO  #12 (line in Coconut source)
from prelude.Control.Monad import void  #13 (line in Coconut source)
from prelude.Database.Redis import Connection  #14 (line in Coconut source)
from prelude.Database.Redis import Reply  #14 (line in Coconut source)
from prelude.Database.Redis import expire  #14 (line in Coconut source)
from prelude.Database.Redis import get  #14 (line in Coconut source)
from prelude.Database.Redis import incrby  #14 (line in Coconut source)
from prelude.Database.Redis import runRedis  #14 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #15 (line in Coconut source)
from prelude.Network.Wai.RateLimit.Backend import Backend  #16 (line in Coconut source)
from prelude.Network.Wai.RateLimit.Backend import BackendError  #16 (line in Coconut source)


if TYPE_CHECKING:  #19 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #19 (line in Coconut source)
    @_coconut_tco  #19 (line in Coconut source)
    def _checked(reply: Either[Reply, _coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #19 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #19 (line in Coconut source)
            if _coconut.isinstance(reply, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(reply, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #19 (line in Coconut source)
                pass  #19 (line in Coconut source)
            else:  #19 (line in Coconut source)
                _coconut.match_must_be_total(reply)  #19 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #21 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #22 (line in Coconut source)
        if _coconut.isinstance(reply, Right):  #21 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(reply))[0]  #21 (line in Coconut source)
            return pure(x)  #21 (line in Coconut source)
        if _coconut.isinstance(reply, Left):  #22 (line in Coconut source)
            _coconut_case_reply_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(reply))[0]  #22 (line in Coconut source)
            return throwIO(BackendError(f"Redis: {_coconut_case_reply_0}"))  #22 (line in Coconut source)


        raise _coconut.NotImplementedError  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    @_coconut_tco  #19 (line in Coconut source)
    @_coconut_match_params('1 reply')  #19 (line in Coconut source)
    def _checked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #19 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #19 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #19 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #19 (line in Coconut source)
        if not _coconut_match_check_0:  #21 (line in Coconut source)
            if _coconut_match_args_len == 1:  #21 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #21 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #21 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #21 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #21 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #21 (line in Coconut source)
                        if not _coconut_match_kwargs:  #21 (line in Coconut source)
                            _coconut_match_check_0 = True  #21 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #21 (line in Coconut source)
                        _coconut_match_check_0 = None  #21 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Right, 'Right', 1, ())  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)
                x = _coconut_match_set_name_x  #21 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #21 (line in Coconut source)

        if not _coconut_match_check_0:  #22 (line in Coconut source)
            if _coconut_match_args_len == 1:  #22 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #22 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #22 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #22 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #22 (line in Coconut source)
                        _coconut_match_set_name_reply = _coconut_match_temp_3[0]  #22 (line in Coconut source)
                        if not _coconut_match_kwargs:  #22 (line in Coconut source)
                            _coconut_match_check_0 = True  #22 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #22 (line in Coconut source)
                        _coconut_match_check_0 = None  #22 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #22 (line in Coconut source)
            if _coconut_match_check_0:  #22 (line in Coconut source)
                reply = _coconut_match_set_name_reply  #22 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(BackendError(f"Redis: {reply}"))  #22 (line in Coconut source)



        if not _coconut_match_check_0:  #19 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _checked[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #19 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #25 (line in Coconut source)

@_coconut_tco  #26 (line in Coconut source)
def _run(conn: Connection, command: Returning[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #25 (line in Coconut source)
    return _coconut_tail_call_of(runRedis(conn, command).__bind__)(lambda reply: _checked(reply))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #25 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    def _usage(value: Maybe[bytes]) -> int:  #29 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #29 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(value, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #29 (line in Coconut source)
                pass  #29 (line in Coconut source)
            else:  #29 (line in Coconut source)
                _coconut.match_must_be_total(value)  #29 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #32 (line in Coconut source)
        if _coconut.isinstance(value, Just):  #31 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Just)(value))[0]  #31 (line in Coconut source)
            return int(n)  #31 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #32 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_0):  #32 (line in Coconut source)
            return 0  #32 (line in Coconut source)


        raise _coconut.NotImplementedError  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    @_coconut_match_params('1 value', {"value": 'Maybe[bytes]', "return": 'int'})  #29 (line in Coconut source)
    def _usage(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #29 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
        if not _coconut_match_check_1:  #31 (line in Coconut source)
            if _coconut_match_args_len == 1:  #31 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #31 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #31 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #31 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_5[0]  #31 (line in Coconut source)
                        if not _coconut_match_kwargs:  #31 (line in Coconut source)
                            _coconut_match_check_1 = True  #31 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #31 (line in Coconut source)
                        _coconut_match_check_1 = None  #31 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #31 (line in Coconut source)
            if _coconut_match_check_1:  #31 (line in Coconut source)
                n = _coconut_match_set_name_n  #31 (line in Coconut source)

                return int(n)  #31 (line in Coconut source)

        if not _coconut_match_check_1:  #32 (line in Coconut source)
            if _coconut_match_args_len == 1:  #32 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #32 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #32 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #32 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #32 (line in Coconut source)
                        if not _coconut_match_kwargs:  #32 (line in Coconut source)
                            _coconut_match_check_1 = True  #32 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #32 (line in Coconut source)
                        _coconut_match_check_1 = None  #32 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #32 (line in Coconut source)
            if _coconut_match_check_1:  #32 (line in Coconut source)

                return 0  #32 (line in Coconut source)



        if not _coconut_match_check_1:  #29 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _usage', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #29 (line in Coconut source)




@_coconut_tco  #35 (line in Coconut source)
def redisBackend(conn: Connection) -> Backend[_coconut.Union[bytes, str]]:  #35 (line in Coconut source)
    """
    redisBackend :: Connection -> Backend ByteString
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(Backend)(  #39 (line in Coconut source)
        lambda key: fmap(_usage, _run(conn, get(key))),  #40 (line in Coconut source)
        lambda key, by: _run(conn, incrby(key, by)),  #41 (line in Coconut source)
        lambda key, seconds: void(_run(conn, expire(key, seconds))))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(redisBackend)  #35 (line in Coconut source)


__all__ = [  #46 (line in Coconut source)
    "redisBackend",]  #47 (line in Coconut source)
