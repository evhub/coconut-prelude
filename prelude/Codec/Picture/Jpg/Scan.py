#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6c28adb9

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Codec/Picture/Jpg/Scan.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Picture.Jpg.Scan: reading the coefficients of an image.

A file has them in scans. Each has some of the components, and either all of
their coefficients or, in a progressive file, a part: some of the
coefficients, without their lowest bits, or one more bit of them.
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



import re  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.Codec.Picture.Jpg.Tables import Lookup  #12 (line in Coconut source)
from prelude.Codec.Picture.Jpg.Tables import ZIGZAG  #12 (line in Coconut source)

# its 64 coefficients, which scans fill in
if TYPE_CHECKING:  #15 (line in Coconut source)
    Block = _coconut.TypeAliasType("Block", 'T.List[int]')  # type: _coconut.typing.TypeAlias  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    Block = _coconut_type_alias('Block', 'T.List[int]', _coconut.globals())  #15 (line in Coconut source)



class Component(_coconut.typing.NamedTuple("Component", [("name", 'int'), ("across", 'int'), ("down", 'int'), ("table", 'int'), ("width", 'int'), ("height", 'int'), ("columns", 'int'), ("blocks", 'T.List[Block]')])):  #18 (line in Coconut source)
    """
    What a file has of one component: its blocks, row by row, with columns in
    each row, of which the image needs only width. In each group of blocks that
    have the same part of the image, across by down are this component's.
    """  #25 (line in Coconut source)


    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('name', 'across', 'down', 'table', 'width', 'height', 'columns', 'blocks')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        name: int  #18 (line in Coconut source)
        across: int  #18 (line in Coconut source)
        down: int  #18 (line in Coconut source)
        table: int  #18 (line in Coconut source)
        width: int  #18 (line in Coconut source)
        height: int  #18 (line in Coconut source)
        columns: int  #18 (line in Coconut source)
        blocks: T.List[Block]  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, across, down, table, width, height, columns, blocks,) = _coconut.data_field_getters(8)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'across', 'down', 'table', 'width', 'height', 'columns', 'blocks'))  #18 (line in Coconut source)

class Scan(_coconut.typing.NamedTuple("Scan", [("parts", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Component, Lookup, Lookup])]'), ("first", 'int'), ("last", 'int'), ("high", 'int'), ("low", 'int')])):  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
    __slots__ = ()  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
    _coconut_is_data = True  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
    __match_args__ = ('parts', 'first', 'last', 'high', 'low')  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
    def __eq__(self, other):  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
    def __hash__(self):  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
    if not TYPE_CHECKING:  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
        parts: _coconut.typing.Sequence[(_coconut.typing.Tuple[Component, Lookup, Lookup])]  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
        first: int  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
        last: int  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
        high: int  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
        low: int  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts, first, last, high, low,) = _coconut.data_field_getters(5)  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts', 'first', 'last', 'high', 'low'))  # with the codes of its first coefficients, and of the others  #28 (line in Coconut source)


# where the next bit is, and how many of the next blocks this scan has nothing for
if TYPE_CHECKING:  #38 (line in Coconut source)
    _Place = _coconut.TypeAliasType("_Place", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    _Place = _coconut_type_alias('_Place', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #38 (line in Coconut source)


# a function that reads what a scan has for a block
if TYPE_CHECKING:  #41 (line in Coconut source)
    _Reader = _coconut.TypeAliasType("_Reader", '_coconut.typing.Callable[[bytes, _Place, int, Block], _Place]')  # type: _coconut.typing.TypeAlias  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _Reader = _coconut_type_alias('_Reader', '_coconut.typing.Callable[[bytes, _Place, int, Block], _Place]', _coconut.globals())  #41 (line in Coconut source)



def read_scan(it: Scan, contents: bytes, groups: (_coconut.typing.Tuple[int, int]), restart: int) -> None:  #44 (line in Coconut source)
    """Add what a scan has to its components' blocks. groups is how many groups there are across and down."""  #45 (line in Coconut source)
    order = _in_turn([part for part, _, _ in it.parts], groups)  #46 (line in Coconut source)
    if not restart:  #47 (line in Coconut source)
        _read_part(it, contents, order)  #48 (line in Coconut source)
        return  #49 (line in Coconut source)
# (what's between these marks can be read without what's before it)
    parts = re.split(br"\xff+[\xd0-\xd7]", contents)  #51 (line in Coconut source)
    consume((_read_part(it, part, order[i * restart:(i + 1) * restart]) for i, part in enumerate(parts)))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read_scan)  #44 (line in Coconut source)


if TYPE_CHECKING:  #55 (line in Coconut source)
    def _in_turn(parts: _coconut.typing.Sequence[Component], groups: (_coconut.typing.Tuple[int, int])) -> T.List[T.List[(_coconut.typing.Tuple[int, Block])]]:  #55 (line in Coconut source)
        """The groups of blocks that a scan has, with which of its components each block is of."""  #55 (line in Coconut source)

        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 1:  #58 (line in Coconut source)
            _coconut_case_part_0 = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)
            return [[(0, _coconut_case_part_0.blocks[y * _coconut_case_part_0.columns + x]),] for y in range(_coconut_case_part_0.height) for x in range(_coconut_case_part_0.width)]  #59 (line in Coconut source)
        if _coconut.isinstance(groups, _coconut.abc.Sequence) and _coconut.len(groups) == 2:  #61 (line in Coconut source)
            columns = groups[0]  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)
            rows = groups[1]  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)
            return [[(i, part.blocks[(row * part.down + y) * part.columns + column * part.across + x])  #63 (line in Coconut source)
                    for i, part in enumerate(parts)  #64 (line in Coconut source)
                    for y in range(part.down)  #65 (line in Coconut source)
                    for x in range(part.across)]  #66 (line in Coconut source)
                for row in range(rows)  #68 (line in Coconut source)
                for column in range(columns)]  #69 (line in Coconut source)


        raise _coconut.NotImplementedError  #55 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(parts: _coconut.typing.Sequence[Component], groups: (_coconut.typing.Tuple[int, int])) -> None:  #55 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 1:  #55 (line in Coconut source)
            pass  #55 (line in Coconut source)
        else:  #55 (line in Coconut source)
            _coconut.match_unhandled(parts)  #55 (line in Coconut source)
            if _coconut.isinstance(groups, _coconut.tuple) and _coconut.len(groups) == 2:  #55 (line in Coconut source)
                pass  #55 (line in Coconut source)
            else:  #55 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(groups, groups if not _coconut.isinstance(groups, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #55 (line in Coconut source)

else:  #55 (line in Coconut source)
    @_coconut_match_params('2 parts, groups', {"parts": '_coconut.typing.Sequence[Component]', "groups": '(_coconut.typing.Tuple[int, int])', "return": 'T.List[T.List[(_coconut.typing.Tuple[int, Block])]]'})  #55 (line in Coconut source)
    def _in_turn(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
        """The groups of blocks that a scan has, with which of its components each block is of."""  #55 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        if not _coconut_match_check_0:  #58 (line in Coconut source)
            if _coconut_match_args_len == 2:  #58 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #58 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 1):  #58 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_match_temp_0[0]  #58 (line in Coconut source)
                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                        _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                part = _coconut_match_set_name_part  #58 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #58 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _in_turn:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)

                return [[(0, part.blocks[y * part.columns + x]),] for y in range(part.height) for x in range(part.width)]  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("parts" not in _coconut_match_kwargs):  #61 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_args[0]  #61 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #61 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #61 (line in Coconut source)
                    _coconut_match_set_name_columns = _coconut_match_temp_1[0]  #61 (line in Coconut source)
                    _coconut_match_set_name_rows = _coconut_match_temp_1[1]  #61 (line in Coconut source)
                    if not _coconut_match_kwargs:  #61 (line in Coconut source)
                        _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #61 (line in Coconut source)
                columns = _coconut_match_set_name_columns  #61 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #61 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #61 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _in_turn:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #61 (line in Coconut source)

                return [[(i, part.blocks[(row * part.down + y) * part.columns + column * part.across + x])  #63 (line in Coconut source)
                        for i, part in enumerate(parts)  #64 (line in Coconut source)
                        for y in range(part.down)  #65 (line in Coconut source)
                        for x in range(part.across)]  #66 (line in Coconut source)
                    for row in range(rows)  #68 (line in Coconut source)
                    for column in range(columns)]  #69 (line in Coconut source)



        if _coconut_match_check_0 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_turn:', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




def _read_part(it: Scan, contents: bytes, groups: T.List[T.List[(_coconut.typing.Tuple[int, Block])]]) -> None:  #73 (line in Coconut source)
# (there are zeros after the end, for files that are cut off)
    bits = contents.replace(b"\xff\x00", b"\xff") + bytes(300)  #75 (line in Coconut source)
    end = len(bits) * 8 - 2400  #76 (line in Coconut source)
    read = _reader(it)  #77 (line in Coconut source)
    if TYPE_CHECKING:  #78 (line in Coconut source)
        _coconut_lambda_0 = (lambda place, _coconut_lambda_arg_1: ([(read(bits, place, i, block) if place[0] <= end else place) for [i, block] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #79 (line in Coconut source)
    else:  #78 (line in Coconut source)
        @_coconut_tco  #78 (line in Coconut source)
        @_coconut_match_params('2 place, _coconut_match_arg_1')  #78 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
            _coconut_match_check_1 = False  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_sentinel  #78 (line in Coconut source)
                place = _coconut_sentinel  #78 (line in Coconut source)
                i = _coconut_sentinel  #78 (line in Coconut source)
                block = _coconut_sentinel  #78 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("place" not in _coconut_match_kwargs):  #78 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_args[0]  #78 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #78 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #78 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_2[0]  #78 (line in Coconut source)
                    _coconut_match_set_name_block = _coconut_match_temp_2[1]  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_1 = True  #78 (line in Coconut source)
            if _coconut_match_check_1:  #78 (line in Coconut source)
                place = _coconut_match_set_name_place  #78 (line in Coconut source)
                i = _coconut_match_set_name_i  #78 (line in Coconut source)
                block = _coconut_match_set_name_block  #78 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #78 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (place, (i, block)) => read(bits, place, i, block) if place[0] <= end else place), flatten(groups), (0, 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)
            if _coconut_match_check_1 is False:  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (place, (i, block)) => read(bits, place, i, block) if place[0] <= end else place), flatten(groups), (0, 0)', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
            if place[0] <= end:  #79 (line in Coconut source)
                return _coconut_tail_call_of(read)(bits, place, i, block)  #79 (line in Coconut source)
            return place  #79 (line in Coconut source)

    reduce(  #78 (line in Coconut source)
        (((lambda place, _coconut_lambda_arg_1: ([(read(bits, place, i, block) if place[0] <= end else place) for [i, block] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), flatten(groups), (0, 0))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_part)  #73 (line in Coconut source)


if TYPE_CHECKING:  #83 (line in Coconut source)
    def _reader(it: Scan) -> _Reader:  #83 (line in Coconut source)
        """How to read a block, which starts knowing nothing about the ones before."""  #83 (line in Coconut source)

        if _coconut.isinstance(it, Scan) and it.first == 0 and it.high == 0:  #86 (line in Coconut source)
            parts = it.parts  #86 (line in Coconut source)
            _coconut_case_last_0 = it.last  #86 (line in Coconut source)
            _coconut_case_low_0 = it.low  #86 (line in Coconut source)
            before = [0,] * len(parts)  #88 (line in Coconut source)

            @_coconut_tco  #90 (line in Coconut source)
            @_coconut_match_params('2 bits, _coconut_match_arg_1, i, block')  #90 (line in Coconut source)
            def read(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #90 (line in Coconut source)
                _coconut_match_check_2 = False  #90 (line in Coconut source)
                if TYPE_CHECKING:  #90 (line in Coconut source)
                    _coconut_match_set_name_bits = _coconut_sentinel  #90 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_sentinel  #90 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #90 (line in Coconut source)
                    _coconut_match_set_name_block = _coconut_sentinel  #90 (line in Coconut source)
                    bits = _coconut_sentinel  #90 (line in Coconut source)
                    at = _coconut_sentinel  #90 (line in Coconut source)
                    i = _coconut_sentinel  #90 (line in Coconut source)
                    block = _coconut_sentinel  #90 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("bits" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("block" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                    _coconut_match_set_name_bits = _coconut_match_args[0]  #90 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #90 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("i")  #90 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("block")  #90 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #90 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_temp_3[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_4  #90 (line in Coconut source)
                        _coconut_match_set_name_block = _coconut_match_temp_5  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_2 = True  #90 (line in Coconut source)
                if _coconut_match_check_2:  #90 (line in Coconut source)
                    bits = _coconut_match_set_name_bits  #90 (line in Coconut source)
                    at = _coconut_match_set_name_at  #90 (line in Coconut source)
                    i = _coconut_match_set_name_i  #90 (line in Coconut source)
                    block = _coconut_match_set_name_block  #90 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #90 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def read(bits, (at, _), i, block):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #90 (line in Coconut source)
                if _coconut_match_check_2 is False:  #90 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def read(bits, (at, _), i, block):', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)

                _, firsts, others = parts[i]  #91 (line in Coconut source)
                change, after = _number(bits, firsts, at)  #92 (line in Coconut source)
                before[i] += change  # NOQA (only while a scan is being read)  #93 (line in Coconut source)
                block[0] = before[i] << _coconut_case_low_0  # NOQA (only while the scans are being read)  #94 (line in Coconut source)
                if _coconut_case_last_0:  #95 (line in Coconut source)
                    return _coconut_tail_call_of(_others)(bits, others, block, after, 1, _coconut_case_last_0, _coconut_case_low_0)  #95 (line in Coconut source)
                return (after, 0)  #95 (line in Coconut source)

            if TYPE_CHECKING:  #90 (line in Coconut source)
                @_coconut_match_signature(read)  # type: ignore  #90 (line in Coconut source)
                def read(bits: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /, i: _coconut.typing.Any, block: _coconut.typing.Any): ...  #90 (line in Coconut source)


            return read  #97 (line in Coconut source)
        if _coconut.isinstance(it, Scan) and it.first == 0:  #98 (line in Coconut source)
            _coconut_case_low_1 = it.low  #98 (line in Coconut source)
            @_coconut_match_params('3 bits, _coconut_match_arg_1, _coconut_match_arg_2, block')  #99 (line in Coconut source)
            def read_bit(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #99 (line in Coconut source)
                _coconut_match_check_3 = False  #99 (line in Coconut source)
                if TYPE_CHECKING:  #99 (line in Coconut source)
                    _coconut_match_set_name_bits = _coconut_sentinel  #99 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_sentinel  #99 (line in Coconut source)
                    _coconut_match_set_name_block = _coconut_sentinel  #99 (line in Coconut source)
                    bits = _coconut_sentinel  #99 (line in Coconut source)
                    at = _coconut_sentinel  #99 (line in Coconut source)
                    block = _coconut_sentinel  #99 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("bits" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("block" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_set_name_bits = _coconut_match_args[0]  #99 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #99 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("block")  #99 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #99 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_temp_6[0]  #99 (line in Coconut source)
                        _coconut_match_set_name_block = _coconut_match_temp_7  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_3 = True  #99 (line in Coconut source)
                if _coconut_match_check_3:  #99 (line in Coconut source)
                    bits = _coconut_match_set_name_bits  #99 (line in Coconut source)
                    at = _coconut_match_set_name_at  #99 (line in Coconut source)
                    block = _coconut_match_set_name_block  #99 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #99 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def read_bit(bits, (at, _), _, block):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)
                if _coconut_match_check_3 is False:  #99 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def read_bit(bits, (at, _), _, block):', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)

                block[0] |= (bits[at >> 3] >> 7 - (at & 7) & 1) << _coconut_case_low_1  # NOQA (only while the scans are being read)  #100 (line in Coconut source)
                return (at + 1, 0)  #101 (line in Coconut source)

            if TYPE_CHECKING:  #99 (line in Coconut source)
                @_coconut_match_signature(read_bit)  # type: ignore  #99 (line in Coconut source)
                def read_bit(bits: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, _coconut_match_arg_2: _coconut.typing.Any, /, block: _coconut.typing.Any): ...  #99 (line in Coconut source)


            return read_bit  #103 (line in Coconut source)
        if _coconut.isinstance(it, Scan) and _coconut.isinstance(it.parts, _coconut.abc.Sequence) and not _coconut.isinstance(it.parts, (_coconut.str, _coconut.bytes)) and _coconut.len(it.parts) == 1 and it.high == 0 and _coconut.bool():  #104 (line in Coconut source)
            _coconut_case_item_0 = it.parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #104 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 3  #104 (line in Coconut source)
            _coconut_case_others_0 = _coconut_case_item_0[2]  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            _coconut_case_first_0 = it.first  #104 (line in Coconut source)
            _coconut_case_last_1 = it.last  #104 (line in Coconut source)
            _coconut_case_low_2 = it.low  #104 (line in Coconut source)
            @_coconut_tco  #108 (line in Coconut source)
            @_coconut_match_params('3 bits, _coconut_match_arg_1, _coconut_match_arg_2, block')  #108 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)
                _coconut_match_check_4 = False  #108 (line in Coconut source)
                if TYPE_CHECKING:  #108 (line in Coconut source)
                    _coconut_match_set_name_bits = _coconut_sentinel  #108 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_sentinel  #108 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_sentinel  #108 (line in Coconut source)
                    _coconut_match_set_name_block = _coconut_sentinel  #108 (line in Coconut source)
                    bits = _coconut_sentinel  #108 (line in Coconut source)
                    at = _coconut_sentinel  #108 (line in Coconut source)
                    run = _coconut_sentinel  #108 (line in Coconut source)
                    block = _coconut_sentinel  #108 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("bits" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("block" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                    _coconut_match_set_name_bits = _coconut_match_args[0]  #108 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #108 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("block")  #108 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #108 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_temp_8[0]  #108 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_match_temp_8[1]  #108 (line in Coconut source)
                        _coconut_match_set_name_block = _coconut_match_temp_9  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_4 = True  #108 (line in Coconut source)
                if _coconut_match_check_4:  #108 (line in Coconut source)
                    bits = _coconut_match_set_name_bits  #108 (line in Coconut source)
                    at = _coconut_match_set_name_at  #108 (line in Coconut source)
                    run = _coconut_match_set_name_run  #108 (line in Coconut source)
                    block = _coconut_match_set_name_block  #108 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #108 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (bits, (at, run), _, block) =>\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)
                if _coconut_match_check_4 is False:  #108 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (bits, (at, run), _, block) =>', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)
                if run:  #110 (line in Coconut source)
                    return (at, run  #109 (line in Coconut source)
                        - 1)  #110 (line in Coconut source)
                return _coconut_tail_call_of(_others)(bits, _coconut_case_others_0, block, at, _coconut_case_first_0, _coconut_case_last_1, _coconut_case_low_2)  #110 (line in Coconut source)

            return (_coconut_lambda_1)  #104 (line in Coconut source)
        if _coconut.isinstance(it, Scan) and _coconut.isinstance(it.parts, _coconut.abc.Sequence) and not _coconut.isinstance(it.parts, (_coconut.str, _coconut.bytes)) and _coconut.len(it.parts) == 1 and _coconut.bool():  #108 (line in Coconut source)
            _coconut_case_item_1 = it.parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #108 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 3  #108 (line in Coconut source)
            _coconut_case_others_1 = _coconut_case_item_1[2]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            _coconut_case_first_1 = it.first  #108 (line in Coconut source)
            _coconut_case_last_2 = it.last  #108 (line in Coconut source)
            _coconut_case_low_3 = it.low  #108 (line in Coconut source)
            @_coconut_tco  #113 (line in Coconut source)
            @_coconut_match_params('3 bits, _coconut_match_arg_1, _coconut_match_arg_2, block')  #113 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
                _coconut_match_check_5 = False  #113 (line in Coconut source)
                if TYPE_CHECKING:  #113 (line in Coconut source)
                    _coconut_match_set_name_bits = _coconut_sentinel  #113 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_sentinel  #113 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_sentinel  #113 (line in Coconut source)
                    _coconut_match_set_name_block = _coconut_sentinel  #113 (line in Coconut source)
                    bits = _coconut_sentinel  #113 (line in Coconut source)
                    at = _coconut_sentinel  #113 (line in Coconut source)
                    run = _coconut_sentinel  #113 (line in Coconut source)
                    block = _coconut_sentinel  #113 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("bits" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("block" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                    _coconut_match_set_name_bits = _coconut_match_args[0]  #113 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #113 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("block")  #113 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #113 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_temp_10[0]  #113 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_match_temp_10[1]  #113 (line in Coconut source)
                        _coconut_match_set_name_block = _coconut_match_temp_11  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_5 = True  #113 (line in Coconut source)
                if _coconut_match_check_5:  #113 (line in Coconut source)
                    bits = _coconut_match_set_name_bits  #113 (line in Coconut source)
                    at = _coconut_match_set_name_at  #113 (line in Coconut source)
                    run = _coconut_match_set_name_run  #113 (line in Coconut source)
                    block = _coconut_match_set_name_block  #113 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #113 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (bits, (at, run), _, block) =>\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)
                if _coconut_match_check_5 is False:  #113 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (bits, (at, run), _, block) =>', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)
                if run:  #113 (line in Coconut source)
                    return (_refined(bits, block, at, _coconut_case_first_1, _coconut_case_last_2, _coconut_case_low_3, 64)[0], run - 1)  #113 (line in Coconut source)
                return _coconut_tail_call_of(_refine)(bits, _coconut_case_others_1, block, at, _coconut_case_first_1, _coconut_case_last_2, _coconut_case_low_3)  #113 (line in Coconut source)

            return (_coconut_lambda_2)  #108 (line in Coconut source)
        raise ValueError("the scan has too many components")  #114 (line in Coconut source)


else:  #83 (line in Coconut source)
    @_coconut_match_params('1 it', {"it": 'Scan', "return": '_Reader'})  #83 (line in Coconut source)
    def _reader(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
        """How to read a block, which starts knowing nothing about the ones before."""  #83 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        if not _coconut_match_check_6:  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Scan):  #86 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Scan and _coconut.len(_coconut_match_temp_12) == 5 else _coconut_match_data_fields(_coconut_match_temp_12, Scan, 'Scan', 5)  #86 (line in Coconut source)
                    if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_13[1] == 0) and (_coconut_match_temp_13[3] == 0):  #86 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_13[0]  #86 (line in Coconut source)
                        _coconut_match_set_name_last = _coconut_match_temp_13[2]  #86 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_13[4]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_6 = True  #86 (line in Coconut source)
            if _coconut_match_check_6:  #86 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #86 (line in Coconut source)
                last = _coconut_match_set_name_last  #86 (line in Coconut source)
                low = _coconut_match_set_name_low  #86 (line in Coconut source)
# each component's last first coefficient, which the next is a difference from
                before = [0,] * len(parts)  #88 (line in Coconut source)

                @_coconut_tco  #90 (line in Coconut source)
                @_coconut_match_params('2 bits, _coconut_match_arg_1, i, block')  #90 (line in Coconut source)
                def read(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #90 (line in Coconut source)
                    _coconut_match_check_2 = False  #90 (line in Coconut source)
                    if TYPE_CHECKING:  #90 (line in Coconut source)
                        _coconut_match_set_name_bits = _coconut_sentinel  #90 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_sentinel  #90 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_sentinel  #90 (line in Coconut source)
                        _coconut_match_set_name_block = _coconut_sentinel  #90 (line in Coconut source)
                        bits = _coconut_sentinel  #90 (line in Coconut source)
                        at = _coconut_sentinel  #90 (line in Coconut source)
                        i = _coconut_sentinel  #90 (line in Coconut source)
                        block = _coconut_sentinel  #90 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("bits" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("block" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                        _coconut_match_set_name_bits = _coconut_match_args[0]  #90 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[1]  #90 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("i")  #90 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("block")  #90 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #90 (line in Coconut source)
                            _coconut_match_set_name_at = _coconut_match_temp_3[0]  #90 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_temp_4  #90 (line in Coconut source)
                            _coconut_match_set_name_block = _coconut_match_temp_5  #90 (line in Coconut source)
                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                _coconut_match_check_2 = True  #90 (line in Coconut source)
                    if _coconut_match_check_2:  #90 (line in Coconut source)
                        bits = _coconut_match_set_name_bits  #90 (line in Coconut source)
                        at = _coconut_match_set_name_at  #90 (line in Coconut source)
                        i = _coconut_match_set_name_i  #90 (line in Coconut source)
                        block = _coconut_match_set_name_block  #90 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #90 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def read(bits, (at, _), i, block):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #90 (line in Coconut source)
                    if _coconut_match_check_2 is False:  #90 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def read(bits, (at, _), i, block):', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)

                    _, firsts, others = parts[i]  #91 (line in Coconut source)
                    change, after = _number(bits, firsts, at)  #92 (line in Coconut source)
                    before[i] += change  # NOQA (only while a scan is being read)  #93 (line in Coconut source)
                    block[0] = before[i] << low  # NOQA (only while the scans are being read)  #94 (line in Coconut source)
                    if last:  #95 (line in Coconut source)
                        return _coconut_tail_call_of(_others)(bits, others, block, after, 1, last, low)  #95 (line in Coconut source)
                    return (after, 0)  #95 (line in Coconut source)

                if TYPE_CHECKING:  #90 (line in Coconut source)
                    @_coconut_match_signature(read)  # type: ignore  #90 (line in Coconut source)
                    def read(bits: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /, i: _coconut.typing.Any, block: _coconut.typing.Any): ...  #90 (line in Coconut source)


                return read  #97 (line in Coconut source)

        if not _coconut_match_check_6:  #98 (line in Coconut source)
            if not TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Scan)) if _coconut_match_args_len == 1 else False  #98 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #98 (line in Coconut source)
                if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #98 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Scan):  #98 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Scan and _coconut.len(_coconut_match_temp_14) == 5 else _coconut_match_data_fields(_coconut_match_temp_14, Scan, 'Scan', 5)  #98 (line in Coconut source)
                        if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_15[1] == 0):  #98 (line in Coconut source)
                            _coconut_match_set_name_low = _coconut_match_temp_15[4]  #98 (line in Coconut source)
                            if not _coconut_match_kwargs:  #98 (line in Coconut source)
                                _coconut_match_check_6 = True  #98 (line in Coconut source)
                if _coconut_match_check_6:  #98 (line in Coconut source)
                    low = _coconut_match_set_name_low  #98 (line in Coconut source)

                    @_coconut_match_params('3 bits, _coconut_match_arg_1, _coconut_match_arg_2, block')  #99 (line in Coconut source)
                    def read_bit(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #99 (line in Coconut source)
                        _coconut_match_check_3 = False  #99 (line in Coconut source)
                        if TYPE_CHECKING:  #99 (line in Coconut source)
                            _coconut_match_set_name_bits = _coconut_sentinel  #99 (line in Coconut source)
                            _coconut_match_set_name_at = _coconut_sentinel  #99 (line in Coconut source)
                            _coconut_match_set_name_block = _coconut_sentinel  #99 (line in Coconut source)
                            bits = _coconut_sentinel  #99 (line in Coconut source)
                            at = _coconut_sentinel  #99 (line in Coconut source)
                            block = _coconut_sentinel  #99 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
                        if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("bits" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("block" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                            _coconut_match_set_name_bits = _coconut_match_args[0]  #99 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_args[1]  #99 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("block")  #99 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #99 (line in Coconut source)
                                _coconut_match_set_name_at = _coconut_match_temp_6[0]  #99 (line in Coconut source)
                                _coconut_match_set_name_block = _coconut_match_temp_7  #99 (line in Coconut source)
                                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                                    _coconut_match_check_3 = True  #99 (line in Coconut source)
                        if _coconut_match_check_3:  #99 (line in Coconut source)
                            bits = _coconut_match_set_name_bits  #99 (line in Coconut source)
                            at = _coconut_match_set_name_at  #99 (line in Coconut source)
                            block = _coconut_match_set_name_block  #99 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #99 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def read_bit(bits, (at, _), _, block):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)
                        if _coconut_match_check_3 is False:  #99 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def read_bit(bits, (at, _), _, block):', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)

                        block[0] |= (bits[at >> 3] >> 7 - (at & 7) & 1) << low  # NOQA (only while the scans are being read)  #100 (line in Coconut source)
                        return (at + 1, 0)  #101 (line in Coconut source)

                    if TYPE_CHECKING:  #99 (line in Coconut source)
                        @_coconut_match_signature(read_bit)  # type: ignore  #99 (line in Coconut source)
                        def read_bit(bits: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, _coconut_match_arg_2: _coconut.typing.Any, /, block: _coconut.typing.Any): ...  #99 (line in Coconut source)


                    return read_bit  #103 (line in Coconut source)

        if not _coconut_match_check_6:  #104 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #104 (line in Coconut source)
                if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #104 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Scan):  #104 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Scan and _coconut.len(_coconut_match_temp_16) == 5 else _coconut_match_data_fields(_coconut_match_temp_16, Scan, 'Scan', 5)  #104 (line in Coconut source)
                        if (_coconut_match_temp_17 is not None) and (_coconut_match_temp_17[3] == 0):  #104 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_temp_17[0]  #104 (line in Coconut source)
                            _coconut_match_set_name_first = _coconut_match_temp_17[1]  #104 (line in Coconut source)
                            _coconut_match_set_name_last = _coconut_match_temp_17[2]  #104 (line in Coconut source)
                            _coconut_match_set_name_low = _coconut_match_temp_17[4]  #104 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 1):  #104 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_temp_18[0]  #104 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 3):  #104 (line in Coconut source)
                                    _coconut_match_set_name_others = _coconut_match_temp_19[2]  #104 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                                        _coconut_match_check_6 = True  #104 (line in Coconut source)
                if _coconut_match_check_6:  #104 (line in Coconut source)
                    others = _coconut_match_set_name_others  #104 (line in Coconut source)
                    first = _coconut_match_set_name_first  #104 (line in Coconut source)
                    last = _coconut_match_set_name_last  #104 (line in Coconut source)
                    low = _coconut_match_set_name_low  #104 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #104 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _reader:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)

                    @_coconut_tco  #108 (line in Coconut source)
                    @_coconut_match_params('3 bits, _coconut_match_arg_1, _coconut_match_arg_2, block')  #108 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)
                        _coconut_match_check_4 = False  #108 (line in Coconut source)
                        if TYPE_CHECKING:  #108 (line in Coconut source)
                            _coconut_match_set_name_bits = _coconut_sentinel  #108 (line in Coconut source)
                            _coconut_match_set_name_at = _coconut_sentinel  #108 (line in Coconut source)
                            _coconut_match_set_name_run = _coconut_sentinel  #108 (line in Coconut source)
                            _coconut_match_set_name_block = _coconut_sentinel  #108 (line in Coconut source)
                            bits = _coconut_sentinel  #108 (line in Coconut source)
                            at = _coconut_sentinel  #108 (line in Coconut source)
                            run = _coconut_sentinel  #108 (line in Coconut source)
                            block = _coconut_sentinel  #108 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
                        if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("bits" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("block" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                            _coconut_match_set_name_bits = _coconut_match_args[0]  #108 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_args[1]  #108 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("block")  #108 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #108 (line in Coconut source)
                                _coconut_match_set_name_at = _coconut_match_temp_8[0]  #108 (line in Coconut source)
                                _coconut_match_set_name_run = _coconut_match_temp_8[1]  #108 (line in Coconut source)
                                _coconut_match_set_name_block = _coconut_match_temp_9  #108 (line in Coconut source)
                                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                    _coconut_match_check_4 = True  #108 (line in Coconut source)
                        if _coconut_match_check_4:  #108 (line in Coconut source)
                            bits = _coconut_match_set_name_bits  #108 (line in Coconut source)
                            at = _coconut_match_set_name_at  #108 (line in Coconut source)
                            run = _coconut_match_set_name_run  #108 (line in Coconut source)
                            block = _coconut_match_set_name_block  #108 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #108 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (bits, (at, run), _, block) =>\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)
                        if _coconut_match_check_4 is False:  #108 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (bits, (at, run), _, block) =>', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)
                        if run:  #110 (line in Coconut source)
                            return (at, run  #109 (line in Coconut source)
                                - 1)  #110 (line in Coconut source)
                        return _coconut_tail_call_of(_others)(bits, others, block, at, first, last, low)  #111 (line in Coconut source)

                    return (_coconut_lambda_1)  #104 (line in Coconut source)

        if not _coconut_match_check_6:  #108 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #108 (line in Coconut source)
                if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #108 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Scan):  #108 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Scan and _coconut.len(_coconut_match_temp_20) == 5 else _coconut_match_data_fields(_coconut_match_temp_20, Scan, 'Scan', 5)  #108 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #108 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_21[0]  #108 (line in Coconut source)
                            _coconut_match_set_name_first = _coconut_match_temp_21[1]  #108 (line in Coconut source)
                            _coconut_match_set_name_last = _coconut_match_temp_21[2]  #108 (line in Coconut source)
                            _coconut_match_set_name_low = _coconut_match_temp_21[4]  #108 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 1):  #108 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_match_temp_22[0]  #108 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 3):  #108 (line in Coconut source)
                                    _coconut_match_set_name_others = _coconut_match_temp_23[2]  #108 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                        _coconut_match_check_6 = True  #108 (line in Coconut source)
                if _coconut_match_check_6:  #108 (line in Coconut source)
                    others = _coconut_match_set_name_others  #108 (line in Coconut source)
                    first = _coconut_match_set_name_first  #108 (line in Coconut source)
                    last = _coconut_match_set_name_last  #108 (line in Coconut source)
                    low = _coconut_match_set_name_low  #108 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #108 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _reader:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)

                    @_coconut_tco  #113 (line in Coconut source)
                    @_coconut_match_params('3 bits, _coconut_match_arg_1, _coconut_match_arg_2, block')  #113 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
                        _coconut_match_check_5 = False  #113 (line in Coconut source)
                        if TYPE_CHECKING:  #113 (line in Coconut source)
                            _coconut_match_set_name_bits = _coconut_sentinel  #113 (line in Coconut source)
                            _coconut_match_set_name_at = _coconut_sentinel  #113 (line in Coconut source)
                            _coconut_match_set_name_run = _coconut_sentinel  #113 (line in Coconut source)
                            _coconut_match_set_name_block = _coconut_sentinel  #113 (line in Coconut source)
                            bits = _coconut_sentinel  #113 (line in Coconut source)
                            at = _coconut_sentinel  #113 (line in Coconut source)
                            run = _coconut_sentinel  #113 (line in Coconut source)
                            block = _coconut_sentinel  #113 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
                        if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("bits" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("block" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                            _coconut_match_set_name_bits = _coconut_match_args[0]  #113 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_args[1]  #113 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("block")  #113 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #113 (line in Coconut source)
                                _coconut_match_set_name_at = _coconut_match_temp_10[0]  #113 (line in Coconut source)
                                _coconut_match_set_name_run = _coconut_match_temp_10[1]  #113 (line in Coconut source)
                                _coconut_match_set_name_block = _coconut_match_temp_11  #113 (line in Coconut source)
                                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                    _coconut_match_check_5 = True  #113 (line in Coconut source)
                        if _coconut_match_check_5:  #113 (line in Coconut source)
                            bits = _coconut_match_set_name_bits  #113 (line in Coconut source)
                            at = _coconut_match_set_name_at  #113 (line in Coconut source)
                            run = _coconut_match_set_name_run  #113 (line in Coconut source)
                            block = _coconut_match_set_name_block  #113 (line in Coconut source)
                        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #113 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (bits, (at, run), _, block) =>\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)
                        if _coconut_match_check_5 is False:  #113 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (bits, (at, run), _, block) =>', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)
                        if run:  #113 (line in Coconut source)
                            return (_refined(bits, block, at, first, last, low, 64)[0], run - 1)  #113 (line in Coconut source)
                        return _coconut_tail_call_of(_refine)(bits, others, block, at, first, last, low)  #113 (line in Coconut source)

                    return (_coconut_lambda_2)  #108 (line in Coconut source)

        if not _coconut_match_check_6:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_6 = True  #113 (line in Coconut source)
            if _coconut_match_check_6:  #113 (line in Coconut source)

                raise ValueError("the scan has too many components")  #114 (line in Coconut source)



        if _coconut_match_check_6 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reader:', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)




def _number(bits: bytes, lookup: Lookup, at: int) -> (_coconut.typing.Tuple[int, int]):  #117 (line in Coconut source)
    """A number, and where what's after it starts."""  #118 (line in Coconut source)
    word, left = int.from_bytes(bits[at >> 3:(at >> 3) + 5], "big"), 40 - (at & 7)  #119 (line in Coconut source)
    length, _, size = lookup[word >> left - 16 & 0xFFFF]  #120 (line in Coconut source)
    return (_signed(word >> left - length - size, size), at + length + size)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #117 (line in Coconut source)


def _signed(word: int, size: int) -> int:  #124 (line in Coconut source)
    """The number that the last size bits stand for: those that start with a 0 are negative."""  #125 (line in Coconut source)
    n = word & (1 << size) - 1  #126 (line in Coconut source)
    return n if not size or n >> size - 1 else n + 1 - (1 << size)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signed)  #124 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _others(bits: bytes, lookup: Lookup, block: Block, at: int, i: int, last: int, low: int) -> _Place:  #130 (line in Coconut source)
    """Read the coefficients from i on."""  #131 (line in Coconut source)
    while True:  #130 (line in Coconut source)
        if i > last:  #132 (line in Coconut source)
            return (at, 0)  #133 (line in Coconut source)
        word, left = int.from_bytes(bits[at >> 3:(at >> 3) + 5], "big"), 40 - (at & 7)  #134 (line in Coconut source)
        length, zeros, size = lookup[word >> left - 16 & 0xFFFF]  #135 (line in Coconut source)
        if size:  #136 (line in Coconut source)
            n = word >> left - length - size & (1 << size) - 1  #137 (line in Coconut source)
            block[ZIGZAG[i + zeros]] = (n if n >> size - 1 else n + 1 - (1 << size)) << low  # NOQA (the same)  #138 (line in Coconut source)
            try:  #139 (line in Coconut source)
                _coconut_tre_check_0 = _others is _coconut_recursive_func_0  #139 (line in Coconut source)
            except _coconut.NameError:  #139 (line in Coconut source)
                _coconut_tre_check_0 = False  #139 (line in Coconut source)
            if _coconut_tre_check_0:  #139 (line in Coconut source)
                (bits, lookup, block, at, i, last, low,) = (bits, lookup, block, at + length + size, i + zeros + 1, last, low,)  #139 (line in Coconut source)
                continue  #139 (line in Coconut source)
            else:  #139 (line in Coconut source)
                return _coconut_tail_call_of(_others)(bits, lookup, block, at + length + size, i + zeros + 1, last, low)  #139 (line in Coconut source)

        if zeros == 15:  #140 (line in Coconut source)
            try:  #141 (line in Coconut source)
                _coconut_tre_check_0 = _others is _coconut_recursive_func_0  #141 (line in Coconut source)
            except _coconut.NameError:  #141 (line in Coconut source)
                _coconut_tre_check_0 = False  #141 (line in Coconut source)
            if _coconut_tre_check_0:  #141 (line in Coconut source)
                (bits, lookup, block, at, i, last, low,) = (bits, lookup, block, at + length, i + 16, last, low,)  #141 (line in Coconut source)
                continue  #141 (line in Coconut source)
            else:  #141 (line in Coconut source)
                return _coconut_tail_call_of(_others)(bits, lookup, block, at + length, i + 16, last, low)  #141 (line in Coconut source)

# the rest of the block is zeros, and so are this many more blocks
        run = (1 << zeros) - 1 + (word >> left - length - zeros & (1 << zeros) - 1)  #143 (line in Coconut source)
        return (at + length + zeros, run)  #144 (line in Coconut source)
        return None  #130 (line in Coconut source)


_coconut_recursive_func_0 = _others  #130 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_others)  #130 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _refine(bits: bytes, lookup: Lookup, block: Block, at: int, i: int, last: int, low: int) -> _Place:  #147 (line in Coconut source)
    """Read one more bit of the coefficients from i on."""  #148 (line in Coconut source)
    while True:  #147 (line in Coconut source)
        if i > last:  #149 (line in Coconut source)
            return (at, 0)  #150 (line in Coconut source)
        word, left = int.from_bytes(bits[at >> 3:(at >> 3) + 5], "big"), 40 - (at & 7)  #151 (line in Coconut source)
        length, zeros, size = lookup[word >> left - 16 & 0xFFFF]  #152 (line in Coconut source)
        if not size and zeros < 15:  #153 (line in Coconut source)
            run = (1 << zeros) - 1 + (word >> left - length - zeros & (1 << zeros) - 1)  #154 (line in Coconut source)
            return (_refined(bits, block, at + length + zeros, i, last, low, 64)[0], run)  #155 (line in Coconut source)
        after, place = _refined(bits, block, at + length + bool(size), i, last, low, zeros)  #156 (line in Coconut source)
        if size and place <= last:  #157 (line in Coconut source)
            block[ZIGZAG[place]] = 1 << low if word >> left - length - 1 & 1 else -1 << low  # NOQA (the same)  #158 (line in Coconut source)
        try:  #159 (line in Coconut source)
            _coconut_tre_check_0 = _refine is _coconut_recursive_func_1  #159 (line in Coconut source)
        except _coconut.NameError:  #159 (line in Coconut source)
            _coconut_tre_check_0 = False  #159 (line in Coconut source)
        if _coconut_tre_check_0:  #159 (line in Coconut source)
            (bits, lookup, block, at, i, last, low,) = (bits, lookup, block, after, place + 1, last, low,)  #159 (line in Coconut source)
            continue  #159 (line in Coconut source)
        else:  #159 (line in Coconut source)
            return _coconut_tail_call_of(_refine)(bits, lookup, block, after, place + 1, last, low)  #159 (line in Coconut source)
        return None  #147 (line in Coconut source)


_coconut_recursive_func_1 = _refine  #147 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refine)  #147 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _refined(bits: bytes, block: Block, at: int, i: int, last: int, low: int, zeros: int) -> (_coconut.typing.Tuple[int, int]):  #162 (line in Coconut source)
    """Read a bit for each coefficient that isn't zero, up to the one after that many zeros."""  #163 (line in Coconut source)
    while True:  #162 (line in Coconut source)
        if i > last:  #164 (line in Coconut source)
            return (at, i)  #165 (line in Coconut source)
        before = block[ZIGZAG[i]]  #166 (line in Coconut source)
        if before:  #167 (line in Coconut source)
            if bits[at >> 3] >> 7 - (at & 7) & 1 and not before >> low & 1:  #168 (line in Coconut source)
                block[ZIGZAG[i]] = before + (1 << low if before > 0 else -1 << low)  # NOQA (the same)  #169 (line in Coconut source)
            try:  #170 (line in Coconut source)
                _coconut_tre_check_0 = _refined is _coconut_recursive_func_2  #170 (line in Coconut source)
            except _coconut.NameError:  #170 (line in Coconut source)
                _coconut_tre_check_0 = False  #170 (line in Coconut source)
            if _coconut_tre_check_0:  #170 (line in Coconut source)
                (bits, block, at, i, last, low, zeros,) = (bits, block, at + 1, i + 1, last, low, zeros,)  #170 (line in Coconut source)
                continue  #170 (line in Coconut source)
            else:  #170 (line in Coconut source)
                return _coconut_tail_call_of(_refined)(bits, block, at + 1, i + 1, last, low, zeros)  #170 (line in Coconut source)

        if zeros:  #171 (line in Coconut source)
            try:  #171 (line in Coconut source)
                _coconut_tre_check_0 = _refined is _coconut_recursive_func_2  #171 (line in Coconut source)
            except _coconut.NameError:  #171 (line in Coconut source)
                _coconut_tre_check_0 = False  #171 (line in Coconut source)
            if _coconut_tre_check_0:  #171 (line in Coconut source)
                (bits, block, at, i, last, low, zeros,) = (bits, block, at, i + 1, last, low, zeros - 1,)  #171 (line in Coconut source)
                continue  #171 (line in Coconut source)
            else:  #171 (line in Coconut source)
                return _coconut_tail_call_of(_refined)(bits, block, at, i + 1, last, low, zeros - 1)  #171 (line in Coconut source)
        return (at, i)  #171 (line in Coconut source)
        return None  #162 (line in Coconut source)


_coconut_recursive_func_2 = _refined  #162 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refined)  #162 (line in Coconut source)


__all__ = [  #174 (line in Coconut source)
    "Block",  #175 (line in Coconut source)
    "Component",  #176 (line in Coconut source)
    "Scan",  #177 (line in Coconut source)
    "read_scan"]  #178 (line in Coconut source)
