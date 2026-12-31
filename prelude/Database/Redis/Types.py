#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf72e8daf

# Compiled with Coconut version 3.4.0-post_dev117
# This file was compiled from ../../../prelude-source/Database/Redis/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Types: how values are written as the arguments of commands, and
read from replies. What a reply is read as is a type: bytes, str, int, float,
bool, Status, Reply (anything at all), Maybe[A], A[], (A; B), (A; B)[], or a data
type of your own, whose fields are what's in a list. Such a type can have a static
__decode__(reply, *args) method, where args are its type arguments; `record` makes
one from the names of its fields.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev117', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
from collections.abc import Sequence as _Sequence  #11 (line in Coconut source)

from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Nothing  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import either  #15 (line in Coconut source)
from prelude.base.types import maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Database.Redis.Protocol import Bulk  #26 (line in Coconut source)
from prelude.Database.Redis.Protocol import Integer  #26 (line in Coconut source)
from prelude.Database.Redis.Protocol import MultiBulk  #26 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #26 (line in Coconut source)
from prelude.Database.Redis.Protocol import SingleLine  #26 (line in Coconut source)
from prelude.typevars import TypeForm  #29 (line in Coconut source)
from prelude.util import field_types  #30 (line in Coconut source)
from prelude.util import type_parts  #30 (line in Coconut source)

#: Haskell's ByteString: a str is sent as UTF-8
if TYPE_CHECKING:  #33 (line in Coconut source)
    ByteString = _coconut.TypeAliasType("ByteString", '_coconut.typing.Union[bytes, str]')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    ByteString = _coconut_type_alias('ByteString', '_coconut.typing.Union[bytes, str]', _coconut.globals())  #33 (line in Coconut source)



# Arguments:


if TYPE_CHECKING:  #39 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def encode(x: T.Any) -> bytes:  #39 (line in Coconut source)
        """
    encode :: RedisArg a => a -> ByteString
    -- overridden by the __encode__ method
    """  #39 (line in Coconut source)

        if _coconut.isinstance(x, bytes):  #45 (line in Coconut source)
            _coconut_case_x_0 = x  #45 (line in Coconut source)
            return _coconut_case_x_0  #45 (line in Coconut source)
        if _coconut.isinstance(x, str):  #46 (line in Coconut source)
            _coconut_case_x_1 = x  #46 (line in Coconut source)
            return _coconut_case_x_1.encode()  #46 (line in Coconut source)
        _coconut_case_x_2 = x  #47 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__encode__"):  #47 (line in Coconut source)
            return method(_coconut_case_x_2, "__encode__")()  #47 (line in Coconut source)
        if _coconut.isinstance(x, int):  #48 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #48 (line in Coconut source)
            return b"%d" % _coconut_case_x_3  #48 (line in Coconut source)
        if _coconut.isinstance(x, float):  #49 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #49 (line in Coconut source)
            _coconut_where_shown_0 = repr(float(_coconut_case_x_4))  #50 (line in Coconut source)
            return {"inf": b"+inf"}.get(_coconut_where_shown_0, _coconut_where_shown_0.encode())  #49 (line in Coconut source)

        _coconut_case_item_0 = x  #51 (line in Coconut source)
        if _coconut.bool():  #51 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #51 (line in Coconut source)
            return bytes(_coconut_case_x_5)  #51 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #52 (line in Coconut source)
        raise TypeError(f"no RedisArg instance for {type(_coconut_case_x_6).__name__}")  #53 (line in Coconut source)


# Results:


else:  #39 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'bytes'})  #39 (line in Coconut source)
    def encode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)
        """
    encode :: RedisArg a => a -> ByteString
    -- overridden by the __encode__ method
    """  #39 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #39 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #39 (line in Coconut source)
        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #45 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, bytes):  #45 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                x = _coconut_match_set_name_x  #45 (line in Coconut source)

                return x  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #46 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, str):  #46 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #46 (line in Coconut source)
                    if not _coconut_match_kwargs:  #46 (line in Coconut source)
                        _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                x = _coconut_match_set_name_x  #46 (line in Coconut source)

                return _coconut_tail_call_of(x.encode)()  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #47 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #47 (line in Coconut source)
                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                    _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                x = _coconut_match_set_name_x  #47 (line in Coconut source)
                if (defines)(x, "__encode__"):  #47 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__encode__"))()  #47 (line in Coconut source)
                else:  #47 (line in Coconut source)
                    _coconut_match_check_0 = False  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #48 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, int):  #48 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                x = _coconut_match_set_name_x  #48 (line in Coconut source)

                return b"%d" % x  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #49 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, float):  #49 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                x = _coconut_match_set_name_x  #49 (line in Coconut source)

                _coconut_where_shown_0 = repr(float(x))  #50 (line in Coconut source)
                return _coconut_tail_call_of({"inf": b"+inf"}.get)(_coconut_where_shown_0, _coconut_where_shown_0.encode())  #49 (line in Coconut source)


        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #51 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, (bytearray, memoryview)):  #51 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                x = _coconut_match_set_name_x  #51 (line in Coconut source)

                return bytes(x)  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #52 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                x = _coconut_match_set_name_x  #52 (line in Coconut source)

                raise TypeError(f"no RedisArg instance for {type(x).__name__}")  #53 (line in Coconut source)






        if _coconut_match_check_0 is False:  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def encode', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #59 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    _Decoder = _coconut.TypeAliasType("_Decoder", '_coconut.typing.Callable[[Reply], Either[Reply, _coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    _Decoder = _coconut_type_alias('_Decoder', '_coconut.typing.Callable[[Reply], Either[Reply, _coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #59 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def decode(tp: TypeForm[_coconut_typevar_A_1], reply: Reply) -> Either[Reply, _coconut_typevar_A_1]:  #62 (line in Coconut source)
    """
    decode :: RedisResult a => Reply -> Either Reply a
    -- overridden by a static __decode__ method
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(decoder(tp))(reply)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #62 (line in Coconut source)


@memoize(1024)  #70 (line in Coconut source)
@_coconut_tco  #71 (line in Coconut source)
def _decoder(tp: T.Any) -> _Decoder[T.Any]:  #71 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #73 (line in Coconut source)


    return _coconut_tail_call_of(_decoder_of)(_coconut_where_origin_0, _coconut_where_args_0)  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoder)  #70 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def decoder(tp: TypeForm[_coconut_typevar_A_2]) -> _coconut.typing.Callable[[Reply], Either[Reply, _coconut_typevar_A_2]]:  #76 (line in Coconut source)
    """decode, for a type; it's only worked out once for each."""  #77 (line in Coconut source)
    return _coconut_tail_call_of(_decoder)(tp)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decoder)  #76 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def _decoder_of(origin: T.Any, args: T.Tuple[T.Any, ...]) -> _Decoder[T.Any]:  #81 (line in Coconut source)

        _coconut_case_origin_0 = origin  #83 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__decode__"):  #85 (line in Coconut source)
            return lambda r: method(_coconut_case_origin_0, "__decode__")(r, *args)  #86 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #87 (line in Coconut source)
        if _coconut_case_origin_1 in (T.Any, object, Reply):  #87 (line in Coconut source)
            return Right  #87 (line in Coconut source)
        _coconut_case_item_1 = origin  #88 (line in Coconut source)
        if _coconut.bool():  #88 (line in Coconut source)
            return _bytes  #88 (line in Coconut source)
        _coconut_case_item_2 = origin  #89 (line in Coconut source)
        if _coconut.bool():  #89 (line in Coconut source)
            return _text  #89 (line in Coconut source)
        _coconut_case_item_3 = origin  #90 (line in Coconut source)
        if _coconut.bool():  #90 (line in Coconut source)
            return _bool  #90 (line in Coconut source)
        _coconut_case_item_4 = origin  #91 (line in Coconut source)
        if _coconut.bool():  #91 (line in Coconut source)
            return _int  #91 (line in Coconut source)
        _coconut_case_item_5 = origin  #92 (line in Coconut source)
        if _coconut.bool():  #92 (line in Coconut source)
            return _float  #92 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #93 (line in Coconut source)
        if _coconut_case_origin_2 in (Maybe, Just):  #93 (line in Coconut source)
            inner = decoder(args[0])  #94 (line in Coconut source)
            return lambda r: Right(nothing) if (isinstance)(r, (Bulk, MultiBulk)) and r[0] == nothing else (  #95 (line in Coconut source)
                (fmap)(Just, inner(r)))  #96 (line in Coconut source)
        _coconut_case_item_6 = origin  #98 (line in Coconut source)
        if _coconut.bool():  #98 (line in Coconut source)
            if args[-1:] != (...,):  #98 (line in Coconut source)
                return _coconut_partial(_product,  #98 (line in Coconut source)
                    tuple(map(decoder, args)))  #99 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #101 (line in Coconut source)
        if _coconut_case_origin_3 in (list, _Sequence, tuple):  #101 (line in Coconut source)
            return _list_of(args[0])  #101 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #102 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_4, type) and (issubclass)(_coconut_case_origin_4, tuple):  #102 (line in Coconut source)
            return _coconut_partial(_by_position, _coconut_case_origin_4, args)  #103 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #104 (line in Coconut source)
        raise TypeError(f"no RedisResult instance for {_coconut_case_origin_5}")  #105 (line in Coconut source)


else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": '_Decoder[T.Any]'})  #81 (line in Coconut source)
    def _decoder_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #83 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #83 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_7  #83 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_8  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #83 (line in Coconut source)
                args = _coconut_match_set_name_args  #83 (line in Coconut source)
                if (defines)(origin, "__decode__"):  #85 (line in Coconut source)

                    return lambda r: method(origin, "__decode__")(r, *args)  #86 (line in Coconut source)
                else:  #85 (line in Coconut source)
                    _coconut_match_check_1 = False  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #87 (line in Coconut source)
                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                    _coconut_match_check_1 = True  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #87 (line in Coconut source)
                if origin in (T.Any, object, Reply):  #87 (line in Coconut source)

                    return Right  #87 (line in Coconut source)
                else:  #87 (line in Coconut source)
                    _coconut_match_check_1 = False  #87 (line in Coconut source)

        if not _coconut_match_check_1:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 2:  #88 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_1 = True  #88 (line in Coconut source)
            if _coconut_match_check_1:  #88 (line in Coconut source)

                return _bytes  #88 (line in Coconut source)

        if not _coconut_match_check_1:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 2:  #89 (line in Coconut source)
                if _coconut_match_args[0] == str:  #89 (line in Coconut source)
                    if not _coconut_match_kwargs:  #89 (line in Coconut source)
                        _coconut_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)

                return _text  #89 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 2:  #90 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)

                return _bool  #90 (line in Coconut source)

        if not _coconut_match_check_1:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 2:  #91 (line in Coconut source)
                if _coconut_match_args[0] == int:  #91 (line in Coconut source)
                    if not _coconut_match_kwargs:  #91 (line in Coconut source)
                        _coconut_match_check_1 = True  #91 (line in Coconut source)
            if _coconut_match_check_1:  #91 (line in Coconut source)

                return _int  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 2:  #92 (line in Coconut source)
                if _coconut_match_args[0] == float:  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)

                return _float  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #93 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #93 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_9  #93 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_10  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #93 (line in Coconut source)
                args = _coconut_match_set_name_args  #93 (line in Coconut source)
                if origin in (Maybe, Just):  #93 (line in Coconut source)

                    inner = decoder(args[0])  #94 (line in Coconut source)
                    return lambda r: Right(nothing) if (isinstance)(r, (Bulk, MultiBulk)) and r[0] == nothing else (  #95 (line in Coconut source)
                        (fmap)(Just, inner(r)))  #96 (line in Coconut source)
                else:  #93 (line in Coconut source)
                    _coconut_match_check_1 = False  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #98 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #98 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_11  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_1 = True  #98 (line in Coconut source)
            if _coconut_match_check_1:  #98 (line in Coconut source)
                args = _coconut_match_set_name_args  #98 (line in Coconut source)
                if args[-1:] != (...,):  #98 (line in Coconut source)

                    return _coconut_partial(_product,  #98 (line in Coconut source)
                        tuple(map(decoder, args)))  #99 (line in Coconut source)
                else:  #98 (line in Coconut source)
                    _coconut_match_check_1 = False  #98 (line in Coconut source)

        if not _coconut_match_check_1:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #101 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #101 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_12  #101 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_13  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_1 = True  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #101 (line in Coconut source)
                args = _coconut_match_set_name_args  #101 (line in Coconut source)
                if origin in (list, _Sequence, tuple):  #101 (line in Coconut source)

                    return _coconut_tail_call_of(_list_of)(args[0])  #101 (line in Coconut source)
                else:  #101 (line in Coconut source)
                    _coconut_match_check_1 = False  #101 (line in Coconut source)

        if not _coconut_match_check_1:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #102 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #102 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_14  #102 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_15  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_1 = True  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #102 (line in Coconut source)
                args = _coconut_match_set_name_args  #102 (line in Coconut source)
                if (isinstance)(origin, type) and (issubclass)(origin, tuple):  #102 (line in Coconut source)

                    return _coconut_partial(_by_position, origin, args)  #103 (line in Coconut source)
                else:  #102 (line in Coconut source)
                    _coconut_match_check_1 = False  #102 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #104 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #104 (line in Coconut source)

                raise TypeError(f"no RedisResult instance for {origin}")  #105 (line in Coconut source)



        if _coconut_match_check_1 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decoder_of', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




if TYPE_CHECKING:  #108 (line in Coconut source)
    def _contents(r: Reply) -> _coconut.typing.Optional[bytes]:  #108 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Bulk, 'Bulk', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SingleLine, 'SingleLine', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        if _coconut.isinstance(r, Bulk) and _coconut.bool():  #110 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(Bulk)(r))[0]  #110 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Just)  #110 (line in Coconut source)
            _coconut_case_s_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_7))[0]  #110 (line in Coconut source)
            return _coconut_case_s_0  #110 (line in Coconut source)
        if _coconut.isinstance(r, SingleLine):  #111 (line in Coconut source)
            _coconut_case_s_1 = _coconut_sentinel  #111 (line in Coconut source)
            return _coconut_case_s_1  #111 (line in Coconut source)
        return None  #112 (line in Coconut source)


else:  #108 (line in Coconut source)
    @_coconut_match_params('1 r', {"r": 'Reply', "return": '_coconut.typing.Optional[bytes]'})  #108 (line in Coconut source)
    def _contents(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        if not _coconut_match_check_2:  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Bulk):  #110 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Bulk, 'Bulk', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #110 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #110 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, Just):  #110 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Just, 'Just', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #110 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_19[0]  #110 (line in Coconut source)
                                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                    _coconut_match_check_2 = True  #110 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #110 (line in Coconut source)
                                _coconut_match_check_2 = None  #110 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_18, Just, 'Just', 1, ())  #110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #110 (line in Coconut source)
                        _coconut_match_check_2 = None  #110 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, Bulk, 'Bulk', 1, ())  #110 (line in Coconut source)
            if _coconut_match_check_2:  #110 (line in Coconut source)
                s = _coconut_match_set_name_s  #110 (line in Coconut source)

                return s  #110 (line in Coconut source)

        if not _coconut_match_check_2:  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, SingleLine):  #111 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, SingleLine, 'SingleLine', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_21[0]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_2 = True  #111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #111 (line in Coconut source)
                        _coconut_match_check_2 = None  #111 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, SingleLine, 'SingleLine', 1, ())  #111 (line in Coconut source)
            if _coconut_match_check_2:  #111 (line in Coconut source)
                s = _coconut_match_set_name_s  #111 (line in Coconut source)

                return s  #111 (line in Coconut source)

        if not _coconut_match_check_2:  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_2 = True  #112 (line in Coconut source)
            if _coconut_match_check_2:  #112 (line in Coconut source)

                return None  #112 (line in Coconut source)



        if not _coconut_match_check_2:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _contents', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #108 (line in Coconut source)




@_coconut_tco  #115 (line in Coconut source)
def _converted(convert: _coconut.typing.Callable[[bytes], T.Any], r: Reply) -> Either[Reply, T.Any]:  #115 (line in Coconut source)
    """A reply that's bytes, converted, unless it can't be."""  #116 (line in Coconut source)
    s = _contents(r)  #117 (line in Coconut source)
    try:  #118 (line in Coconut source)
        return Left(r) if s is None else Right(convert(s))  #119 (line in Coconut source)
    except ValueError:  #120 (line in Coconut source)
        return _coconut_tail_call_of(Left)(r)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_converted)  #115 (line in Coconut source)


_bytes: _Decoder[bytes] = _coconut_partial(_converted, ident)  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)
_text: _Decoder[str] = _coconut_partial(_converted, bytes.decode)  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)
_float: _Decoder[float] = _coconut_partial(_converted, float)  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def _int(r: Reply) -> Either[Reply, int]:  #129 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Integer, 'Integer', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        if _coconut.isinstance(r, Integer):  #131 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Integer)(r))[0]  #131 (line in Coconut source)
            return Right(n)  #131 (line in Coconut source)
        return _converted(int, r)  #132 (line in Coconut source)


else:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    @_coconut_match_params('0 r', {"r": 'Reply', "return": 'Either[Reply, int]'})  #129 (line in Coconut source)
    def _int(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        if not _coconut_match_check_3:  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Integer):  #131 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Integer, 'Integer', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_23[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_3 = True  #131 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #131 (line in Coconut source)
                        _coconut_match_check_3 = None  #131 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, Integer, 'Integer', 1, ())  #131 (line in Coconut source)
            if _coconut_match_check_3:  #131 (line in Coconut source)
                n = _coconut_match_set_name_n  #131 (line in Coconut source)

                return _coconut_tail_call_of(Right)(n)  #131 (line in Coconut source)

        if not _coconut_match_check_3:  #132 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #132 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_24  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_3 = True  #132 (line in Coconut source)
            if _coconut_match_check_3:  #132 (line in Coconut source)
                r = _coconut_match_set_name_r  #132 (line in Coconut source)

                return _coconut_tail_call_of(_converted)(int, r)  #132 (line in Coconut source)



        if not _coconut_match_check_3:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _int', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #129 (line in Coconut source)




if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def _bool(r: Reply) -> Either[Reply, bool]:  #135 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Integer, 'Integer', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Bulk, 'Bulk', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        if _coconut.isinstance(r, Integer):  #137 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Integer)(r))[0]  #137 (line in Coconut source)
            if n in (0, 1):  #137 (line in Coconut source)
                return Right(n == 1)  #137 (line in Coconut source)
        # (which is what a script's false is)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #139 (line in Coconut source)
        if _coconut.isinstance(r, Bulk) and _coconut.bool():  #139 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(Bulk)(r))[0]  #139 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_8, _coconut_case_instance_0)  #139 (line in Coconut source)
            return Right(False)  #139 (line in Coconut source)
        _coconut_case_r_0 = _coconut_sentinel  #140 (line in Coconut source)
        return Left(_coconut_case_r_0)  #140 (line in Coconut source)


else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('0 r', {"r": 'Reply', "return": 'Either[Reply, bool]'})  #135 (line in Coconut source)
    def _bool(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        if not _coconut_match_check_4:  #137 (line in Coconut source)
            if _coconut_match_args_len == 1:  #137 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Integer):  #137 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Integer, 'Integer', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #137 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_26[0]  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_4 = True  #137 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #137 (line in Coconut source)
                        _coconut_match_check_4 = None  #137 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_25, Integer, 'Integer', 1, ())  #137 (line in Coconut source)
            if _coconut_match_check_4:  #137 (line in Coconut source)
                n = _coconut_match_set_name_n  #137 (line in Coconut source)
                if n in (0, 1):  #137 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(n == 1)  #137 (line in Coconut source)

                else:  #137 (line in Coconut source)
                    _coconut_match_check_4 = False  #137 (line in Coconut source)

        if not _coconut_match_check_4:  #139 (line in Coconut source)
            if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Bulk):  #139 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Bulk, 'Bulk', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #139 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28[0]  #139 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_29, Nothing):  #139 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                            if _coconut_match_temp_30 is not None:  #139 (line in Coconut source)
                                if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                    _coconut_match_check_4 = True  #139 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #139 (line in Coconut source)
                                _coconut_match_check_4 = None  #139 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_29, Nothing, 'Nothing', 0, ())  #139 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #139 (line in Coconut source)
                        _coconut_match_check_4 = None  #139 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_27, Bulk, 'Bulk', 1, ())  #139 (line in Coconut source)
            if _coconut_match_check_4:  #139 (line in Coconut source)

                return _coconut_tail_call_of(Right)(False)  #139 (line in Coconut source)

        if not _coconut_match_check_4:  #140 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #140 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_31  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_4 = True  #140 (line in Coconut source)
            if _coconut_match_check_4:  #140 (line in Coconut source)
                r = _coconut_match_set_name_r  #140 (line in Coconut source)

                return _coconut_tail_call_of(Left)(r)  #140 (line in Coconut source)



        if not _coconut_match_check_4:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bool', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #135 (line in Coconut source)




@_coconut_tco  #143 (line in Coconut source)
def _all(results: _coconut.typing.Sequence[Either[Reply, T.Any]]) -> Either[Reply, T.List[T.Any]]:  #143 (line in Coconut source)
    """All of the values, or the first reply that isn't one."""  #144 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := next((r for r in results if (isinstance)(r, Left)), None)) is None:  #145 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #145 (line in Coconut source)
            [r[0] for r in results])  #146 (line in Coconut source)
    return __coconut_none_coalesce_0__  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all)  #143 (line in Coconut source)


if TYPE_CHECKING:  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    def _product(parts: T.Tuple[_Decoder[T.Any], ...], r: Reply) -> Either[Reply, T.Any]:  #150 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        if _coconut.isinstance(r, MultiBulk) and _coconut.bool():  #152 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(MultiBulk)(r))[0]  #152 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, Just)  #152 (line in Coconut source)
            rs = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_9))[0]  #152 (line in Coconut source)
            if len(rs) == len(parts):  #152 (line in Coconut source)
                return (fmap)(tuple, _all([part(x) for part, x in zip(parts, rs)]))  #153 (line in Coconut source)
        return Left(r)  #154 (line in Coconut source)


else:  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    @_coconut_match_params('0 parts, r', {"parts": 'T.Tuple[_Decoder[T.Any], ...]', "r": 'Reply', "return": 'Either[Reply, T.Any]'})  #150 (line in Coconut source)
    def _product(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #150 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #150 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
        if not _coconut_match_check_5:  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("parts" not in _coconut_match_kwargs):  #152 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_args[0]  #152 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, MultiBulk):  #152 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #152 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_33[0]  #152 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_34, Just):  #152 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Just, 'Just', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                            if _coconut_match_temp_35 is not None:  #152 (line in Coconut source)
                                _coconut_match_set_name_rs = _coconut_match_temp_35[0]  #152 (line in Coconut source)
                                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                                    _coconut_match_check_5 = True  #152 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #152 (line in Coconut source)
                                _coconut_match_check_5 = None  #152 (line in Coconut source)
                                _coconut_match_left_out_3 = (_coconut_match_temp_34, Just, 'Just', 1, ())  #152 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #152 (line in Coconut source)
                        _coconut_match_check_5 = None  #152 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_32, MultiBulk, 'MultiBulk', 1, ())  #152 (line in Coconut source)
            if _coconut_match_check_5:  #152 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #152 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #152 (line in Coconut source)
                if len(rs) == len(parts):  #152 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(tuple, _all([part(x) for part, x in zip(parts, rs)]))  #153 (line in Coconut source)
                else:  #152 (line in Coconut source)
                    _coconut_match_check_5 = False  #152 (line in Coconut source)

        if not _coconut_match_check_5:  #154 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #154 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_36  #154 (line in Coconut source)
                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                    _coconut_match_check_5 = True  #154 (line in Coconut source)
            if _coconut_match_check_5:  #154 (line in Coconut source)
                r = _coconut_match_set_name_r  #154 (line in Coconut source)

                return _coconut_tail_call_of(Left)(r)  #154 (line in Coconut source)



        if not _coconut_match_check_5:  #150 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _product', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_3)  #150 (line in Coconut source)




def _list_of(tp: T.Any) -> _Decoder[T.Any]:  #157 (line in Coconut source)
    """A list; one of pairs is usually sent as if it were a list of what's in them."""  #158 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #162 (line in Coconut source)
    _coconut_where_inner_0 = decoder(tp)  #163 (line in Coconut source)


    return _coconut_partial(_pairs, _coconut_where_inner_0, tuple(map(decoder, _coconut_where_args_1))) if (  #159 (line in Coconut source)
        _coconut_where_origin_1 is tuple and len(_coconut_where_args_1) == 2 and _coconut_where_args_1[1] is not ...  #160 (line in Coconut source)
        ) else _coconut_partial(_list, _coconut_where_inner_0)  #161 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_of)  #157 (line in Coconut source)


if TYPE_CHECKING:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def _list(inner: _Decoder[T.Any], r: Reply) -> Either[Reply, T.List[T.Any]]:  #166 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        if _coconut.isinstance(r, MultiBulk) and _coconut.bool():  #168 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(MultiBulk)(r))[0]  #168 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, Just)  #168 (line in Coconut source)
            rs = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_10))[0]  #168 (line in Coconut source)
            return _all([inner(x) for x in rs])  #168 (line in Coconut source)
        _coconut_case_r_1 = _coconut_sentinel  #169 (line in Coconut source)
        return Left(_coconut_case_r_1)  #169 (line in Coconut source)


else:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    @_coconut_match_params('0 inner, r', {"inner": '_Decoder[T.Any]', "r": 'Reply', "return": 'Either[Reply, T.List[T.Any]]'})  #166 (line in Coconut source)
    def _list(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #166 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
        if not _coconut_match_check_6:  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("inner" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_args[0]  #168 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, MultiBulk):  #168 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #168 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38[0]  #168 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_39, Just):  #168 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, Just, 'Just', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                            if _coconut_match_temp_40 is not None:  #168 (line in Coconut source)
                                _coconut_match_set_name_rs = _coconut_match_temp_40[0]  #168 (line in Coconut source)
                                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                                    _coconut_match_check_6 = True  #168 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #168 (line in Coconut source)
                                _coconut_match_check_6 = None  #168 (line in Coconut source)
                                _coconut_match_left_out_4 = (_coconut_match_temp_39, Just, 'Just', 1, ())  #168 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #168 (line in Coconut source)
                        _coconut_match_check_6 = None  #168 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_37, MultiBulk, 'MultiBulk', 1, ())  #168 (line in Coconut source)
            if _coconut_match_check_6:  #168 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #168 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #168 (line in Coconut source)

                return _coconut_tail_call_of(_all)([inner(x) for x in rs])  #168 (line in Coconut source)

        if not _coconut_match_check_6:  #169 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #169 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_41  #169 (line in Coconut source)
                if not _coconut_match_kwargs:  #169 (line in Coconut source)
                    _coconut_match_check_6 = True  #169 (line in Coconut source)
            if _coconut_match_check_6:  #169 (line in Coconut source)
                r = _coconut_match_set_name_r  #169 (line in Coconut source)

                return _coconut_tail_call_of(Left)(r)  #169 (line in Coconut source)



        if not _coconut_match_check_6:  #166 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _list', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_4)  #166 (line in Coconut source)




if TYPE_CHECKING:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def _pairs(inner: _Decoder[T.Any], parts: T.Tuple[_Decoder[T.Any], ...], r: Reply) -> Either[Reply, T.List[T.Any]]:  #172 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        if _coconut.isinstance(r, MultiBulk) and _coconut.bool():  #178 (line in Coconut source)
            _coconut_case_item_11 = _coconut.data_fields_tuple(_coconut.fields_of(MultiBulk)(r))[0]  #178 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, Just)  #178 (line in Coconut source)
            _coconut_case_rs_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_11))[0]  #178 (line in Coconut source)
            if _coconut_case_rs_0 and (isinstance)(_coconut_case_rs_0[0], MultiBulk):  #178 (line in Coconut source)
                return _all([inner(x) for x in _coconut_case_rs_0])  #179 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #180 (line in Coconut source)
        _coconut_case_item_12 = parts  #180 (line in Coconut source)
        if _coconut.isinstance(r, MultiBulk) and _coconut.bool():  #180 (line in Coconut source)
            _coconut_case_rs_1 = _coconut_sentinel  #180 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence)  #180 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 2  #180 (line in Coconut source)
            _coconut_case_item_13 = _coconut.data_fields_tuple(_coconut.fields_of(MultiBulk)(r))[0]  #180 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, Just)  #180 (line in Coconut source)
            first = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #180 (line in Coconut source)
            second = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #180 (line in Coconut source)
            if len(_coconut_case_rs_1) % 2 == 0:  #180 (line in Coconut source)
                return _all([  #181 (line in Coconut source)
                    (fmap)(tuple, _all([first(x), second(y)]))  #182 (line in Coconut source)
                    for x, y in zip(_coconut_case_rs_1[::2], _coconut_case_rs_1[1::2])])  #183 (line in Coconut source)
        return Left(r)  #185 (line in Coconut source)


else:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_match_params('2 inner, parts, r', {"inner": '_Decoder[T.Any]', "parts": 'T.Tuple[_Decoder[T.Any], ...]', "r": 'Reply', "return": 'Either[Reply, T.List[T.Any]]'})  #172 (line in Coconut source)
    def _pairs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #172 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
        if not _coconut_match_check_7:  #178 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("inner" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_args[0]  #178 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2]  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, MultiBulk):  #178 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #178 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_temp_43[0]  #178 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_44, Just):  #178 (line in Coconut source)
                            _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Just, 'Just', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
                            if _coconut_match_temp_45 is not None:  #178 (line in Coconut source)
                                _coconut_match_set_name_rs = _coconut_match_temp_45[0]  #178 (line in Coconut source)
                                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                                    _coconut_match_check_7 = True  #178 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #178 (line in Coconut source)
                                _coconut_match_check_7 = None  #178 (line in Coconut source)
                                _coconut_match_left_out_5 = (_coconut_match_temp_44, Just, 'Just', 1, ())  #178 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #178 (line in Coconut source)
                        _coconut_match_check_7 = None  #178 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_42, MultiBulk, 'MultiBulk', 1, ())  #178 (line in Coconut source)
            if _coconut_match_check_7:  #178 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #178 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #178 (line in Coconut source)
                if rs and (isinstance)(rs[0], MultiBulk):  #178 (line in Coconut source)

                    return _coconut_tail_call_of(_all)([inner(x) for x in rs])  #179 (line in Coconut source)
                else:  #178 (line in Coconut source)
                    _coconut_match_check_7 = False  #178 (line in Coconut source)

        if not _coconut_match_check_7:  #180 (line in Coconut source)
            if _coconut_match_args_len == 3:  #180 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #180 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2]  #180 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_46) == 2) and (_coconut.isinstance(_coconut_match_temp_47, MultiBulk)):  #180 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_46[0]  #180 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_46[1]  #180 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #180 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48[0]  #180 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_49, Just):  #180 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Just, 'Just', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                            if _coconut_match_temp_50 is not None:  #180 (line in Coconut source)
                                _coconut_match_set_name_rs = _coconut_match_temp_50[0]  #180 (line in Coconut source)
                                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                    _coconut_match_check_7 = True  #180 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #180 (line in Coconut source)
                                _coconut_match_check_7 = None  #180 (line in Coconut source)
                                _coconut_match_left_out_5 = (_coconut_match_temp_49, Just, 'Just', 1, ())  #180 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #180 (line in Coconut source)
                        _coconut_match_check_7 = None  #180 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_47, MultiBulk, 'MultiBulk', 1, ())  #180 (line in Coconut source)
            if _coconut_match_check_7:  #180 (line in Coconut source)
                first = _coconut_match_set_name_first  #180 (line in Coconut source)
                second = _coconut_match_set_name_second  #180 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #180 (line in Coconut source)
                if len(rs) % 2 == 0:  #180 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #180 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (first, second), MultiBulk(Just(rs)) if len(rs) % 2 == 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #180 (line in Coconut source)

                    return _coconut_tail_call_of(_all)(  #181 (line in Coconut source)
                        [(fmap)(tuple, _all([first(x), second(y)]))  #182 (line in Coconut source)
                        for x, y in zip(rs[::2], rs[1::2])])  #183 (line in Coconut source)
                else:  #180 (line in Coconut source)
                    _coconut_match_check_7 = False  #180 (line in Coconut source)

        if not _coconut_match_check_7:  #185 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("r" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("r")  #185 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_51  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_7 = True  #185 (line in Coconut source)
            if _coconut_match_check_7:  #185 (line in Coconut source)
                r = _coconut_match_set_name_r  #185 (line in Coconut source)

                return _coconut_tail_call_of(Left)(r)  #185 (line in Coconut source)



        if not _coconut_match_check_7:  #172 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pairs', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_5)  #172 (line in Coconut source)




if TYPE_CHECKING:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    def namedReplies(r: _coconut.typing.Union[Reply, T.Mapping[bytes, Reply]]) -> Either[Reply, dict[bytes, Reply]]:  #188 (line in Coconut source)
        """A reply that's a list of names, with the value of each after it, or of pairs of them."""  #188 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #191 (line in Coconut source)
        if _coconut.is_instance(r, _coconut_case_instance_1):  #191 (line in Coconut source)
            _coconut_case_r_2 = r  #191 (line in Coconut source)
            return Right(dict(_coconut_case_r_2))  #191 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, Reply])]  #192 (line in Coconut source)
        return (fmap)(dict, decode(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, Reply])]', _coconut_type_expr_0], r))  #192 (line in Coconut source)


else:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    @_coconut_match_params('0 r', {"r": '_coconut.typing.Union[Reply, T.Mapping[bytes, Reply]]', "return": 'Either[Reply, dict[bytes, Reply]]'})  #188 (line in Coconut source)
    def namedReplies(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)
        """A reply that's a list of names, with the value of each after it, or of pairs of them."""  #188 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #188 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #188 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #188 (line in Coconut source)
        if not _coconut_match_check_8:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #191 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_52, T.Mapping):  #191 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_52  #191 (line in Coconut source)
                    if not _coconut_match_kwargs:  #191 (line in Coconut source)
                        _coconut_match_check_8 = True  #191 (line in Coconut source)
            if _coconut_match_check_8:  #191 (line in Coconut source)
                r = _coconut_match_set_name_r  #191 (line in Coconut source)

                return _coconut_tail_call_of(Right)(dict(r))  #191 (line in Coconut source)

        if not _coconut_match_check_8:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #192 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_53  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                    _coconut_match_check_8 = True  #192 (line in Coconut source)
            if _coconut_match_check_8:  #192 (line in Coconut source)
                r = _coconut_match_set_name_r  #192 (line in Coconut source)

                _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, Reply])]  #192 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(dict, decode(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, Reply])]', _coconut_type_expr_0], r))  #192 (line in Coconut source)



        if _coconut_match_check_8 is False:  #188 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def namedReplies', _coconut_match_args, _coconut_match_kwargs)  #188 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def record(  #195 (line in Coconut source)
    tp: type[_coconut_typevar_A_3],  #196 (line in Coconut source)
    names: _coconut.typing.Sequence[str],  #197 (line in Coconut source)
    r: _coconut.typing.Union[Reply, T.Mapping[bytes, Reply]]  #198 (line in Coconut source)
    ) -> Either[Reply, _coconut_typevar_A_3]:  #199 (line in Coconut source)
    """
    A data type from such a reply: names is what each of its fields is called
    there. A field that's a Maybe[A] is Nothing if it's not there, or it's
    something else.
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of((bind))(namedReplies(r), (lambda found: _made(  #205 (line in Coconut source)
        *type_parts(tp),  #206 (line in Coconut source)
        [((__coconut_none_coalesce_1__ if (__coconut_none_coalesce_1__ := found.get(name.encode())) else found.get(name.lower().encode()) if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else found.get(name.lower().encode()) if (__coconut_none_coalesce_1__ := found.get(name.encode())) is None else __coconut_none_coalesce_1__) for name in names],  #207 (line in Coconut source)
        r)))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #195 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def _made(  #212 (line in Coconut source)
    cls: T.Any,  #213 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #214 (line in Coconut source)
    values: _coconut.typing.Sequence[(_coconut.typing.Optional[Reply])],  #215 (line in Coconut source)
    whole: T.Any  #216 (line in Coconut source)
    ) -> Either[Reply, T.Any]:  #217 (line in Coconut source)
    """A data type, from what the server said about each of its fields."""  #218 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda xs: cls(*xs), _all([  #219 (line in Coconut source)
        _field(whole, value, tp)  #220 (line in Coconut source)
        for value, tp in zip_longest(values, field_types(cls, args).values())]))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #212 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def _by_position(cls: T.Any, args: T.Tuple[T.Any, ...], r: Reply) -> Either[Reply, T.Any]:  #225 (line in Coconut source)
        """A data type from a list of what its fields are, where the last few can be missing."""  #225 (line in Coconut source)

        _coconut_case_fields_15 = _coconut_match_fields(None, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
        if _coconut.isinstance(r, MultiBulk) and _coconut.bool():  #228 (line in Coconut source)
            _coconut_case_item_14 = _coconut.data_fields_tuple(_coconut.fields_of(MultiBulk)(r))[0]  #228 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, Just)  #228 (line in Coconut source)
            rs = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_14))[0]  #228 (line in Coconut source)
            _coconut_case_r_3 = r  #228 (line in Coconut source)
            return _made(  #228 (line in Coconut source)
                cls, args, rs[:len(cls._fields)], _coconut_case_r_3)  #229 (line in Coconut source)
        _coconut_case_r_4 = _coconut_sentinel  #231 (line in Coconut source)
        return Left(_coconut_case_r_4)  #231 (line in Coconut source)


else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('0 cls, args, r', {"cls": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "r": 'Reply', "return": 'Either[Reply, T.Any]'})  #225 (line in Coconut source)
    def _by_position(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)
        """A data type from a list of what its fields are, where the last few can be missing."""  #225 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #225 (line in Coconut source)
        if not _coconut_match_check_9:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("cls" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("r" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cls")  #228 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #228 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("r")  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, MultiBulk):  #228 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_54  #228 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_55  #228 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_56  #228 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #228 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_temp_57[0]  #228 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_58, Just):  #228 (line in Coconut source)
                            _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, Just, 'Just', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
                            if _coconut_match_temp_59 is not None:  #228 (line in Coconut source)
                                _coconut_match_set_name_rs = _coconut_match_temp_59[0]  #228 (line in Coconut source)
                                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                                    _coconut_match_check_9 = True  #228 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #228 (line in Coconut source)
                                _coconut_match_check_9 = None  #228 (line in Coconut source)
                                _coconut_match_left_out_6 = (_coconut_match_temp_58, Just, 'Just', 1, ())  #228 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #228 (line in Coconut source)
                        _coconut_match_check_9 = None  #228 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_56, MultiBulk, 'MultiBulk', 1, ())  #228 (line in Coconut source)
            if _coconut_match_check_9:  #228 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #228 (line in Coconut source)
                args = _coconut_match_set_name_args  #228 (line in Coconut source)
                r = _coconut_match_set_name_r  #228 (line in Coconut source)
                rs = _coconut_match_set_name_rs  #228 (line in Coconut source)

                return _coconut_tail_call_of(_made)(  #228 (line in Coconut source)
                    cls, args, rs[:len(cls._fields)], r)  #229 (line in Coconut source)

        if not _coconut_match_check_9:  #231 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #231 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("r" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("r")  #231 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_60  #231 (line in Coconut source)
                if not _coconut_match_kwargs:  #231 (line in Coconut source)
                    _coconut_match_check_9 = True  #231 (line in Coconut source)
            if _coconut_match_check_9:  #231 (line in Coconut source)
                r = _coconut_match_set_name_r  #231 (line in Coconut source)

                return _coconut_tail_call_of(Left)(r)  #231 (line in Coconut source)



        if not _coconut_match_check_9:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _by_position', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_6)  #225 (line in Coconut source)




if TYPE_CHECKING:  #234 (line in Coconut source)
    @_coconut_tco  #234 (line in Coconut source)
    def _field(whole: Reply, value: _coconut.typing.Optional[Reply], tp: T.Any) -> Either[Reply, T.Any]:  #234 (line in Coconut source)

        _coconut_case_tp_0 = tp  #236 (line in Coconut source)
        if type_parts(_coconut_case_tp_0)[0] is Maybe:  #236 (line in Coconut source)
            return Right(  #236 (line in Coconut source)
                nothing if value is None else either(const(nothing), ident, decode(_coconut_case_tp_0, value)))  #237 (line in Coconut source)
        # (such as for the messages that Redis has only listed since version 7)
        if value is None:  #240 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_sentinel  #240 (line in Coconut source)
            if type_parts(_coconut_case_tp_1)[0] in (list, _Sequence):  #240 (line in Coconut source)
                return Right([])  #240 (line in Coconut source)
        if value is None:  #241 (line in Coconut source)
            return Left(whole)  #241 (line in Coconut source)
        _coconut_case_tp_2 = _coconut_sentinel  #242 (line in Coconut source)
        return decode(_coconut_case_tp_2, value)  #242 (line in Coconut source)


else:  #234 (line in Coconut source)
    @_coconut_tco  #234 (line in Coconut source)
    @_coconut_match_params('0 whole, value, tp', {"whole": 'Reply', "value": '_coconut.typing.Optional[Reply]', "tp": 'T.Any', "return": 'Either[Reply, T.Any]'})  #234 (line in Coconut source)
    def _field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #234 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #234 (line in Coconut source)
        if not _coconut_match_check_10:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #236 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #236 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_61  #236 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_62  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_10 = True  #236 (line in Coconut source)
            if _coconut_match_check_10:  #236 (line in Coconut source)
                value = _coconut_match_set_name_value  #236 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #236 (line in Coconut source)
                if type_parts(tp)[0] is Maybe:  #236 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(  #236 (line in Coconut source)
                        nothing if value is None else either(const(nothing), ident, decode(tp, value)))  #237 (line in Coconut source)

                else:  #236 (line in Coconut source)
                    _coconut_match_check_10 = False  #236 (line in Coconut source)

        if not _coconut_match_check_10:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                if _coconut_match_args[1] is None:  #240 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #240 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_63  #240 (line in Coconut source)
                    if not _coconut_match_kwargs:  #240 (line in Coconut source)
                        _coconut_match_check_10 = True  #240 (line in Coconut source)
            if _coconut_match_check_10:  #240 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #240 (line in Coconut source)
                if type_parts(tp)[0] in (list, _Sequence):  #240 (line in Coconut source)

                    return _coconut_tail_call_of(Right)([])  #240 (line in Coconut source)
                else:  #240 (line in Coconut source)
                    _coconut_match_check_10 = False  #240 (line in Coconut source)

        if not _coconut_match_check_10:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #241 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("whole" not in _coconut_match_kwargs):  #241 (line in Coconut source)
                if _coconut_match_args[1] is None:  #241 (line in Coconut source)
                    _coconut_match_set_name_whole = _coconut_match_args[0]  #241 (line in Coconut source)
                    if not _coconut_match_kwargs:  #241 (line in Coconut source)
                        _coconut_match_check_10 = True  #241 (line in Coconut source)
            if _coconut_match_check_10:  #241 (line in Coconut source)
                whole = _coconut_match_set_name_whole  #241 (line in Coconut source)

                return _coconut_tail_call_of(Left)(whole)  #241 (line in Coconut source)

        if not _coconut_match_check_10:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #242 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #242 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_64  #242 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_65  #242 (line in Coconut source)
                if not _coconut_match_kwargs:  #242 (line in Coconut source)
                    _coconut_match_check_10 = True  #242 (line in Coconut source)
            if _coconut_match_check_10:  #242 (line in Coconut source)
                value = _coconut_match_set_name_value  #242 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #242 (line in Coconut source)

                return _coconut_tail_call_of(decode)(tp, value)  #242 (line in Coconut source)



        if _coconut_match_check_10 is False:  #234 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _field', _coconut_match_args, _coconut_match_kwargs)  #234 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #245 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def enumerated(values: dict[_coconut.typing.Union[int, bytes], _coconut_typevar_A_4], r: Reply) -> Either[Reply, _coconut_typevar_A_4]:  #245 (line in Coconut source)
    """A reply that's one of these numbers or words."""  #246 (line in Coconut source)
    _coconut_where_key_0: T.Any = r.n if (isinstance)(r, Integer) else _contents(r)  #248 (line in Coconut source)


    if _coconut_where_key_0 in values:  #247 (line in Coconut source)
        return _coconut_tail_call_of(Right)(values[_coconut_where_key_0])  #247 (line in Coconut source)
    return _coconut_tail_call_of(Left)(r)  #247 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumerated)  #245 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def option(value: Maybe[T.Any], *name: str) -> T.List[T.Any]:  #251 (line in Coconut source)
    """The arguments for an option, if there's a value: its name, and the value."""  #252 (line in Coconut source)
    return _coconut_tail_call_of(maybe)([], lambda x: [*name, x], value)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #251 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def pair(value: Maybe[(_coconut.typing.Tuple[T.Any, T.Any])], name: str) -> T.List[T.Any]:  #256 (line in Coconut source)
    """The arguments for an option that has two values."""  #257 (line in Coconut source)
    return _coconut_tail_call_of(maybe)([], lambda both: [name, *both], value)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #256 (line in Coconut source)


def counted(name: str, values: _coconut.typing.Sequence[T.Any]) -> T.List[T.Any]:  #261 (line in Coconut source)
    """The arguments for an option with any number of values, that says how many."""  #262 (line in Coconut source)
    return [name, len(values), *values] if values else []  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counted)  #261 (line in Coconut source)


def flag(on: bool, name: str) -> T.List[T.Any]:  #266 (line in Coconut source)
    """The argument for an option that can be on."""  #267 (line in Coconut source)
    return [name,] if on else []  #268 (line in Coconut source)


# What commands result in:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flag)  #266 (line in Coconut source)


class _coconut_union_Status(_coconut.union_base):  #274 (line in Coconut source)
    """
    data Status = Ok | Pong | Status ByteString
    -- (Haskell's Status ByteString is a StatusOf here)
    """  #278 (line in Coconut source)
    __slots__ = ()  #274 (line in Coconut source)
    if TYPE_CHECKING:  #274 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Ok], _coconut.typing.Type[Pong], _coconut.typing.Type[StatusOf]], ...]]'  #274 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Status]]'  #274 (line in Coconut source)
    else:  #274 (line in Coconut source)
        _coconut_union_variants = ('Ok', 'Pong', 'StatusOf')  #274 (line in Coconut source)

    @staticmethod  #284 (line in Coconut source)
    @_coconut_tco  #285 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, Status]:  #285 (line in Coconut source)
        if (isinstance)(r, SingleLine):  #286 (line in Coconut source)
            return _coconut_tail_call_of(Right)((StatusOf(r.line) if (__coconut_none_coalesce_2__ := _STATUSES.get(r.line)) is None else __coconut_none_coalesce_2__))  #286 (line in Coconut source)
        return _coconut_tail_call_of(Left)(r)  #287 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #274 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Status = _coconut.class_named(_coconut_py_str('Status'))(_coconut_union_Status)  #274 (line in Coconut source)
class Ok(_coconut_union_Status, _coconut.collections.namedtuple("Ok", ()), _coconut.union_variant):  #279 (line in Coconut source)
    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ()  #279 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #279 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)

class Pong(_coconut_union_Status, _coconut.collections.namedtuple("Pong", ()), _coconut.union_variant):  #280 (line in Coconut source)
    __slots__ = ()  #280 (line in Coconut source)
    _coconut_is_data = True  #280 (line in Coconut source)
    __match_args__ = ()  #280 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #280 (line in Coconut source)
    def __eq__(self, other):  #280 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #280 (line in Coconut source)
    def __hash__(self):  #280 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #280 (line in Coconut source)
    if not TYPE_CHECKING:  #280 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #280 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #280 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #280 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #280 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #280 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #280 (line in Coconut source)

class StatusOf(_coconut_union_Status, _coconut.NamedTuple("StatusOf", [("status", 'bytes')]), _coconut.union_variant):  #281 (line in Coconut source)
    __slots__ = ()  #281 (line in Coconut source)
    _coconut_is_data = True  #281 (line in Coconut source)
    __match_args__ = ('status',)  #281 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #281 (line in Coconut source)
    def __eq__(self, other):  #281 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #281 (line in Coconut source)
    def __hash__(self):  #281 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #281 (line in Coconut source)
    if not TYPE_CHECKING:  #281 (line in Coconut source)
        status: bytes  #281 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #281 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #281 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #281 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #281 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #281 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status,) = _coconut.data_field_getters(1)  #281 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #281 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status',))  #281 (line in Coconut source)

if TYPE_CHECKING:  #274 (line in Coconut source)
    Status: _coconut.typing.TypeAlias = Ok | Pong | StatusOf  #274 (line in Coconut source)
else:  #274 (line in Coconut source)
    _coconut_union_Status.__union_variants__ = (Ok, Pong, StatusOf)  #274 (line in Coconut source)
    _coconut_union_Status.__union__ = _coconut_union_Status  #274 (line in Coconut source)
    Status = _coconut_union_Status  #274 (line in Coconut source)

_STATUSES: dict[bytes, Status] = {b"OK": Ok(), b"PONG": Pong()}  #291 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #291 (line in Coconut source)


class _coconut_union_RedisType(_coconut.union_base):  #294 (line in Coconut source)
    """
    data RedisType = None | String | Hash | List | Set | ZSet | Stream | VectorSet
    -- (Haskell's None is NoType here)
    """  #298 (line in Coconut source)
    __slots__ = ()  #294 (line in Coconut source)
    if TYPE_CHECKING:  #294 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoType], _coconut.typing.Type[String], _coconut.typing.Type[Hash], _coconut.typing.Type[List], _coconut.typing.Type[Set], _coconut.typing.Type[ZSet], _coconut.typing.Type[Stream], _coconut.typing.Type[VectorSet]], ...]]'  #294 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RedisType]]'  #294 (line in Coconut source)
    else:  #294 (line in Coconut source)
        _coconut_union_variants = ('NoType', 'String', 'Hash', 'List', 'Set', 'ZSet', 'Stream', 'VectorSet')  #294 (line in Coconut source)

    @staticmethod  #309 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, RedisType]:  #310 (line in Coconut source)
        if (isinstance)(r, SingleLine) and r.line in _TYPES:  #312 (line in Coconut source)
            return _coconut_tail_call_of(Right)(_TYPES[r.line])  #311 (line in Coconut source)
        return _coconut_tail_call_of(Left)(r)  #313 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #294 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RedisType = _coconut.class_named(_coconut_py_str('RedisType'))(_coconut_union_RedisType)  #294 (line in Coconut source)
class NoType(_coconut_union_RedisType, _coconut.collections.namedtuple("NoType", ()), _coconut.union_variant):  #299 (line in Coconut source)
    __slots__ = ()  #299 (line in Coconut source)
    _coconut_is_data = True  #299 (line in Coconut source)
    __match_args__ = ()  #299 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #299 (line in Coconut source)
    def __eq__(self, other):  #299 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #299 (line in Coconut source)
    def __hash__(self):  #299 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #299 (line in Coconut source)
    if not TYPE_CHECKING:  #299 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #299 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #299 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #299 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #299 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #299 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #299 (line in Coconut source)

class String(_coconut_union_RedisType, _coconut.collections.namedtuple("String", ()), _coconut.union_variant):  #300 (line in Coconut source)
    __slots__ = ()  #300 (line in Coconut source)
    _coconut_is_data = True  #300 (line in Coconut source)
    __match_args__ = ()  #300 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #300 (line in Coconut source)
    def __eq__(self, other):  #300 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #300 (line in Coconut source)
    def __hash__(self):  #300 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #300 (line in Coconut source)
    if not TYPE_CHECKING:  #300 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #300 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #300 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #300 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #300 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #300 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #300 (line in Coconut source)

class Hash(_coconut_union_RedisType, _coconut.collections.namedtuple("Hash", ()), _coconut.union_variant):  #301 (line in Coconut source)
    __slots__ = ()  #301 (line in Coconut source)
    _coconut_is_data = True  #301 (line in Coconut source)
    __match_args__ = ()  #301 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #301 (line in Coconut source)
    def __eq__(self, other):  #301 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #301 (line in Coconut source)
    def __hash__(self):  #301 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #301 (line in Coconut source)
    if not TYPE_CHECKING:  #301 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #301 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #301 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #301 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #301 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #301 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #301 (line in Coconut source)

class List(_coconut_union_RedisType, _coconut.collections.namedtuple("List", ()), _coconut.union_variant):  #302 (line in Coconut source)
    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ()  #302 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #302 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)

class Set(_coconut_union_RedisType, _coconut.collections.namedtuple("Set", ()), _coconut.union_variant):  #303 (line in Coconut source)
    __slots__ = ()  #303 (line in Coconut source)
    _coconut_is_data = True  #303 (line in Coconut source)
    __match_args__ = ()  #303 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #303 (line in Coconut source)
    def __eq__(self, other):  #303 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #303 (line in Coconut source)
    def __hash__(self):  #303 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #303 (line in Coconut source)
    if not TYPE_CHECKING:  #303 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #303 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #303 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #303 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #303 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #303 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #303 (line in Coconut source)

class ZSet(_coconut_union_RedisType, _coconut.collections.namedtuple("ZSet", ()), _coconut.union_variant):  #304 (line in Coconut source)
    __slots__ = ()  #304 (line in Coconut source)
    _coconut_is_data = True  #304 (line in Coconut source)
    __match_args__ = ()  #304 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #304 (line in Coconut source)
    def __eq__(self, other):  #304 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #304 (line in Coconut source)
    def __hash__(self):  #304 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #304 (line in Coconut source)
    if not TYPE_CHECKING:  #304 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #304 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #304 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #304 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #304 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #304 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #304 (line in Coconut source)

class Stream(_coconut_union_RedisType, _coconut.collections.namedtuple("Stream", ()), _coconut.union_variant):  #305 (line in Coconut source)
    __slots__ = ()  #305 (line in Coconut source)
    _coconut_is_data = True  #305 (line in Coconut source)
    __match_args__ = ()  #305 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #305 (line in Coconut source)
    def __eq__(self, other):  #305 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #305 (line in Coconut source)
    def __hash__(self):  #305 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #305 (line in Coconut source)
    if not TYPE_CHECKING:  #305 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #305 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #305 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #305 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #305 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #305 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #305 (line in Coconut source)

class VectorSet(_coconut_union_RedisType, _coconut.collections.namedtuple("VectorSet", ()), _coconut.union_variant):  #306 (line in Coconut source)
    __slots__ = ()  #306 (line in Coconut source)
    _coconut_is_data = True  #306 (line in Coconut source)
    __match_args__ = ()  #306 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #306 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #306 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #306 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #306 (line in Coconut source)
    def __eq__(self, other):  #306 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #306 (line in Coconut source)
    def __hash__(self):  #306 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #306 (line in Coconut source)
    if not TYPE_CHECKING:  #306 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #306 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #306 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #306 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #306 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #306 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #306 (line in Coconut source)


if TYPE_CHECKING:  #294 (line in Coconut source)
    RedisType: _coconut.typing.TypeAlias = NoType | String | Hash | List | Set | ZSet | Stream | VectorSet  #294 (line in Coconut source)
else:  #294 (line in Coconut source)
    _coconut_union_RedisType.__union_variants__ = (NoType, String, Hash, List, Set, ZSet, Stream, VectorSet)  #294 (line in Coconut source)
    _coconut_union_RedisType.__union__ = _coconut_union_RedisType  #294 (line in Coconut source)
    RedisType = _coconut_union_RedisType  #294 (line in Coconut source)

_TYPES: dict[bytes, RedisType] = {  #317 (line in Coconut source)
    b"none": NoType(),  #318 (line in Coconut source)
    b"string": String(),  #319 (line in Coconut source)
    b"hash": Hash(),  #320 (line in Coconut source)
    b"list": List(),  #321 (line in Coconut source)
    b"set": Set(),  #322 (line in Coconut source)
    b"zset": ZSet(),  #323 (line in Coconut source)
    b"stream": Stream(),  #324 (line in Coconut source)
    b"vector": VectorSet(),  #325 (line in Coconut source)
    b"vectorset": VectorSet()}  #326 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #317 (line in Coconut source)


__all__ = [  #330 (line in Coconut source)
    "ByteString",  #331 (line in Coconut source)
    "encode",  #332 (line in Coconut source)
    "decode",  #333 (line in Coconut source)
    "decoder",  #334 (line in Coconut source)
    "namedReplies",  #335 (line in Coconut source)
    "record",  #336 (line in Coconut source)
    "enumerated",  #337 (line in Coconut source)
    "option",  #338 (line in Coconut source)
    "pair",  #339 (line in Coconut source)
    "counted",  #340 (line in Coconut source)
    "flag",  #341 (line in Coconut source)
    "Status",  #342 (line in Coconut source)
    "Ok",  #343 (line in Coconut source)
    "Pong",  #344 (line in Coconut source)
    "StatusOf",  #345 (line in Coconut source)
    "RedisType",  #346 (line in Coconut source)
    "NoType",  #347 (line in Coconut source)
    "String",  #348 (line in Coconut source)
    "Hash",  #349 (line in Coconut source)
    "List",  #350 (line in Coconut source)
    "Set",  #351 (line in Coconut source)
    "ZSet",  #352 (line in Coconut source)
    "Stream",  #353 (line in Coconut source)
    "VectorSet"]  #354 (line in Coconut source)
