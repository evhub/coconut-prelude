#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x90fbc9aa

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Codec/Picture/LZW.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Codec.Picture.LZW: the compression that GIF files have, and some TIFF files."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)


def lzw_decode(  #6 (line in Coconut source)
    contents: bytes, key_size: int, size: int, order: T.Literal["little", "big"]="little", early: int=0  #7 (line in Coconut source)
    ) -> bytes:  #8 (line in Coconut source)
    """Up to size bytes. TIFF files have their bits in the other order, and codes get longer one early."""  #9 (line in Coconut source)
    clear, end = 1 << key_size, (1 << key_size) + 1  #10 (line in Coconut source)
# what each code stands for, to which every code but the first after a clear adds something
    table = [*map(bytes, zip(range(clear))), b"", b""]  #12 (line in Coconut source)
    padded = contents + bytes(4)  #13 (line in Coconut source)
    bits = len(contents) * 8  #14 (line in Coconut source)

    def code_at(at: int, width: int) -> int:  #16 (line in Coconut source)
        word = int.from_bytes(padded[at >> 3:(at >> 3) + 3], order)  #17 (line in Coconut source)
        return (word >> (at & 7) if order == "little" else word >> (24 - width - (at & 7))) & ((1 << width) - 1)  #18 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(code_at, None, lambda: {"int": lambda: int})  #16 (line in Coconut source)


    @_coconut_match_params('1 _coconut_match_arg_0')  #20 (line in Coconut source)
    def next_run(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #20 (line in Coconut source)
        _coconut_match_check_0 = False  #20 (line in Coconut source)
        if TYPE_CHECKING:  #20 (line in Coconut source)
            _coconut_match_set_name_at = _coconut_sentinel  #20 (line in Coconut source)
            _coconut_match_set_name_width = _coconut_sentinel  #20 (line in Coconut source)
            _coconut_match_set_name_previous = _coconut_sentinel  #20 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #20 (line in Coconut source)
            at = _coconut_sentinel  #20 (line in Coconut source)
            width = _coconut_sentinel  #20 (line in Coconut source)
            previous = _coconut_sentinel  #20 (line in Coconut source)
            left = _coconut_sentinel  #20 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #20 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #20 (line in Coconut source)
        if _coconut_match_args_len == 1:  #20 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #20 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 4):  #20 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_temp_0[0]  #20 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_temp_0[1]  #20 (line in Coconut source)
                _coconut_match_set_name_previous = _coconut_match_temp_0[2]  #20 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_0[3]  #20 (line in Coconut source)
                if not _coconut_match_kwargs:  #20 (line in Coconut source)
                    _coconut_match_check_0 = True  #20 (line in Coconut source)
        if _coconut_match_check_0:  #20 (line in Coconut source)
            at = _coconut_match_set_name_at  #20 (line in Coconut source)
            width = _coconut_match_set_name_width  #20 (line in Coconut source)
            previous = _coconut_match_set_name_previous  #20 (line in Coconut source)
            left = _coconut_match_set_name_left  #20 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #20 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def next_run((at, width, previous, left)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #20 (line in Coconut source)
        if _coconut_match_check_0 is False:  #20 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((at, width, previous, left)):', _coconut_match_args, _coconut_match_kwargs)  #20 (line in Coconut source)

        if left <= 0 or at + width > bits:  #21 (line in Coconut source)
            return None  #22 (line in Coconut source)
        code = code_at(at, width)  #23 (line in Coconut source)
        if code == end:  #24 (line in Coconut source)
            return None  #25 (line in Coconut source)
        if code == clear:  #26 (line in Coconut source)
            del table[end + 1:]  # NOQA (only while it's being read)  #27 (line in Coconut source)
            return (b"", (at + width, key_size + 1, b"", left))  #28 (line in Coconut source)
        run = table[code] if code < len(table) else previous + previous[:1]  #29 (line in Coconut source)
        if previous and len(table) < 4096:  #30 (line in Coconut source)
            table.append(previous + run[:1])  # NOQA (only while it's being read)  #31 (line in Coconut source)
        wider = len(table) + early >= 1 << width and width < 12  #32 (line in Coconut source)
        return (run, (at + width, width + 1 if wider else width, run, left - len(run)))  #33 (line in Coconut source)

    if TYPE_CHECKING:  #20 (line in Coconut source)
        @_coconut_match_signature(next_run)  # type: ignore  #20 (line in Coconut source)
        def next_run(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #20 (line in Coconut source)


    return b"".join(unfold(next_run, (0, key_size + 1, b"", size)))[:size]  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lzw_decode)  #6 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def lzw_encode(contents: bytes, key_size: int) -> bytes:  #38 (line in Coconut source)
    """lzw_decode in reverse, for GIF files."""  #39 (line in Coconut source)
    clear, end = 1 << key_size, (1 << key_size) + 1  #40 (line in Coconut source)
# (the codes of the runs that have been seen, from the code of all but the last byte, and that byte)
    seen: T.Dict[(_coconut.typing.Tuple[int, int]), int] = {}  #42 (line in Coconut source)
    total = len(contents)  #43 (line in Coconut source)

    @_coconut_tco  #45 (line in Coconut source)
    def longest(code: int, at: int) -> (_coconut.typing.Tuple[int, int]):  #45 (line in Coconut source)
        """The code of the longest run that's been seen, and where it ends."""  #46 (line in Coconut source)
        while True:  #45 (line in Coconut source)
            if at < total and (code, contents[at]) in seen:  #47 (line in Coconut source)
                try:  #48 (line in Coconut source)
                    _coconut_tre_check_0 = longest is _coconut_recursive_func_0  #48 (line in Coconut source)
                except _coconut.NameError:  #48 (line in Coconut source)
                    _coconut_tre_check_0 = False  #48 (line in Coconut source)
                if _coconut_tre_check_0:  #48 (line in Coconut source)
                    (code, at,) = (seen[code, contents[at]], at + 1,)  #48 (line in Coconut source)
                    continue  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    return _coconut_tail_call_of(longest)(seen[code, contents[at]], at + 1)  #48 (line in Coconut source)

            return (code, at)  #49 (line in Coconut source)
            return None  #45 (line in Coconut source)

    _coconut_recursive_func_0 = longest  #45 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(longest, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #45 (line in Coconut source)


    @_coconut_match_params('1 _coconut_match_arg_0')  #51 (line in Coconut source)
    def next_code(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #51 (line in Coconut source)
        _coconut_match_check_1 = False  #51 (line in Coconut source)
        if TYPE_CHECKING:  #51 (line in Coconut source)
            _coconut_match_set_name_at = _coconut_sentinel  #51 (line in Coconut source)
            _coconut_match_set_name_width = _coconut_sentinel  #51 (line in Coconut source)
            _coconut_match_set_name_free = _coconut_sentinel  #51 (line in Coconut source)
            at = _coconut_sentinel  #51 (line in Coconut source)
            width = _coconut_sentinel  #51 (line in Coconut source)
            free = _coconut_sentinel  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        if _coconut_match_args_len == 1:  #51 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #51 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 3):  #51 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_temp_1[0]  #51 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_temp_1[1]  #51 (line in Coconut source)
                _coconut_match_set_name_free = _coconut_match_temp_1[2]  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_1 = True  #51 (line in Coconut source)
        if _coconut_match_check_1:  #51 (line in Coconut source)
            at = _coconut_match_set_name_at  #51 (line in Coconut source)
            width = _coconut_match_set_name_width  #51 (line in Coconut source)
            free = _coconut_match_set_name_free  #51 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #51 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def next_code((at, width, free)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)
        if _coconut_match_check_1 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_code((at, width, free)):', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)

        if at is None:  #52 (line in Coconut source)
            return None  #53 (line in Coconut source)
        if at >= total:  #54 (line in Coconut source)
            return ([(end, width),], (None, width, free))  #55 (line in Coconut source)
        code, until = longest(contents[at], at + 1)  #56 (line in Coconut source)
        if free == 4095:  #57 (line in Coconut source)
# there's no room for more
            seen.clear()  #59 (line in Coconut source)
            return ([(code, width), (clear, 12)], (until, key_size + 1, end + 1))  #60 (line in Coconut source)
        if until < total:  #61 (line in Coconut source)
            seen[code, contents[until]] = free  # NOQA (only while it's being written)  #62 (line in Coconut source)
        return ([(code, width),], (until, width + 1 if free == 1 << width else width, free + 1))  #63 (line in Coconut source)

    if TYPE_CHECKING:  #51 (line in Coconut source)
        @_coconut_match_signature(next_code)  # type: ignore  #51 (line in Coconut source)
        def next_code(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #51 (line in Coconut source)


    codes = [(clear, key_size + 1), *flatten(unfold(next_code, (0, key_size + 1, end + 1)))]  #65 (line in Coconut source)
# (the first code is in the lowest bits)
    digits = "".join((f"{code:0{width}b}" for code, width in codes[::-1]))  #67 (line in Coconut source)
    return _coconut_tail_call_of(int(digits, 2).to_bytes)((len(digits) + 7) // 8, "little")  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lzw_encode)  #38 (line in Coconut source)


__all__ = [  #71 (line in Coconut source)
    "lzw_decode",  #72 (line in Coconut source)
    "lzw_encode"]  #73 (line in Coconut source)
