#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7a76c86d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Codec/Picture/Jpg/Tables.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Codec.Picture.Jpg.Tables: the codes of coefficients, and how much of them is kept at each quality."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

# where each coefficient is in a block, in the order that they're stored in, from the slowest changes to the
#  fastest (files with mistakes can go past the end)
ZIGZAG = [  #7 (line in Coconut source)
    0, 1, 8, 16, 9, 2, 3, 10,  #8 (line in Coconut source)
    17, 24, 32, 25, 18, 11, 4, 5,  #9 (line in Coconut source)
    12, 19, 26, 33, 40, 48, 41, 34,  #10 (line in Coconut source)
    27, 20, 13, 6, 7, 14, 21, 28,  #11 (line in Coconut source)
    35, 42, 49, 56, 57, 50, 43, 36,  #12 (line in Coconut source)
    29, 22, 15, 23, 30, 37, 44, 51,  #13 (line in Coconut source)
    58, 59, 52, 45, 38, 31, 39, 46,  #14 (line in Coconut source)
    53, 60, 61, 54, 47, 55, 62, 63,  #15 (line in Coconut source)
    *[63,] * 16]  #16 (line in Coconut source)

# for each of the 2^16 ways that the next bits can be, how many of them are a code, how many zeros it says there are,
#  and how many bits come after it
if TYPE_CHECKING:  #21 (line in Coconut source)
    Lookup = _coconut.TypeAliasType("Lookup", 'T.List[(_coconut.typing.Tuple[int, int, int])]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    Lookup = _coconut_type_alias('Lookup', 'T.List[(_coconut.typing.Tuple[int, int, int])]', _coconut.globals())  #21 (line in Coconut source)



def lookup_table(sizes: _coconut.typing.Sequence[int], symbols: bytes) -> Lookup:  #24 (line in Coconut source)
    """The codes, given how many there are of each length, and what each stands for."""  #25 (line in Coconut source)
    lengths = (length for length, size in enumerate(sizes, 1) for _ in range(size))  #26 (line in Coconut source)
    entries = [  #27 (line in Coconut source)
        entry  #28 (line in Coconut source)
        for length, symbol in zip(lengths, symbols)  #29 (line in Coconut source)
        for entry in [(length, symbol >> 4, symbol & 15),] * (1 << (16 - length))]  #30 (line in Coconut source)
    return (entries + [(16, 0, 0),] * (65536 - len(entries)))[:65536]  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup_table)  #24 (line in Coconut source)


def written_codes(sizes: _coconut.typing.Sequence[int], symbols: bytes) -> T.Mapping[int, str]:  #35 (line in Coconut source)
    """The bits of each code."""  #36 (line in Coconut source)
    lengths = [length for length, size in enumerate(sizes, 1) for _ in range(size)]  #37 (line in Coconut source)
    # (each is one more than the last, with zeros after it if it's longer)
    @_coconut_match_params('1 _coconut_match_arg_0, longer')  #39 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)
        if TYPE_CHECKING:  #39 (line in Coconut source)
            _coconut_match_set_name_code = _coconut_sentinel  #39 (line in Coconut source)
            _coconut_match_set_name_length = _coconut_sentinel  #39 (line in Coconut source)
            _coconut_match_set_name_longer = _coconut_sentinel  #39 (line in Coconut source)
            code = _coconut_sentinel  #39 (line in Coconut source)
            length = _coconut_sentinel  #39 (line in Coconut source)
            longer = _coconut_sentinel  #39 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("longer" in _coconut_match_kwargs))):  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((code, length), longer)', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #39 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("longer")  #39 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((code, length), longer)', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)
        _coconut_match_set_name_code = _coconut_match_temp_0[0]  #39 (line in Coconut source)
        _coconut_match_set_name_length = _coconut_match_temp_0[1]  #39 (line in Coconut source)
        _coconut_match_set_name_longer = _coconut_match_temp_1  #39 (line in Coconut source)
        if _coconut_match_kwargs:  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((code, length), longer)', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)
        code = _coconut_match_set_name_code  #39 (line in Coconut source)
        length = _coconut_match_set_name_length  #39 (line in Coconut source)
        longer = _coconut_match_set_name_longer  #39 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #39 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((code, length), longer)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #39 (line in Coconut source)
        return (code + 1 << longer - length, longer)  #39 (line in Coconut source)

    after = _coconut_lambda_0  #39 (line in Coconut source)
    codes = _coconut_iter_getitem(scan(after, lengths, (-1, lengths[0])), _coconut.slice(1, None))  #40 (line in Coconut source)
    return {  #41 (line in Coconut source)
        symbol: f"{code:0{length}b}" for symbol, (code, length) in zip(symbols, codes)}  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(written_codes)  #35 (line in Coconut source)


def at_quality(quality: int, table: _coconut.typing.Sequence[int]) -> T.List[int]:  #46 (line in Coconut source)
    """What coefficients are divided by, for a quality up to 100. 50 is the table as it is."""  #47 (line in Coconut source)
    percent = (  #48 (line in Coconut source)
        10000 if quality <= 0 else 5000 // quality if quality < 50 else 200 - 2 * quality)  #49 (line in Coconut source)
    return [max(1, min(255, n * percent // 100)) for n in table]  #51 (line in Coconut source)


# The tables that files are written with, which are the standard's:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at_quality)  #46 (line in Coconut source)


LUMA = [  #57 (line in Coconut source)
    16, 11, 10, 16, 24, 40, 51, 61,  #58 (line in Coconut source)
    12, 12, 14, 19, 26, 58, 60, 55,  #59 (line in Coconut source)
    14, 13, 16, 24, 40, 57, 69, 56,  #60 (line in Coconut source)
    14, 17, 22, 29, 51, 87, 80, 62,  #61 (line in Coconut source)
    18, 22, 37, 56, 68, 109, 103, 77,  #62 (line in Coconut source)
    24, 35, 55, 64, 81, 104, 113, 92,  #63 (line in Coconut source)
    49, 64, 78, 87, 103, 121, 120, 101,  #64 (line in Coconut source)
    72, 92, 95, 98, 112, 100, 103, 99]  #65 (line in Coconut source)
CHROMA = [  #67 (line in Coconut source)
    17, 18, 24, 47, 99, 99, 99, 99,  #68 (line in Coconut source)
    18, 21, 26, 66, 99, 99, 99, 99,  #69 (line in Coconut source)
    24, 26, 56, 99, 99, 99, 99, 99,  #70 (line in Coconut source)
    47, 66, 99, 99, 99, 99, 99, 99,  #71 (line in Coconut source)
    99, 99, 99, 99, 99, 99, 99, 99,  #72 (line in Coconut source)
    99, 99, 99, 99, 99, 99, 99, 99,  #73 (line in Coconut source)
    99, 99, 99, 99, 99, 99, 99, 99,  #74 (line in Coconut source)
    99, 99, 99, 99, 99, 99, 99, 99]  #75 (line in Coconut source)

if TYPE_CHECKING:  #78 (line in Coconut source)
    CodeSpec = _coconut.TypeAliasType("CodeSpec", '(_coconut.typing.Tuple[_coconut.typing.Sequence[int], bytes])')  # type: _coconut.typing.TypeAlias  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    CodeSpec = _coconut_type_alias('CodeSpec', '(_coconut.typing.Tuple[_coconut.typing.Sequence[int], bytes])', _coconut.globals())  #78 (line in Coconut source)


# how many codes there are of each length, and what they stand for, for the first coefficients and for the others
LUMA_CODES: (_coconut.typing.Tuple[CodeSpec, CodeSpec]) = ((  #81 (line in Coconut source)
        [0, 1, 5, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0],  #83 (line in Coconut source)
        bytes.fromhex("""
            000102030405060708090a0b
        """)), (  #86 (line in Coconut source)
        [0, 2, 1, 3, 3, 2, 4, 3, 5, 5, 4, 4, 0, 0, 1, 125],  #89 (line in Coconut source)
        bytes.fromhex("""
            01020300041105122131410613516107227114328191a1082342b1c11552d1f02433627282090a161718191a25262728
            292a3435363738393a434445464748494a535455565758595a636465666768696a737475767778797a83848586878889
            8a92939495969798999aa2a3a4a5a6a7a8a9aab2b3b4b5b6b7b8b9bac2c3c4c5c6c7c8c9cad2d3d4d5d6d7d8d9dae1e2
            e3e4e5e6e7e8e9eaf1f2f3f4f5f6f7f8f9fa
        """)))  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
CHROMA_CODES: (_coconut.typing.Tuple[CodeSpec, CodeSpec]) = ((  #98 (line in Coconut source)
        [0, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0],  #100 (line in Coconut source)
        bytes.fromhex("""
            000102030405060708090a0b
        """)), (  #103 (line in Coconut source)
        [0, 2, 1, 2, 4, 4, 3, 4, 7, 5, 4, 4, 0, 1, 2, 119],  #106 (line in Coconut source)
        bytes.fromhex("""
            000102031104052131061241510761711322328108144291a1b1c109233352f0156272d10a162434e125f11718191a26
            2728292a35363738393a434445464748494a535455565758595a636465666768696a737475767778797a828384858687
            88898a92939495969798999aa2a3a4a5a6a7a8a9aab2b3b4b5b6b7b8b9bac2c3c4c5c6c7c8c9cad2d3d4d5d6d7d8d9da
            e2e3e4e5e6e7e8e9eaf2f3f4f5f6f7f8f9fa
        """)))  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)


__all__ = [  #117 (line in Coconut source)
    "Lookup",  #118 (line in Coconut source)
    "CodeSpec",  #119 (line in Coconut source)
    "ZIGZAG",  #120 (line in Coconut source)
    "lookup_table",  #121 (line in Coconut source)
    "written_codes",  #122 (line in Coconut source)
    "at_quality",  #123 (line in Coconut source)
    "LUMA",  #124 (line in Coconut source)
    "CHROMA",  #125 (line in Coconut source)
    "LUMA_CODES",  #126 (line in Coconut source)
    "CHROMA_CODES"]  #127 (line in Coconut source)
