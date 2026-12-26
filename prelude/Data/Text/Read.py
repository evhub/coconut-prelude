#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1d697905

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Text/Read.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Text.Read: reading numbers from the start of a Text. A Reader
returns Right((value, rest)) or Left(error message).

    decimal("42 apples") == Right((42, " apples"))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
import re as _re  #9 (line in Coconut source)

from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    Reader = _coconut.TypeAliasType("Reader", '_coconut.typing.Callable[[str], Either[str, (_coconut.typing.Tuple[T.Any, str])]]')  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    Reader = _coconut_type_alias('Reader', '_coconut.typing.Callable[[str], Either[str, (_coconut.typing.Tuple[T.Any, str])]]', _coconut.globals())  #14 (line in Coconut source)


_digits = _re.compile(r"[0-9]+")  #16 (line in Coconut source)
_hex_digits = _re.compile(r"[0-9a-fA-F]+")  #17 (line in Coconut source)
_rational = _re.compile(r"[+-]?[0-9]+(\.[0-9]+)?([eE][+-]?[0-9]+)?")  #18 (line in Coconut source)


@_coconut_tco  #21 (line in Coconut source)
def _read_match(  #21 (line in Coconut source)
    pattern: _re.Pattern,  #22 (line in Coconut source)
    convert: _coconut.typing.Callable[[str], T.Any],  #23 (line in Coconut source)
    expected: str,  #24 (line in Coconut source)
    t: str  #25 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[T.Any, str])]:  #26 (line in Coconut source)
    _coconut_where_m_0 = pattern.match(t)  #32 (line in Coconut source)


    if _coconut_where_m_0 is None:  #28 (line in Coconut source)
        return _coconut_tail_call_of(Left)("input does not start with " + expected)  #28 (line in Coconut source)
    return _coconut_tail_call_of(Right)((convert(_coconut_where_m_0.group()), t[_coconut_where_m_0.end():]))  #30 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_match)  #21 (line in Coconut source)


def _reader(pattern: _re.Pattern, convert: _coconut.typing.Callable[[str], T.Any], expected: str) -> Reader:  #35 (line in Coconut source)
    return _coconut_partial(_read_match, pattern, convert, expected)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reader)  #35 (line in Coconut source)


_hexadecimal = _reader(_hex_digits, _coconut_complex_partial(int, {1: 16}, 2, ()), "a hexadecimal digit")  #39 (line in Coconut source)

#: decimal :: Integral a => Reader a
#: -- reads a non-negative decimal integer
decimal: Reader = _reader(_digits, int, "a digit")  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)

#: hexadecimal :: Integral a => Reader a
#: -- reads a non-negative hexadecimal integer, which can start with "0x"
hexadecimal: Reader = lambda t: _hexadecimal(t[2:] if t[:2] in ("0x", "0X") else t)  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)

#: rational :: Fractional a => Reader a
#: -- reads a decimal number with an optional sign, fraction, and exponent
rational: Reader = _reader(_rational, float, "a digit")  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)

#: double :: Reader Double
double: Reader = rational  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


if TYPE_CHECKING:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def _signed(reader: Reader, t: str) -> Either[str, (_coconut.typing.Tuple[T.Any, str])]:  #57 (line in Coconut source)

        _coconut_case_item_0 = t  #59 (line in Coconut source)
        if _coconut.bool():  #59 (line in Coconut source)
            _coconut_case_rest_0 = _coconut_sentinel  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((-x, more)) for [x, more] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #59 (line in Coconut source)
            else:  #59 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #59 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)
                    if TYPE_CHECKING:  #59 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #59 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_sentinel  #59 (line in Coconut source)
                        x = _coconut_sentinel  #59 (line in Coconut source)
                        more = _coconut_sentinel  #59 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #59 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, more))', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #59 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #59 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, more))', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #59 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut_match_temp_0[1]  #59 (line in Coconut source)
                    if _coconut_match_kwargs:  #59 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, more))', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
                    x = _coconut_match_set_name_x  #59 (line in Coconut source)
                    more = _coconut_match_set_name_more  #59 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #59 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, more))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #59 (line in Coconut source)
                    return (-x, more)  #59 (line in Coconut source)

            return (fmap)(((lambda _coconut_lambda_arg_0: ([((-x, more)) for [x, more] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), reader(_coconut_case_rest_0))  #59 (line in Coconut source)
        _coconut_case_item_1 = t  #60 (line in Coconut source)
        if _coconut.bool():  #60 (line in Coconut source)
            _coconut_case_rest_1 = _coconut_sentinel  #60 (line in Coconut source)
            return reader(_coconut_case_rest_1)  #60 (line in Coconut source)
        return reader(t)  #61 (line in Coconut source)


else:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    @_coconut_match_params('0 reader, t', {"reader": 'Reader', "t": 'str', "return": 'Either[str, (_coconut.typing.Tuple[T.Any, str])]'})  #57 (line in Coconut source)
    def _signed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("reader" not in _coconut_match_kwargs):  #59 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("-")):  #59 (line in Coconut source)
                    _coconut_match_set_name_reader = _coconut_match_args[0]  #59 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1][1:]  #59 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_1  #59 (line in Coconut source)
                    if not _coconut_match_kwargs:  #59 (line in Coconut source)
                        _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                reader = _coconut_match_set_name_reader  #59 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #59 (line in Coconut source)

                if TYPE_CHECKING:  #59 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((-x, more)) for [x, more] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #59 (line in Coconut source)
                else:  #59 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #59 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)
                        if TYPE_CHECKING:  #59 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #59 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut_sentinel  #59 (line in Coconut source)
                            x = _coconut_sentinel  #59 (line in Coconut source)
                            more = _coconut_sentinel  #59 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #59 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((x, more))', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #59 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #59 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((x, more))', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #59 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_match_temp_0[1]  #59 (line in Coconut source)
                        if _coconut_match_kwargs:  #59 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((x, more))', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
                        x = _coconut_match_set_name_x  #59 (line in Coconut source)
                        more = _coconut_match_set_name_more  #59 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #59 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, more))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #59 (line in Coconut source)
                        return (-x, more)  #59 (line in Coconut source)

                return (fmap)(((lambda _coconut_lambda_arg_0: ([((-x, more)) for [x, more] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), reader(rest))  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("reader" not in _coconut_match_kwargs):  #60 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("+")):  #60 (line in Coconut source)
                    _coconut_match_set_name_reader = _coconut_match_args[0]  #60 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1][1:]  #60 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_2  #60 (line in Coconut source)
                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                        _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                reader = _coconut_match_set_name_reader  #60 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #60 (line in Coconut source)

                return _coconut_tail_call_of(reader)(rest)  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("reader" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("reader")  #61 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #61 (line in Coconut source)
                _coconut_match_set_name_reader = _coconut_match_temp_3  #61 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_4  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                reader = _coconut_match_set_name_reader  #61 (line in Coconut source)
                t = _coconut_match_set_name_t  #61 (line in Coconut source)

                return _coconut_tail_call_of(reader)(t)  #61 (line in Coconut source)



        if _coconut_match_check_0 is False:  #57 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _signed', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)




def signed(reader: Reader) -> Reader:  #64 (line in Coconut source)
    """
    signed :: Num a => Reader a -> Reader a
    -- signed(decimal)("-12") == Right((-12, ""))
    """  #68 (line in Coconut source)
    return _coconut_partial(_signed, reader)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signed)  #64 (line in Coconut source)


__all__ = [  #72 (line in Coconut source)
    "Reader",  #73 (line in Coconut source)
    "decimal",  #74 (line in Coconut source)
    "hexadecimal",  #75 (line in Coconut source)
    "rational",  #76 (line in Coconut source)
    "double",  #77 (line in Coconut source)
    "signed"]  #78 (line in Coconut source)
