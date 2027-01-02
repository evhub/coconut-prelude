#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeee65b0e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/base/serializable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
How values are written for other programs (Control.Distributed.Process.Serializable).

    x = [Just(1), {"a": (1, 2.5)}]
    decode(encode(x)) == x

In Haskell, a type that can be sent has instances of Binary and Typeable. Here,
what's written says what it is, so that whoever gets it doesn't have to know:
numbers, strs, bytes, lists, tuples, sets, mappings, data types (which go by
their modules and names, so that both programs need to have imported them),
enums, and types that define Data.Binary's __putBinary__ and
__getBinary__. Reading never imports or runs anything: something that names
anything but such a type is an error. Functions can't be sent, except as a
Closure (Control.Distributed.Process.Closure).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import enum as _enum  #17 (line in Coconut source)
import sys as _sys  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)
from decimal import Decimal as _Decimal  #20 (line in Coconut source)
from fractions import Fraction as _Fraction  #21 (line in Coconut source)

from prelude.base.classes import _is_data  #23 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #23 (line in Coconut source)
from prelude.base.instances import defines  #24 (line in Coconut source)
from prelude.base.instances import method  #24 (line in Coconut source)
from prelude.base.instances import noInstance  #24 (line in Coconut source)
from prelude.base.types import error  #25 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Left  #25 (line in Coconut source)
from prelude.base.types import Right  #25 (line in Coconut source)
from prelude.Codec.CBOR.Term import decodeTerm  #26 (line in Coconut source)
from prelude.Codec.CBOR.Term import encodeTerm  #26 (line in Coconut source)
from prelude.Codec.CBOR.Term import Term  #26 (line in Coconut source)
from prelude.Codec.CBOR.Term import TTagged  #26 (line in Coconut source)
from prelude.Data.Binary.Get import runGet  #27 (line in Coconut source)
from prelude.Data.Binary.Put import runPut  #28 (line in Coconut source)
from prelude.Data.Typeable import cast as _cast  #29 (line in Coconut source)
from prelude.util import type_parts  #30 (line in Coconut source)
from prelude.util import unalias  #30 (line in Coconut source)


# (CBOR's first come, first served tags; there's no need for these to be registered)
_TUPLE, _SET, _MAPPING, _DATA, _NUMBER, _ENUM, _BINARY, _FRACTION, _DECIMAL = range(80000, 80009)  #34 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #39 (line in Coconut source)
    """
    encode :: Binary a => a -> ByteString
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(encodeTerm)(_term(x))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #39 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def _term(x: T.Any) -> Term:  #46 (line in Coconut source)

        _coconut_case_x_0 = x  #48 (line in Coconut source)
        if _coconut_case_x_0 is None or type(_coconut_case_x_0) in (bool, int, float, str, bytes):  #48 (line in Coconut source)
            return _coconut_case_x_0  #48 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #49 (line in Coconut source)
        if type(_coconut_case_x_1) is list:  #49 (line in Coconut source)
            return list(map(_term, _coconut_case_x_1))  #49 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #50 (line in Coconut source)
        if type(_coconut_case_x_2) is tuple:  #50 (line in Coconut source)
            return TTagged(_TUPLE, list(map(_term, _coconut_case_x_2)))  #50 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #51 (line in Coconut source)
        if (defines)(_coconut_case_x_3, "__putBinary__"):  #51 (line in Coconut source)
            return TTagged(_BINARY, [_name(type(_coconut_case_x_3)), runPut(method(_coconut_case_x_3, "__putBinary__")())])  #52 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #53 (line in Coconut source)
        if (_is_data)(_coconut_case_x_4):  #53 (line in Coconut source)
            return TTagged(  #53 (line in Coconut source)
                _DATA, [_name(type(_coconut_case_x_4)), *map(_term, tuple.__iter__(_coconut_case_x_4))])  #54 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_enum.Enum, _coconut.typing.cast(_enum.Enum, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #56 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #56 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #56 (line in Coconut source)
            return TTagged(_ENUM, [_name(type(_coconut_case_x_5)), _coconut_case_x_5.name])  #56 (line in Coconut source)
        if _coconut.isinstance(x, int):  #57 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #57 (line in Coconut source)
            return TTagged(_NUMBER, [_name(type(_coconut_case_x_6)), int(_coconut_case_x_6)])  #57 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #58 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #58 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #58 (line in Coconut source)
            return TTagged(_FRACTION, [_coconut_case_x_7.numerator, _coconut_case_x_7.denominator])  #58 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_Decimal, _coconut.typing.cast(_Decimal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #59 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #59 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #59 (line in Coconut source)
            return TTagged(_DECIMAL, str(_coconut_case_x_8))  #59 (line in Coconut source)
        _coconut_case_item_0 = x  #60 (line in Coconut source)
        if _coconut.bool():  #60 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #60 (line in Coconut source)
            return TTagged(_SET, list(map(_term, _coconut_case_x_9)))  #60 (line in Coconut source)
        _coconut_case_item_1 = x  #61 (line in Coconut source)
        if _coconut.bool():  #61 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #61 (line in Coconut source)
            return TTagged(_MAPPING, [_term(y) for pair in _coconut_case_x_10.items() for y in pair])  #62 (line in Coconut source)
        _coconut_case_x_11 = _coconut_sentinel  #63 (line in Coconut source)
        return noInstance("Serializable", _coconut_case_x_11)  #63 (line in Coconut source)


else:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Term'})  #46 (line in Coconut source)
    def _term(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
        if not _coconut_match_check_0:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #48 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #48 (line in Coconut source)
                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                    _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                x = _coconut_match_set_name_x  #48 (line in Coconut source)
                if x is None or type(x) in (bool, int, float, str, bytes):  #48 (line in Coconut source)

                    return x  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut_match_check_0 = False  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #49 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                x = _coconut_match_set_name_x  #49 (line in Coconut source)
                if type(x) is list:  #49 (line in Coconut source)

                    return list(map(_term, x))  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut_match_check_0 = False  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #50 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                x = _coconut_match_set_name_x  #50 (line in Coconut source)
                if type(x) is tuple:  #50 (line in Coconut source)

                    return _coconut_tail_call_of(TTagged)(_TUPLE, list(map(_term, x)))  #50 (line in Coconut source)
                else:  #50 (line in Coconut source)
                    _coconut_match_check_0 = False  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #51 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                x = _coconut_match_set_name_x  #51 (line in Coconut source)
                if (defines)(x, "__putBinary__"):  #51 (line in Coconut source)

                    return _coconut_tail_call_of(TTagged)(_BINARY, [_name(type(x)), runPut(method(x, "__putBinary__")())])  #52 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut_match_check_0 = False  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #53 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                x = _coconut_match_set_name_x  #53 (line in Coconut source)
                if (_is_data)(x):  #53 (line in Coconut source)

                    return _coconut_tail_call_of(TTagged)(  #53 (line in Coconut source)
                        _DATA, [_name(type(x)), *map(_term, tuple.__iter__(x))])  #54 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut_match_check_0 = False  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #56 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, _enum.Enum):  #56 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #56 (line in Coconut source)
                    if not _coconut_match_kwargs:  #56 (line in Coconut source)
                        _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                x = _coconut_match_set_name_x  #56 (line in Coconut source)

                return _coconut_tail_call_of(TTagged)(_ENUM, [_name(type(x)), x.name])  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #57 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_6, int):  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #57 (line in Coconut source)
                    if not _coconut_match_kwargs:  #57 (line in Coconut source)
                        _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)

                return _coconut_tail_call_of(TTagged)(_NUMBER, [_name(type(x)), int(x)])  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #58 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, _Fraction):  #58 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #58 (line in Coconut source)
                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                        _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                x = _coconut_match_set_name_x  #58 (line in Coconut source)

                return _coconut_tail_call_of(TTagged)(_FRACTION, [x.numerator, x.denominator])  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #59 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, _Decimal):  #59 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #59 (line in Coconut source)
                    if not _coconut_match_kwargs:  #59 (line in Coconut source)
                        _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                x = _coconut_match_set_name_x  #59 (line in Coconut source)

                return _coconut_tail_call_of(TTagged)(_DECIMAL, str(x))  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #60 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_9, (set, frozenset)):  #60 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #60 (line in Coconut source)
                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                        _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                x = _coconut_match_set_name_x  #60 (line in Coconut source)

                return _coconut_tail_call_of(TTagged)(_SET, list(map(_term, x)))  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #61 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_10, (dict, frozendict)):  #61 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #61 (line in Coconut source)
                    if not _coconut_match_kwargs:  #61 (line in Coconut source)
                        _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)

                return _coconut_tail_call_of(TTagged)(_MAPPING, [_term(y) for pair in x.items() for y in pair])  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #63 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                x = _coconut_match_set_name_x  #63 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Serializable", x)  #63 (line in Coconut source)



        if _coconut_match_check_0 is False:  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _term', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




def module_name(module: str) -> str:  #66 (line in Coconut source)
    """A module's name, also for the one that's being run, which is called something else then."""  #67 (line in Coconut source)
    spec = getattr(_sys.modules.get("__main__"), "__spec__", None)  #68 (line in Coconut source)
    return spec.name if module == "__main__" and spec is not None else module  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(module_name)  #66 (line in Coconut source)


def _name(cls: type) -> str:  #72 (line in Coconut source)
    """What a type is called, if it can be found by that."""  #73 (line in Coconut source)
    name = f"{module_name(cls.__module__)}:{cls.__qualname__}"  #74 (line in Coconut source)
    if _named(name) is not cls:  #75 (line in Coconut source)
        raise TypeError(  #76 (line in Coconut source)
            f"can't send a {cls.__qualname__}: it isn't in its module, {cls.__module__}")  #77 (line in Coconut source)
    return name  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #72 (line in Coconut source)


def _named(name: str) -> T.Any:  #82 (line in Coconut source)
    """What has a name in a module that has already been imported."""  #83 (line in Coconut source)
    module, _, path = name.partition(":")  #84 (line in Coconut source)
    main = module_name("__main__") == module  #85 (line in Coconut source)
    found = _sys.modules.get("__main__" if main else module)  #86 (line in Coconut source)
    return reduce((lambda x, part: getattr(x, part, None)), path.split("."), found)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def decode(bs: bytes) -> T.Any:  #90 (line in Coconut source)
    """
    decode :: Binary a => ByteString -> a
    """  #93 (line in Coconut source)
    _coconut_case_match_to_0 = decodeTerm(bs)  #94 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #95 (line in Coconut source)
    if TYPE_CHECKING:  #95 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #95 (line in Coconut source)
        _coconut_match_set_name_term = _coconut.unmatched  #95 (line in Coconut source)
        term = _coconut.unmatched  #95 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #95 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #95 (line in Coconut source)
            _coconut_match_set_name_term = _coconut_match_temp_12[0]  #95 (line in Coconut source)
            _coconut_case_match_check_0 = True  #95 (line in Coconut source)
    if _coconut_case_match_check_0:  #95 (line in Coconut source)
        term = _coconut_match_set_name_term  #95 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #95 (line in Coconut source)
        return _coconut_tail_call_of(_value)(term)  #96 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #97 (line in Coconut source)
            _coconut_match_set_name_message = _coconut.unmatched  #97 (line in Coconut source)
            message = _coconut.unmatched  #97 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #97 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #97 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_13[0]  #97 (line in Coconut source)
                _coconut_case_match_check_0 = True  #97 (line in Coconut source)
        if _coconut_case_match_check_0:  #97 (line in Coconut source)
            message = _coconut_match_set_name_message  #97 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #97 (line in Coconut source)
            return _coconut_tail_call_of(error)("decode: " + message)  #98 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #94 (line in Coconut source)
        if TYPE_CHECKING:  #94 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #94 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #94 (line in Coconut source)
                _coconut.match_already_handled()  #94 (line in Coconut source)
            else:  #94 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #94 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #90 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def _value(term: Term) -> T.Any:  #101 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        if _coconut.isinstance(term, list):  #103 (line in Coconut source)
            _coconut_case_x_12 = term  #103 (line in Coconut source)
            return list(map(_value, _coconut_case_x_12))  #103 (line in Coconut source)
        if _coconut.isinstance(term, TTagged) and _coconut.bool():  #104 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[0]  #104 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[1]  #104 (line in Coconut source)
            return tuple(map(_value, _coconut_case_xs_0))  #104 (line in Coconut source)
        if _coconut.isinstance(term, TTagged) and _coconut.bool():  #105 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[0]  #105 (line in Coconut source)
            _coconut_case_xs_1 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[1]  #105 (line in Coconut source)
            return frozenset(map(_value, _coconut_case_xs_1))  #105 (line in Coconut source)
        if _coconut.isinstance(term, TTagged) and _coconut.bool():  #106 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[0]  #106 (line in Coconut source)
            _coconut_case_xs_2 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[1]  #106 (line in Coconut source)
            return frozendict(groupsof(2, map(_value, _coconut_case_xs_2)))  #106 (line in Coconut source)
        if _coconut.isinstance(term, TTagged) and _coconut.bool():  #107 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[0]  #107 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[1]  #107 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #107 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) >= 1  #107 (line in Coconut source)
            _coconut_case_name_0 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)
            fields = _coconut.list(_coconut_case_item_6)[1:]  #107 (line in Coconut source)
            return _data(_coconut_case_name_0, list(map(_value, fields)))  #107 (line in Coconut source)
        if _coconut.isinstance(term, TTagged) and _coconut.bool():  #108 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[0]  #108 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[1]  #108 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #108 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #108 (line in Coconut source)
            _coconut_case_name_1 = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            member = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            return _class(_coconut_case_name_1, _enum.Enum)[member]  #108 (line in Coconut source)
        if _coconut.isinstance(term, TTagged) and _coconut.bool():  #109 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[0]  #109 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[1]  #109 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #109 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  #109 (line in Coconut source)
            _coconut_case_name_2 = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)
            _coconut_case_n_0 = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)
            return _class(_coconut_case_name_2, int)(_coconut_case_n_0)  #109 (line in Coconut source)
        if _coconut.isinstance(term, TTagged) and _coconut.bool():  #110 (line in Coconut source)
            _coconut_case_item_11 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[0]  #110 (line in Coconut source)
            _coconut_case_item_12 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[1]  #110 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #110 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 2  #110 (line in Coconut source)
            _coconut_case_name_3 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
            bs = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
            return _read(_class(_coconut_case_name_3, object), bs)  #110 (line in Coconut source)
        if _coconut.isinstance(term, TTagged) and _coconut.bool():  #111 (line in Coconut source)
            _coconut_case_item_13 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[0]  #111 (line in Coconut source)
            _coconut_case_item_14 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[1]  #111 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_14, (_coconut.str, _coconut.bytes))  #111 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_14) == 2  #111 (line in Coconut source)
            _coconut_case_n_1 = _coconut_case_item_14[0]  # pyright: ignore[reportGeneralTypeIssues]  #111 (line in Coconut source)
            d = _coconut_case_item_14[1]  # pyright: ignore[reportGeneralTypeIssues]  #111 (line in Coconut source)
            return _Fraction(_coconut_case_n_1, d)  #111 (line in Coconut source)
        if _coconut.isinstance(term, TTagged) and _coconut.bool():  #112 (line in Coconut source)
            s = _coconut_sentinel  #112 (line in Coconut source)
            _coconut_case_item_15 = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[0]  #112 (line in Coconut source)
            return _Decimal(s)  #112 (line in Coconut source)
        if _coconut.isinstance(term, TTagged):  #113 (line in Coconut source)
            tag = _coconut.data_fields_tuple(_coconut.fields_of(TTagged)(term))[0]  #113 (line in Coconut source)
            return error(f"decode: there's no value with the tag {tag}")  #113 (line in Coconut source)
        _coconut_case_x_13 = term  #114 (line in Coconut source)
        return _coconut_case_x_13  #114 (line in Coconut source)


else:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    @_coconut_match_params('1 term', {"term": 'Term', "return": 'T.Any'})  #101 (line in Coconut source)
    def _value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #101 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #101 (line in Coconut source)
        if not TYPE_CHECKING:  #101 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_sentinel  #101 (line in Coconut source)
        if not _coconut_match_check_1:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #103 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_15, list):  #103 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #103 (line in Coconut source)
                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                        _coconut_match_check_1 = True  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                x = _coconut_match_set_name_x  #103 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #103 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #103 (line in Coconut source)

                return list(map(_value, x))  #103 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            if not TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TTagged if TYPE_CHECKING or _coconut_type(TTagged) is _coconut_type else _coconut_checkable(TTagged))) if _coconut_match_args_len == 1 else False  #104 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #104 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
                if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #104 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, TTagged if TYPE_CHECKING or _coconut_type(TTagged) is _coconut_type else _coconut_checkable(TTagged))):  #104 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_16, TTagged, 'TTagged', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_14[0] == _TUPLE):  #104 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_14[1]  #104 (line in Coconut source)
                            if not _coconut_match_kwargs:  #104 (line in Coconut source)
                                _coconut_match_check_1 = True  #104 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #104 (line in Coconut source)
                            _coconut_match_check_1 = None  #104 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_16, TTagged, 'TTagged', 2, ())  #104 (line in Coconut source)
                if _coconut_match_check_1:  #104 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #104 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #104 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #104 (line in Coconut source)

                    return tuple(map(_value, xs))  #104 (line in Coconut source)

        if not _coconut_match_check_1:  #105 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #105 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
                if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #105 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_17, TTagged if TYPE_CHECKING or _coconut_type(TTagged) is _coconut_type else _coconut_checkable(TTagged))):  #105 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, TTagged, 'TTagged', 2) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_17 else _coconut_match_temp_17  # type: _coconut_matched_fields  #105 (line in Coconut source)
                        if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_18[0] == _SET):  #105 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_18[1]  #105 (line in Coconut source)
                            if not _coconut_match_kwargs:  #105 (line in Coconut source)
                                _coconut_match_check_1 = True  #105 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #105 (line in Coconut source)
                            _coconut_match_check_1 = None  #105 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_17, TTagged, 'TTagged', 2, ())  #105 (line in Coconut source)
                if _coconut_match_check_1:  #105 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #105 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #105 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #105 (line in Coconut source)

                    return frozenset(map(_value, xs))  #105 (line in Coconut source)

        if not _coconut_match_check_1:  #106 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
                if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #106 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_19, TTagged if TYPE_CHECKING or _coconut_type(TTagged) is _coconut_type else _coconut_checkable(TTagged))):  #106 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, TTagged, 'TTagged', 2) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_19 else _coconut_match_temp_19  # type: _coconut_matched_fields  #106 (line in Coconut source)
                        if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_20[0] == _MAPPING):  #106 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_20[1]  #106 (line in Coconut source)
                            if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                _coconut_match_check_1 = True  #106 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #106 (line in Coconut source)
                            _coconut_match_check_1 = None  #106 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_19, TTagged, 'TTagged', 2, ())  #106 (line in Coconut source)
                if _coconut_match_check_1:  #106 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #106 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #106 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #106 (line in Coconut source)

                    return _coconut_tail_call_of(frozendict)(groupsof(2, map(_value, xs)))  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #107 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
                if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #107 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_21, TTagged if TYPE_CHECKING or _coconut_type(TTagged) is _coconut_type else _coconut_checkable(TTagged))):  #107 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, TTagged, 'TTagged', 2) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_21 else _coconut_match_temp_21  # type: _coconut_matched_fields  #107 (line in Coconut source)
                        if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_22[0] == _DATA):  #107 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_temp_22[1]  #107 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_23) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0)):  #107 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_23), _coconut_match_temp_23)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_23) is not _coconut.list else _coconut_match_temp_23  #107 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_24) >= 1:  #107 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_24[0]  #107 (line in Coconut source)
                                    _coconut_match_temp_25 = _coconut_match_temp_24[1:]  #107 (line in Coconut source)
                                    _coconut_match_set_name_fields = _coconut_match_temp_25  #107 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                        _coconut_match_check_1 = True  #107 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #107 (line in Coconut source)
                            _coconut_match_check_1 = None  #107 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_21, TTagged, 'TTagged', 2, ())  #107 (line in Coconut source)
                if _coconut_match_check_1:  #107 (line in Coconut source)
                    name = _coconut_match_set_name_name  #107 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #107 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #107 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #107 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types))):  #107 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TTagged(==_DATA, (name, *fields)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)

                    return _coconut_tail_call_of(_data)(name, list(map(_value, fields)))  #107 (line in Coconut source)

        if not _coconut_match_check_1:  #108 (line in Coconut source)
            if not TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], TTagged if TYPE_CHECKING or _coconut_type(TTagged) is _coconut_type else _coconut_checkable(TTagged))) if _coconut_match_args_len == 1 else False  #108 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #108 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
                if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #108 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, TTagged if TYPE_CHECKING or _coconut_type(TTagged) is _coconut_type else _coconut_checkable(TTagged))):  #108 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, TTagged, 'TTagged', 2) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_26 else _coconut_match_temp_26  # type: _coconut_matched_fields  #108 (line in Coconut source)
                        if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_27[0] == _ENUM):  #108 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_temp_27[1]  #108 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) == 2):  #108 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_28[0]  #108 (line in Coconut source)
                                _coconut_match_set_name_member = _coconut_match_temp_28[1]  #108 (line in Coconut source)
                                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                    _coconut_match_check_1 = True  #108 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #108 (line in Coconut source)
                            _coconut_match_check_1 = None  #108 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_26, TTagged, 'TTagged', 2, ())  #108 (line in Coconut source)
                if _coconut_match_check_1:  #108 (line in Coconut source)
                    name = _coconut_match_set_name_name  #108 (line in Coconut source)
                    member = _coconut_match_set_name_member  #108 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #108 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #108 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #108 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TTagged(==_ENUM, (name, member)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)

                    return _class(name, _enum.Enum)[member]  #108 (line in Coconut source)

        if not _coconut_match_check_1:  #109 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #109 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
                if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #109 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_29, TTagged if TYPE_CHECKING or _coconut_type(TTagged) is _coconut_type else _coconut_checkable(TTagged))):  #109 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, TTagged, 'TTagged', 2) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_29 else _coconut_match_temp_29  # type: _coconut_matched_fields  #109 (line in Coconut source)
                        if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_30[0] == _NUMBER):  #109 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_temp_30[1]  #109 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 2):  #109 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_31[0]  #109 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_31[1]  #109 (line in Coconut source)
                                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                    _coconut_match_check_1 = True  #109 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #109 (line in Coconut source)
                            _coconut_match_check_1 = None  #109 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_29, TTagged, 'TTagged', 2, ())  #109 (line in Coconut source)
                if _coconut_match_check_1:  #109 (line in Coconut source)
                    name = _coconut_match_set_name_name  #109 (line in Coconut source)
                    n = _coconut_match_set_name_n  #109 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #109 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #109 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #109 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TTagged(==_NUMBER, (name, n)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)

                    return _coconut_tail_call_of(_class(name, int))(n)  #109 (line in Coconut source)

        if not _coconut_match_check_1:  #110 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
                if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #110 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_32, TTagged if TYPE_CHECKING or _coconut_type(TTagged) is _coconut_type else _coconut_checkable(TTagged))):  #110 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, TTagged, 'TTagged', 2) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_32 else _coconut_match_temp_32  # type: _coconut_matched_fields  #110 (line in Coconut source)
                        if (_coconut_match_temp_33 is not None) and (_coconut_match_temp_33[0] == _BINARY):  #110 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_33[1]  #110 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 2):  #110 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_34[0]  #110 (line in Coconut source)
                                _coconut_match_set_name_bs = _coconut_match_temp_34[1]  #110 (line in Coconut source)
                                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                    _coconut_match_check_1 = True  #110 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #110 (line in Coconut source)
                            _coconut_match_check_1 = None  #110 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_32, TTagged, 'TTagged', 2, ())  #110 (line in Coconut source)
                if _coconut_match_check_1:  #110 (line in Coconut source)
                    name = _coconut_match_set_name_name  #110 (line in Coconut source)
                    bs = _coconut_match_set_name_bs  #110 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #110 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #110 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #110 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TTagged(==_BINARY, (name, bs)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #110 (line in Coconut source)

                    return _coconut_tail_call_of(_read)(_class(name, object), bs)  #110 (line in Coconut source)

        if not _coconut_match_check_1:  #111 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #111 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
                if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #111 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_35, TTagged if TYPE_CHECKING or _coconut_type(TTagged) is _coconut_type else _coconut_checkable(TTagged))):  #111 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, TTagged, 'TTagged', 2) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_35 else _coconut_match_temp_35  # type: _coconut_matched_fields  #111 (line in Coconut source)
                        if (_coconut_match_temp_36 is not None) and (_coconut_match_temp_36[0] == _FRACTION):  #111 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_temp_36[1]  #111 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_37, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_37) == 2):  #111 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_37[0]  #111 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_37[1]  #111 (line in Coconut source)
                                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                    _coconut_match_check_1 = True  #111 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #111 (line in Coconut source)
                            _coconut_match_check_1 = None  #111 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_35, TTagged, 'TTagged', 2, ())  #111 (line in Coconut source)
                if _coconut_match_check_1:  #111 (line in Coconut source)
                    n = _coconut_match_set_name_n  #111 (line in Coconut source)
                    d = _coconut_match_set_name_d  #111 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #111 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #111 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #111 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TTagged(==_FRACTION, (n, d)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #111 (line in Coconut source)

                    return _coconut_tail_call_of(_Fraction)(n, d)  #111 (line in Coconut source)

        if not _coconut_match_check_1:  #112 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #112 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
                if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #112 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_38, TTagged if TYPE_CHECKING or _coconut_type(TTagged) is _coconut_type else _coconut_checkable(TTagged))):  #112 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, TTagged, 'TTagged', 2) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_38 else _coconut_match_temp_38  # type: _coconut_matched_fields  #112 (line in Coconut source)
                        if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_39[0] == _DECIMAL):  #112 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_39[1]  #112 (line in Coconut source)
                            if not _coconut_match_kwargs:  #112 (line in Coconut source)
                                _coconut_match_check_1 = True  #112 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #112 (line in Coconut source)
                            _coconut_match_check_1 = None  #112 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_38, TTagged, 'TTagged', 2, ())  #112 (line in Coconut source)
                if _coconut_match_check_1:  #112 (line in Coconut source)
                    s = _coconut_match_set_name_s  #112 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #112 (line in Coconut source)
                        s, = _coconut_match_iterators_0.finish((0,), s)  #112 (line in Coconut source)

                    return _coconut_tail_call_of(_Decimal)(s)  #112 (line in Coconut source)

        if not _coconut_match_check_1:  #113 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
                if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #113 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_40, TTagged if TYPE_CHECKING or _coconut_type(TTagged) is _coconut_type else _coconut_checkable(TTagged))):  #113 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, TTagged, 'TTagged', 2) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_40 else _coconut_match_temp_40  # type: _coconut_matched_fields  #113 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #113 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_41[0]  #113 (line in Coconut source)
                            if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                _coconut_match_check_1 = True  #113 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #113 (line in Coconut source)
                            _coconut_match_check_1 = None  #113 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_40, TTagged, 'TTagged', 2, ())  #113 (line in Coconut source)
                if _coconut_match_check_1:  #113 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #113 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #113 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #113 (line in Coconut source)

                    return _coconut_tail_call_of(error)(f"decode: there's no value with the tag {tag}")  #113 (line in Coconut source)

        if not _coconut_match_check_1:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #114 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_42  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #114 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #114 (line in Coconut source)

                return x  #114 (line in Coconut source)



        if not _coconut_match_check_1:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _value', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #101 (line in Coconut source)




@_coconut_tco  #117 (line in Coconut source)
def _class(name: str, base: type) -> T.Any:  #117 (line in Coconut source)
    cls = _named(name)  #118 (line in Coconut source)
    if not (_coconut.isinstance)(cls, type) or not (issubclass)(cls, base):  #119 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"decode: there's no type {name} (has its module been imported?)")  #120 (line in Coconut source)
    return cls  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_class)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _data(name: str, fields: T.List[T.Any]) -> T.Any:  #124 (line in Coconut source)
    cls = _class(name, tuple)  #125 (line in Coconut source)
    if cls is tuple or len(getattr(cls, "_fields", ())) != len(fields):  #126 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"decode: {name} doesn't have {len(fields)} fields")  #127 (line in Coconut source)
    return makedata(cls, *fields)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _read(cls: type, bs: bytes) -> T.Any:  #131 (line in Coconut source)
    if not (hasattr)(cls, "__getBinary__"):  #132 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"decode: {cls.__qualname__} doesn't define __getBinary__")  #133 (line in Coconut source)
    return _coconut_tail_call_of(runGet)(T.cast(T.Any, cls).__getBinary__(), bs)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #131 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def fits(tp: T.Any, x: T.Any) -> bool:  #137 (line in Coconut source)
    """
    Whether x is a tp, which in Haskell is whether their fingerprints are the
    same. A constructor is a type too: a union Request with a variant Ping has
    values that fit both.
    """  #142 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(unalias(tp))  #144 (line in Coconut source)


    return _coconut_tail_call_of(_fits)(x, tp, _coconut_where_origin_0, _coconut_where_args_0)  #143 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fits)  #137 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    def _fits(x: T.Any, tp: T.Any, origin: T.Any, args: _coconut.typing.Sequence[T.Any]) -> bool:  #147 (line in Coconut source)

        _coconut_case_origin_0 = origin  #149 (line in Coconut source)
        if _coconut_case_origin_0 in (T.Any, object):  #149 (line in Coconut source)
            return True  #149 (line in Coconut source)
        # (Unit, unlike any tuple)
        _coconut_case_item_16 = origin  #151 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #151 (line in Coconut source)
        _coconut_case_item_17 = args  #151 (line in Coconut source)
        if _coconut.bool():  #151 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_17, (_coconut.str, _coconut.bytes))  #151 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) == 0  #151 (line in Coconut source)
            _coconut_case_x_14 = x  #151 (line in Coconut source)
            _coconut_case_tp_0 = tp  #151 (line in Coconut source)
            if _coconut_case_tp_0 not in (tuple, T.Tuple):  #151 (line in Coconut source)
                return _coconut_case_x_14 == ()  #151 (line in Coconut source)
        _coconut_case_x_15 = x  #152 (line in Coconut source)
        _coconut_case_origin_1 = origin  #152 (line in Coconut source)
        if _is_union(_coconut_case_origin_1) and args:  #152 (line in Coconut source)
            return any(  #152 (line in Coconut source)
                (fits(arg, _coconut_case_x_15) for arg in args))  #153 (line in Coconut source)
        _coconut_case_x_16 = x  #155 (line in Coconut source)
        _coconut_case_tp_1 = tp  #155 (line in Coconut source)
        _coconut_case_origin_2 = origin  #155 (line in Coconut source)
        if (_is_data)(_coconut_case_x_16) and not (_is_plain_tuple)(_coconut_case_x_16) and (_coconut.isinstance)(_coconut_case_origin_2, type):  #160 (line in Coconut source)
            return ((isinstance)(_coconut_case_x_16, _coconut_case_origin_2) and (_coconut_case_tp_1 is _coconut_case_origin_2 or (isinstance)(_cast(_coconut_case_tp_1, _coconut_case_x_16), Just)))  #162 (line in Coconut source)
        _coconut_case_x_17 = _coconut_sentinel  #164 (line in Coconut source)
        return (isinstance)(_cast(tp, _coconut_case_x_17), Just)  #164 (line in Coconut source)


else:  #147 (line in Coconut source)
    @_coconut_match_params('0 x, tp, origin, args', {"x": 'T.Any', "tp": 'T.Any', "origin": 'T.Any', "args": '_coconut.typing.Sequence[T.Any]', "return": 'bool'})  #147 (line in Coconut source)
    def _fits(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #147 (line in Coconut source)
        if not _coconut_match_check_2:  #149 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #149 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[2]  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_2 = True  #149 (line in Coconut source)
            if _coconut_match_check_2:  #149 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #149 (line in Coconut source)
                if origin in (T.Any, object):  #149 (line in Coconut source)

                    return True  #149 (line in Coconut source)

                else:  #149 (line in Coconut source)
                    _coconut_match_check_2 = False  #149 (line in Coconut source)

        if not _coconut_match_check_2:  #151 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #151 (line in Coconut source)
                if _coconut_match_args[2] == tuple:  #151 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #151 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[1]  #151 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[3]  #151 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_43, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_43) == 0):  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_2 = True  #151 (line in Coconut source)
            if _coconut_match_check_2:  #151 (line in Coconut source)
                x = _coconut_match_set_name_x  #151 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #151 (line in Coconut source)
                if tp not in (tuple, T.Tuple):  #151 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #151 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, tp, ==tuple, () if tp not in (tuple, T.Tuple))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #151 (line in Coconut source)

                    return x == ()  #151 (line in Coconut source)
                else:  #151 (line in Coconut source)
                    _coconut_match_check_2 = False  #151 (line in Coconut source)

        if not _coconut_match_check_2:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("args" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #152 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("origin")  #152 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("args")  #152 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_44  #152 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_45  #152 (line in Coconut source)
                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                    _coconut_match_check_2 = True  #152 (line in Coconut source)
            if _coconut_match_check_2:  #152 (line in Coconut source)
                x = _coconut_match_set_name_x  #152 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #152 (line in Coconut source)
                args = _coconut_match_set_name_args  #152 (line in Coconut source)
                if _is_union(origin) and args:  #152 (line in Coconut source)

                    return any(  #152 (line in Coconut source)
                        (fits(arg, x) for arg in args))  #153 (line in Coconut source)
                else:  #152 (line in Coconut source)
                    _coconut_match_check_2 = False  #152 (line in Coconut source)

        if not _coconut_match_check_2:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #155 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #155 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[2]  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_2 = True  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)
                x = _coconut_match_set_name_x  #155 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #155 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #155 (line in Coconut source)
                if (_is_data)(x) and not (_is_plain_tuple)(x) and (_coconut.isinstance)(origin, type):  #160 (line in Coconut source)

                    return ((isinstance)(x, origin) and (tp is origin or (isinstance)(_cast(tp, x), Just)))  #162 (line in Coconut source)
                else:  #160 (line in Coconut source)
                    _coconut_match_check_2 = False  #155 (line in Coconut source)

        if not _coconut_match_check_2:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #164 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_2 = True  #164 (line in Coconut source)
            if _coconut_match_check_2:  #164 (line in Coconut source)
                x = _coconut_match_set_name_x  #164 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #164 (line in Coconut source)

                return (isinstance)(_cast(tp, x), Just)  #164 (line in Coconut source)



        if _coconut_match_check_2 is False:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fits', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)




def _is_union(origin: T.Any) -> bool:  #167 (line in Coconut source)
    return origin is T.Union or getattr(origin, "__name__", "") == "UnionType"  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_union)  #167 (line in Coconut source)


__all__ = ["encode", "decode", "fits", "module_name"]  #171 (line in Coconut source)
