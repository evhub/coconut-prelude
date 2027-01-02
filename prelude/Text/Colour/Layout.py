#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3cb97156

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Colour/Layout.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Colour.Layout: tables of chunks (the safe-coloured-text-layout package).

    renderTable(table([
        [[fore(green, "ok")], ["test_list"]],
        [[fore(red, "failed")], ["test_map"]],
    ]))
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



from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.deriving import Read  #10 (line in Coconut source)
from prelude.Text.Colour.Chunk import _as_chunk  #11 (line in Coconut source)
from prelude.Text.Colour.Chunk import _Chunk  #11 (line in Coconut source)
from prelude.Text.Colour.Chunk import Chunk  #11 (line in Coconut source)
from prelude.Text.Colour.Chunk import chunk  #11 (line in Coconut source)
from prelude.Text.Colour.Chunk import chunkWidth  #11 (line in Coconut source)
from prelude.Text.Colour.Chunk import Colour  #11 (line in Coconut source)
from prelude.Text.Colour.Chunk import unlinesChunks  #11 (line in Coconut source)


@deriving(Read)  #22 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('TableBackground'))  #23 (line in Coconut source)
class _coconut_union_TableBackground(_coconut.union_base):  #23 (line in Coconut source)
    """
    data TableBackground = SingleColour Colour | Bicolour (Maybe Colour) (Maybe Colour)
    -- one colour, or one for even rows (starting with the first) and another for odd ones
    """  #27 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SingleColour], _coconut.typing.Type[Bicolour]], ...]]'  #23 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TableBackground]]'  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        _coconut_union_variants = ('SingleColour', 'Bicolour')  #23 (line in Coconut source)
class SingleColour(_coconut_union_TableBackground, _coconut.NamedTuple("SingleColour", [("colour", 'Colour')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('colour',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        colour: Colour  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (colour,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('colour',))  #29 (line in Coconut source)
class Bicolour(_coconut_union_TableBackground, _coconut.NamedTuple("Bicolour", [("even", '_coconut.typing.Optional[Colour]'), ("odd", '_coconut.typing.Optional[Colour]')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('even', 'odd')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        even: _coconut.typing.Optional[Colour]  #30 (line in Coconut source)
        odd: _coconut.typing.Optional[Colour]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (even, odd,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('even', 'odd'))  #30 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    TableBackground: _coconut.typing.TypeAlias = SingleColour | Bicolour  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union_TableBackground.__union_variants__ = (SingleColour, Bicolour)  #23 (line in Coconut source)
    _coconut_union_TableBackground.__union__ = _coconut_union_TableBackground  #23 (line in Coconut source)
    TableBackground = _coconut_union_TableBackground  #23 (line in Coconut source)

class Table(_coconut.NamedTuple("Table", [("cells", '_coconut.typing.Sequence[_coconut.typing.Sequence[_coconut.typing.Sequence[_Chunk]]]'), ("columnSeparator", '_Chunk'), ("background", '_coconut.typing.Optional[TableBackground]')])):  #33 (line in Coconut source)
    """
    data Table = Table {tableCells :: [[[Chunk]]], tableColumnSeparator :: Chunk, tableBackground :: Maybe TableBackground}
    -- rows of cells, each of which is some chunks
    """  #41 (line in Coconut source)


    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('cells', 'columnSeparator', 'background')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        cells: _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut.typing.Sequence[_Chunk]]]  #33 (line in Coconut source)
        columnSeparator: _Chunk  #33 (line in Coconut source)
        background: _coconut.typing.Optional[TableBackground]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cells, columnSeparator, background,) = _coconut.data_field_getters(3)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    def __new__(cls,  #33 (line in Coconut source)
        cells: _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut.typing.Sequence[_Chunk]]],  #34 (line in Coconut source)
        columnSeparator: _Chunk=chunk(" "),  #35 (line in Coconut source)
        background: _coconut.typing.Optional[TableBackground]=None):  #36 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (cells, columnSeparator, background))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #33 (line in Coconut source)
        _field_defaults = {"columnSeparator": __new__.__defaults__[0], "background": __new__.__defaults__[1]}  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cells', 'columnSeparator', 'background'))  #33 (line in Coconut source)

def table(cells: _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut.typing.Sequence[_Chunk]]]) -> Table:  #44 (line in Coconut source)
    """
    table :: [[[Chunk]]] -> Table
    """  #47 (line in Coconut source)
    return Table(cells)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #44 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    def _background(background: _coconut.typing.Optional[TableBackground], row: int) -> _coconut.typing.Optional[Colour]:  #51 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #51 (line in Coconut source)
            if background is None or _coconut.isinstance(background, SingleColour) or _coconut.isinstance(background, Bicolour):  #51 (line in Coconut source)
                pass  #51 (line in Coconut source)
            else:  #51 (line in Coconut source)
                _coconut.match_must_be_total(background)  #51 (line in Coconut source)
        if background is None:  #53 (line in Coconut source)
            return None  #53 (line in Coconut source)
        if _coconut.isinstance(background, SingleColour):  #54 (line in Coconut source)
            colour = background.colour  #54 (line in Coconut source)
            return colour  #54 (line in Coconut source)
        if _coconut.isinstance(background, Bicolour):  #55 (line in Coconut source)
            even = background.even  #55 (line in Coconut source)
            odd = background.odd  #55 (line in Coconut source)
            return odd if row % 2 else even  #55 (line in Coconut source)


        raise _coconut.NotImplementedError  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    @_coconut_match_params('1 background, row', {"background": '_coconut.typing.Optional[TableBackground]', "row": 'int', "return": '_coconut.typing.Optional[Colour]'})  #51 (line in Coconut source)
    def _background(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if _coconut_match_args_len == 2:  #53 (line in Coconut source)
                if _coconut_match_args[0] is None:  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)

                return None  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 2:  #54 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, SingleColour):  #54 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, SingleColour, 'SingleColour', 1)  #54 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #54 (line in Coconut source)
                        _coconut_match_set_name_colour = _coconut_match_temp_1[0]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                colour = _coconut_match_set_name_colour  #54 (line in Coconut source)

                return colour  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("row" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #55 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("row")  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Bicolour):  #55 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_2, Bicolour, 'Bicolour', 2)  #55 (line in Coconut source)
                    _coconut_match_set_name_row = _coconut_match_temp_3  #55 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #55 (line in Coconut source)
                        _coconut_match_set_name_even = _coconut_match_temp_4[0]  #55 (line in Coconut source)
                        _coconut_match_set_name_odd = _coconut_match_temp_4[1]  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                even = _coconut_match_set_name_even  #55 (line in Coconut source)
                odd = _coconut_match_set_name_odd  #55 (line in Coconut source)
                row = _coconut_match_set_name_row  #55 (line in Coconut source)

                return odd if row % 2 else even  #55 (line in Coconut source)



        if _coconut_match_check_0 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _background', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




@_coconut_tco  #58 (line in Coconut source)
def _over(background: _coconut.typing.Optional[Colour], c: _Chunk) -> Chunk:  #58 (line in Coconut source)
    """c, on this background unless it has its own."""  #59 (line in Coconut source)
    _coconut_where_text_0, _coconut_where_style_0 = _as_chunk(c)  #61 (line in Coconut source)


    return _coconut_tail_call_of(Chunk)(_coconut_where_text_0, _coconut_where_style_0._replace(background=((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := _coconut_where_style_0.background) else background if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else background if (__coconut_none_coalesce_0__ := _coconut_where_style_0.background) is None else __coconut_none_coalesce_0__)))  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over)  #58 (line in Coconut source)


def _width(cell: _coconut.typing.Sequence[_Chunk]) -> int:  #64 (line in Coconut source)
    return ((sum)(  #67 (line in Coconut source)
        (map)(chunkWidth, cell)))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #64 (line in Coconut source)


def renderTableLines(t: Table) -> _coconut.typing.Sequence[_coconut.typing.Sequence[Chunk]]:  #71 (line in Coconut source)
    """
    renderTableLines :: Table -> [[Chunk]]
    """  #74 (line in Coconut source)
    _coconut_where_widths_0 = [  #87 (line in Coconut source)
        (max)((map)(_width, column))  #88 (line in Coconut source)
        for column in zip_longest(*t.cells, fillvalue=())]  #89 (line in Coconut source)


    return [[  #75 (line in Coconut source)
            _over(_background(t.background, i), c)  #77 (line in Coconut source)
            for j, (cell, width) in enumerate(zip_longest(row, _coconut_where_widths_0, fillvalue=()))  #78 (line in Coconut source)
            for c in (  #79 (line in Coconut source)
                *([t.columnSeparator,] if j else []),  #80 (line in Coconut source)
                *cell,  #81 (line in Coconut source)
                " " * (int(width or 0) - _width(cell)))]  #82 (line in Coconut source)
        for i, row in enumerate(t.cells)]  #85 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTableLines)  #71 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def renderTable(t: Table) -> _coconut.typing.Sequence[Chunk]:  #93 (line in Coconut source)
    """
    renderTable :: Table -> [Chunk]
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(unlinesChunks)(renderTableLines(t))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTable)  #93 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def layoutAsTable(cells: _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut.typing.Sequence[_Chunk]]]) -> _coconut.typing.Sequence[Chunk]:  #100 (line in Coconut source)
    """
    layoutAsTable :: [[[Chunk]]] -> [Chunk]
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(renderTable)(table(cells))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutAsTable)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def layoutAsTableLines(cells: _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut.typing.Sequence[_Chunk]]]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[Chunk]]:  #107 (line in Coconut source)
    """
    layoutAsTableLines :: [[[Chunk]]] -> [[Chunk]]
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(renderTableLines)(table(cells))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutAsTableLines)  #107 (line in Coconut source)


__all__ = [  #114 (line in Coconut source)
    "Bicolour",  #115 (line in Coconut source)
    "layoutAsTable",  #116 (line in Coconut source)
    "layoutAsTableLines",  #117 (line in Coconut source)
    "renderTable",  #118 (line in Coconut source)
    "renderTableLines",  #119 (line in Coconut source)
    "SingleColour",  #120 (line in Coconut source)
    "table",  #121 (line in Coconut source)
    "Table",  #122 (line in Coconut source)
    "TableBackground"]  #123 (line in Coconut source)
