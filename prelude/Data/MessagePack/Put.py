#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1946b248

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/MessagePack/Put.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.MessagePack.Put (the msgpack package): writing each kind of value, in the
fewest bytes that it can be in.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



from prelude.base.foldable import mapM_  #6 (line in Coconut source)
from prelude.Data.Binary.Put import Put  #7 (line in Coconut source)
from prelude.Data.Binary.Put import putByteString  #7 (line in Coconut source)
from prelude.Data.Binary.Put import putDoublebe  #7 (line in Coconut source)
from prelude.Data.Binary.Put import putFloatbe  #7 (line in Coconut source)
from prelude.Data.Binary.Put import putInt8  #7 (line in Coconut source)
from prelude.Data.Binary.Put import putInt16be  #7 (line in Coconut source)
from prelude.Data.Binary.Put import putInt32be  #7 (line in Coconut source)
from prelude.Data.Binary.Put import putInt64be  #7 (line in Coconut source)
from prelude.Data.Binary.Put import putWord8  #7 (line in Coconut source)
from prelude.Data.Binary.Put import putWord16be  #7 (line in Coconut source)
from prelude.Data.Binary.Put import putWord32be  #7 (line in Coconut source)
from prelude.Data.Binary.Put import putWord64be  #7 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def _tagged(tag: int, put: Put) -> Put:  #23 (line in Coconut source)
    return _coconut_tail_call_of(putWord8(tag).__bind__)(lambda _: put)  #23 (line in Coconut source)


#: putNil :: Put
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tagged)  #23 (line in Coconut source)


putNil: Put = putWord8(0xc0)  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def putBool(b: bool) -> Put:  #30 (line in Coconut source)
    """putBool :: Bool -> Put"""  #31 (line in Coconut source)
    return _coconut_tail_call_of(putWord8)(0xc3 if b else 0xc2)  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putBool)  #30 (line in Coconut source)


if TYPE_CHECKING:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    def putInt(n: int) -> Put:  #35 (line in Coconut source)
        """
    putInt :: Int -> Put
    -- from -2^63 to 2^64 - 1, or it's an OverflowError
    """  #35 (line in Coconut source)

        if -32 <= n < 0:  #41 (line in Coconut source)
            return putInt8(n)  #41 (line in Coconut source)
        if 0 <= n < 1 << 64:  #42 (line in Coconut source)
            return putWord(n)  #42 (line in Coconut source)
        if -1 << 7 <= n < 0:  #43 (line in Coconut source)
            return _tagged(0xd0, putInt8(n))  #43 (line in Coconut source)
        if -1 << 15 <= n < 0:  #44 (line in Coconut source)
            return _tagged(0xd1, putInt16be(n))  #44 (line in Coconut source)
        if -1 << 31 <= n < 0:  #45 (line in Coconut source)
            return _tagged(0xd2, putInt32be(n))  #45 (line in Coconut source)
        if -1 << 63 <= n < 0:  #46 (line in Coconut source)
            return _tagged(0xd3, putInt64be(n))  #46 (line in Coconut source)
        raise OverflowError(f"MessagePack can't hold {n}")  #48 (line in Coconut source)


else:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": 'int', "return": 'Put'})  #35 (line in Coconut source)
    def putInt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)
        """
    putInt :: Int -> Put
    -- from -2^63 to 2^64 - 1, or it's an OverflowError
    """  #35 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #35 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #35 (line in Coconut source)
        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #41 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0  #41 (line in Coconut source)
                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                    _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                n = _coconut_match_set_name_n  #41 (line in Coconut source)
                if -32 <= n < 0:  #41 (line in Coconut source)

                    return _coconut_tail_call_of(putInt8)(n)  #41 (line in Coconut source)
                else:  #41 (line in Coconut source)
                    _coconut_match_check_0 = False  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #42 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_1  #42 (line in Coconut source)
                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                    _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                n = _coconut_match_set_name_n  #42 (line in Coconut source)
                if 0 <= n < 1 << 64:  #42 (line in Coconut source)

                    return _coconut_tail_call_of(putWord)(n)  #42 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut_match_check_0 = False  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #43 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_2  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                n = _coconut_match_set_name_n  #43 (line in Coconut source)
                if -1 << 7 <= n < 0:  #43 (line in Coconut source)

                    return _coconut_tail_call_of(_tagged)(0xd0, putInt8(n))  #43 (line in Coconut source)
                else:  #43 (line in Coconut source)
                    _coconut_match_check_0 = False  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #44 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_3  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                n = _coconut_match_set_name_n  #44 (line in Coconut source)
                if -1 << 15 <= n < 0:  #44 (line in Coconut source)

                    return _coconut_tail_call_of(_tagged)(0xd1, putInt16be(n))  #44 (line in Coconut source)
                else:  #44 (line in Coconut source)
                    _coconut_match_check_0 = False  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #45 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_4  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                n = _coconut_match_set_name_n  #45 (line in Coconut source)
                if -1 << 31 <= n < 0:  #45 (line in Coconut source)

                    return _coconut_tail_call_of(_tagged)(0xd2, putInt32be(n))  #45 (line in Coconut source)
                else:  #45 (line in Coconut source)
                    _coconut_match_check_0 = False  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #46 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_5  #46 (line in Coconut source)
                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                    _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                n = _coconut_match_set_name_n  #46 (line in Coconut source)
                if -1 << 63 <= n < 0:  #46 (line in Coconut source)

                    return _coconut_tail_call_of(_tagged)(0xd3, putInt64be(n))  #46 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut_match_check_0 = False  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #47 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_6  #47 (line in Coconut source)
                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                    _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                n = _coconut_match_set_name_n  #47 (line in Coconut source)

                raise OverflowError(f"MessagePack can't hold {n}")  #48 (line in Coconut source)



        if _coconut_match_check_0 is False:  #35 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def putInt', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)




if TYPE_CHECKING:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def putWord(n: int) -> Put:  #51 (line in Coconut source)
        """putWord :: Word -> Put"""  #51 (line in Coconut source)

        if n < 1 << 7:  #54 (line in Coconut source)
            return putWord8(n)  #54 (line in Coconut source)
        if n < 1 << 8:  #55 (line in Coconut source)
            return _tagged(0xcc, putWord8(n))  #55 (line in Coconut source)
        if n < 1 << 16:  #56 (line in Coconut source)
            return _tagged(0xcd, putWord16be(n))  #56 (line in Coconut source)
        if n < 1 << 32:  #57 (line in Coconut source)
            return _tagged(0xce, putWord32be(n))  #57 (line in Coconut source)
        return _tagged(0xcf, putWord64be(n))  #58 (line in Coconut source)


#: putInt64 :: Int64 -> Put
else:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": 'int', "return": 'Put'})  #51 (line in Coconut source)
    def putWord(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
        """putWord :: Word -> Put"""  #51 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
        if not _coconut_match_check_1:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #54 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_7  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_1 = True  #54 (line in Coconut source)
            if _coconut_match_check_1:  #54 (line in Coconut source)
                n = _coconut_match_set_name_n  #54 (line in Coconut source)
                if n < 1 << 7:  #54 (line in Coconut source)

                    return _coconut_tail_call_of(putWord8)(n)  #54 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    _coconut_match_check_1 = False  #54 (line in Coconut source)

        if not _coconut_match_check_1:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #55 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_8  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_1 = True  #55 (line in Coconut source)
            if _coconut_match_check_1:  #55 (line in Coconut source)
                n = _coconut_match_set_name_n  #55 (line in Coconut source)
                if n < 1 << 8:  #55 (line in Coconut source)

                    return _coconut_tail_call_of(_tagged)(0xcc, putWord8(n))  #55 (line in Coconut source)
                else:  #55 (line in Coconut source)
                    _coconut_match_check_1 = False  #55 (line in Coconut source)

        if not _coconut_match_check_1:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #56 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_9  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_1 = True  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)
                n = _coconut_match_set_name_n  #56 (line in Coconut source)
                if n < 1 << 16:  #56 (line in Coconut source)

                    return _coconut_tail_call_of(_tagged)(0xcd, putWord16be(n))  #56 (line in Coconut source)
                else:  #56 (line in Coconut source)
                    _coconut_match_check_1 = False  #56 (line in Coconut source)

        if not _coconut_match_check_1:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #57 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_10  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_1 = True  #57 (line in Coconut source)
            if _coconut_match_check_1:  #57 (line in Coconut source)
                n = _coconut_match_set_name_n  #57 (line in Coconut source)
                if n < 1 << 32:  #57 (line in Coconut source)

                    return _coconut_tail_call_of(_tagged)(0xce, putWord32be(n))  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    _coconut_match_check_1 = False  #57 (line in Coconut source)

        if not _coconut_match_check_1:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #58 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_11  #58 (line in Coconut source)
                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                    _coconut_match_check_1 = True  #58 (line in Coconut source)
            if _coconut_match_check_1:  #58 (line in Coconut source)
                n = _coconut_match_set_name_n  #58 (line in Coconut source)

                return _coconut_tail_call_of(_tagged)(0xcf, putWord64be(n))  #58 (line in Coconut source)




        if _coconut_match_check_1 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def putWord', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




putInt64 = putInt  #62 (line in Coconut source)

#: putWord64 :: Word64 -> Put
putWord64 = putWord  #65 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def putFloat(x: float) -> Put:  #68 (line in Coconut source)
    """
    putFloat :: Float -> Put
    -- in four bytes
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(_tagged)(0xca, putFloatbe(x))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putFloat)  #68 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def putDouble(x: float) -> Put:  #76 (line in Coconut source)
    """putDouble :: Double -> Put"""  #77 (line in Coconut source)
    return _coconut_tail_call_of(_tagged)(0xcb, putDoublebe(x))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putDouble)  #76 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def _length(n: int, short: int, room: int, tags: (_coconut.typing.Tuple[_coconut.typing.Optional[int], int, int])) -> Put:  #81 (line in Coconut source)
        """
    How long something is. The short form is in the tag itself, if there's room; the tags
    are for a length in one byte (if there's one for that), two, and four.
    """  #81 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #81 (line in Coconut source)
            if _coconut.isinstance(tags, _coconut.tuple) and _coconut.len(tags) == 3:  #81 (line in Coconut source)
                pass  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(tags, tags if not _coconut.isinstance(tags, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #81 (line in Coconut source)
        if n < room:  #87 (line in Coconut source)
            return putWord8(short | n)  #87 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((tags,)))  #88 (line in Coconut source)
        _coconut_case_item_0 = tags  #88 (line in Coconut source)
        if _coconut.bool():  #88 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #88 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 3  #88 (line in Coconut source)
            tag8 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #88 (line in Coconut source)
            if n < 1 << 8 and tag8 is not None:  #88 (line in Coconut source)
                return _tagged(tag8, putWord8(n))  #89 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((tags,)))  #90 (line in Coconut source)
        _coconut_case_item_1 = tags  #90 (line in Coconut source)
        if _coconut.bool():  #90 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #90 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 3  #90 (line in Coconut source)
            tag16 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #90 (line in Coconut source)
            if n < 1 << 16:  #90 (line in Coconut source)
                return _tagged(tag16, putWord16be(n))  #90 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((tags,)))  #91 (line in Coconut source)
        if _coconut.isinstance(tags, _coconut.abc.Sequence) and _coconut.len(tags) == 3:  #91 (line in Coconut source)
            tag32 = tags[2]  # pyright: ignore[reportGeneralTypeIssues]  #91 (line in Coconut source)
            return _tagged(tag32, putWord32be(n))  #91 (line in Coconut source)


        raise _coconut.NotImplementedError  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('4 n, short, room, tags', {"n": 'int', "short": 'int', "room": 'int', "tags": '(_coconut.typing.Tuple[_coconut.typing.Optional[int], int, int])', "return": 'Put'})  #81 (line in Coconut source)
    def _length(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """
    How long something is. The short form is in the tag itself, if there's room; the tags
    are for a length in one byte (if there's one for that), two, and four.
    """  #81 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        if not _coconut_match_check_2:  #87 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("n" not in _coconut_match_kwargs) and ("short" not in _coconut_match_kwargs) and ("room" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_match_args[1]  #87 (line in Coconut source)
                _coconut_match_set_name_room = _coconut_match_args[2]  #87 (line in Coconut source)
                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                    _coconut_match_check_2 = True  #87 (line in Coconut source)
            if _coconut_match_check_2:  #87 (line in Coconut source)
                n = _coconut_match_set_name_n  #87 (line in Coconut source)
                short = _coconut_match_set_name_short  #87 (line in Coconut source)
                room = _coconut_match_set_name_room  #87 (line in Coconut source)
                if n < room:  #87 (line in Coconut source)

                    return _coconut_tail_call_of(putWord8)(short | n)  #87 (line in Coconut source)
                else:  #87 (line in Coconut source)
                    _coconut_match_check_2 = False  #87 (line in Coconut source)

        if not _coconut_match_check_2:  #88 (line in Coconut source)
            if not TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[3]) if (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 4 else -1  #88 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #88 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("n" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[0]  #88 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[3]  #88 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 3):  #88 (line in Coconut source)
                        _coconut_match_set_name_tag8 = _coconut_match_temp_12[0]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_2 = True  #88 (line in Coconut source)
                if _coconut_match_check_2:  #88 (line in Coconut source)
                    n = _coconut_match_set_name_n  #88 (line in Coconut source)
                    tag8 = _coconut_match_set_name_tag8  #88 (line in Coconut source)
                    if n < 1 << 8 and tag8 is not None:  #88 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #88 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(n, _, _, (tag8, _, _) if n < 1 << 8 and tag8 is not None)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)

                        return _coconut_tail_call_of(_tagged)(tag8, putWord8(n))  #89 (line in Coconut source)
                    else:  #88 (line in Coconut source)
                        _coconut_match_check_2 = False  #88 (line in Coconut source)
                        if not TYPE_CHECKING:  #88 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[3]) if (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 4 else -1  #88 (line in Coconut source)

        if not _coconut_match_check_2:  #90 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #90 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("n" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[0]  #90 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[3]  #90 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 3):  #90 (line in Coconut source)
                        _coconut_match_set_name_tag16 = _coconut_match_temp_13[1]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_2 = True  #90 (line in Coconut source)
                if _coconut_match_check_2:  #90 (line in Coconut source)
                    n = _coconut_match_set_name_n  #90 (line in Coconut source)
                    tag16 = _coconut_match_set_name_tag16  #90 (line in Coconut source)
                    if n < 1 << 16:  #90 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #90 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(n, _, _, (_, tag16, _) if n < 1 << 16)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #90 (line in Coconut source)

                        return _coconut_tail_call_of(_tagged)(tag16, putWord16be(n))  #90 (line in Coconut source)
                    else:  #90 (line in Coconut source)
                        _coconut_match_check_2 = False  #90 (line in Coconut source)
                        if not TYPE_CHECKING:  #90 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[3]) if (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 4 else -1  #90 (line in Coconut source)

        if not _coconut_match_check_2:  #91 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #91 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("n" not in _coconut_match_kwargs):  #91 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[0]  #91 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3]  #91 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 3):  #91 (line in Coconut source)
                        _coconut_match_set_name_tag32 = _coconut_match_temp_14[2]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_2 = True  #91 (line in Coconut source)
                if _coconut_match_check_2:  #91 (line in Coconut source)
                    n = _coconut_match_set_name_n  #91 (line in Coconut source)
                    tag32 = _coconut_match_set_name_tag32  #91 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #91 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(n, _, _, (_, _, tag32))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)

                    return _coconut_tail_call_of(_tagged)(tag32, putWord32be(n))  #91 (line in Coconut source)



        if _coconut_match_check_2 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _length', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




@_coconut_tco  #94 (line in Coconut source)
def putStr(s: str) -> Put:  #94 (line in Coconut source)
    """putStr :: Text -> Put"""  #95 (line in Coconut source)
    _coconut_where_bs_0 = s.encode("utf-8")  #99 (line in Coconut source)


    return _coconut_tail_call_of(_length(len(_coconut_where_bs_0), 0xa0, 32, (0xd9, 0xda, 0xdb)).__bind__)(  #96 (line in Coconut source)
        lambda _: putByteString(_coconut_where_bs_0))  #97 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStr)  #94 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def putBin(bs: bytes) -> Put:  #102 (line in Coconut source)
    """putBin :: ByteString -> Put"""  #103 (line in Coconut source)
    return _coconut_tail_call_of(_length(len(bs), 0, 0, (0xc4, 0xc5, 0xc6)).__bind__)(lambda _: putByteString(bs))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putBin)  #102 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def putArray(put: _coconut.typing.Callable[[_coconut_typevar_A_0], Put], xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> Put:  #107 (line in Coconut source)
    """putArray :: (a -> Put) -> Vector a -> Put"""  #108 (line in Coconut source)
    return _coconut_tail_call_of(_length(len(xs), 0x90, 16, (None, 0xdc, 0xdd)).__bind__)(lambda _: mapM_(put, xs))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putArray)  #107 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #112 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def putMap(putKey: _coconut.typing.Callable[[_coconut_typevar_A_1], Put], putValue: _coconut.typing.Callable[[_coconut_typevar_B_0], Put], xs: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0])]) -> Put:  #112 (line in Coconut source)
    """putMap :: (a -> Put) -> (b -> Put) -> Vector (a, b) -> Put"""  #113 (line in Coconut source)
    return _coconut_tail_call_of(_length(len(xs), 0x80, 16, (None, 0xde, 0xdf)).__bind__)(  #114 (line in Coconut source)
        lambda _: mapM_(  #115 (line in Coconut source)
            lambda pair: putKey(pair[0]).__bind__(lambda _: putValue(pair[1])), xs))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putMap)  #112 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def putExt(kind: int, bs: bytes) -> Put:  #121 (line in Coconut source)
    """
    putExt :: Word8 -> ByteString -> Put
    -- some bytes, and what they mean: a number that applications choose from 0 to 127
    """  #125 (line in Coconut source)
    _coconut_where_size_0 = (  #127 (line in Coconut source)
        putWord8(0xd4 + (1, 2, 4, 8, 16).index(len(bs)))  #128 (line in Coconut source)
        if len(bs) in (1, 2, 4, 8, 16)  #129 (line in Coconut source)
        else _length(len(bs), 0, 0, (0xc7, 0xc8, 0xc9)))  #130 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_size_0.__bind__(lambda _: putWord8(kind)).__bind__)(lambda _: putByteString(bs))  #126 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(putExt)  #121 (line in Coconut source)


__all__ = [  #134 (line in Coconut source)
    "putNil",  #135 (line in Coconut source)
    "putBool",  #136 (line in Coconut source)
    "putInt",  #137 (line in Coconut source)
    "putWord",  #138 (line in Coconut source)
    "putInt64",  #139 (line in Coconut source)
    "putWord64",  #140 (line in Coconut source)
    "putFloat",  #141 (line in Coconut source)
    "putDouble",  #142 (line in Coconut source)
    "putStr",  #143 (line in Coconut source)
    "putBin",  #144 (line in Coconut source)
    "putArray",  #145 (line in Coconut source)
    "putMap",  #146 (line in Coconut source)
    "putExt"]  #147 (line in Coconut source)
