#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9eb1e900

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Text/Layout/Table/Cell/Formatted.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Layout.Table.Cell.Formatted (the table-layout package): text with something
around it that doesn't take up any space, such as colors.

    red = s => formatted(setSGRCode([SetColor(...)]), plain(s), setSGRCode([Reset()]))

    gridString([defColSpec, numCol], [["Jim", "1203"], ["Jack", red("-959000")]])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import AlignInfo  #13 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import buildCell  #13 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import dropBoth  #13 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import measureAlignment  #13 (line in Coconut source)
from prelude.Text.Layout.Table.Cell import visibleLength  #13 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #18 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_type_first_Formatted(_coconut.type_first['Formatted']): pass  # pyright: ignore[reportMissingTypeArgument]  #18 (line in Coconut source)
class _coconut_union_Formatted(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
    """
    data Formatted a
    """  #21 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    if TYPE_CHECKING:  #18 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Formatted[_coconut.typing.Any]], ...]]'  #18 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Formatted[_coconut.typing.Any]]]'  #18 (line in Coconut source)
    else:  #18 (line in Coconut source)
        _coconut_union_variants = ('_Concat', '_Plain', '_Format')  #18 (line in Coconut source)

    @staticmethod  #27 (line in Coconut source)
    def __mempty__() -> Formatted[T.Any]:  #28 (line in Coconut source)
        return _Concat(())  #28 (line in Coconut source)


    def __mappend__(self: _coconut.typing.Union[_Concat[_coconut_typevar_A_0], _Plain[_coconut_typevar_A_0], _Format[_coconut_typevar_A_0]], other: Formatted[_coconut_typevar_B_0]) -> Formatted[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  # pyright: ignore[reportGeneralTypeIssues]  #30 (line in Coconut source)
        parts = _parts(self) + _parts(other)  #31 (line in Coconut source)
        return parts[0] if len(parts) == 1 else _Concat(parts)  #32 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[_Concat[_coconut_typevar_A_0], _Plain[_coconut_typevar_A_0], _Format[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Formatted[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)
        return _coconut_tail_call_of(cataFormatted)(_Concat(()), _coconut_base_compose(tuple, (_Concat, 0, False)), _coconut_base_compose(func, (_Plain, 0, False)), _Format, self)  #35 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __toList__(self: _coconut.typing.Union[_Concat[_coconut_typevar_A_0], _Plain[_coconut_typevar_A_0], _Format[_coconut_typevar_A_0]]) -> T.List[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #37 (line in Coconut source)
        return _coconut_tail_call_of(cataFormatted)([],  #38 (line in Coconut source)
            (lambda xss: [x for xs in xss for x in xs]),  #40 (line in Coconut source)
            lambda x: [x,],  #41 (line in Coconut source)
            lambda _pre, xs, _suf: xs,  #42 (line in Coconut source)
            self)  #43 (line in Coconut source)


    def __visibleLength__(self: _coconut.typing.Union[_Concat[_coconut_typevar_A_0], _Plain[_coconut_typevar_A_0], _Format[_coconut_typevar_A_0]]) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)
        return sum(map(visibleLength, self.__toList__()))  #46 (line in Coconut source)


    def __measureAlignment__(self: _coconut.typing.Union[_Concat[_coconut_typevar_A_0], _Plain[_coconut_typevar_A_0], _Format[_coconut_typevar_A_0]], pred: _coconut.typing.Callable[[str], bool]) -> AlignInfo:  # pyright: ignore[reportGeneralTypeIssues]  #48 (line in Coconut source)
        return reduce(_coconut_partial(_measured, pred), self.__toList__(), AlignInfo(0, nothing))  #49 (line in Coconut source)


    def __buildCell__(self: _coconut.typing.Union[_Concat[_coconut_typevar_A_0], _Plain[_coconut_typevar_A_0], _Format[_coconut_typevar_A_0]], l: int, r: int) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
        _coconut_where_built_0 = _build(  #52 (line in Coconut source)
            ((_trimmed)(True, max(0, -r),  #56 (line in Coconut source)
            ((_trimmed)(False, max(0, -l),  #54 (line in Coconut source)
            self))[1]))[  #53 (line in Coconut source)
            1])  #57 (line in Coconut source)


        return " " * l + _coconut_where_built_0 + " " * r  #51 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #18 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Formatted = _coconut.class_named(_coconut_py_str('Formatted'))(_coconut_union_Formatted)  #18 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_tuple__Concat(_coconut.typing.Tuple['T.Tuple[Formatted[_coconut_typevar_A_0], ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        pass  #22 (line in Coconut source)
    class _coconut_data_fields__Concat(_coconut_type_first_Formatted, _coconut_data_tuple__Concat[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('parts',)  #22 (line in Coconut source)
        def __new__(cls, parts: 'T.Tuple[Formatted[_coconut_typevar_A_0], ...]'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def parts(self) -> 'T.Tuple[Formatted[_coconut_typevar_A_0], ...]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields__Concat(_coconut.NamedTuple("_Concat", [("parts", 'T.Tuple[Formatted[_coconut_typevar_A_0], ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class _Concat(_coconut_union_Formatted[_coconut_typevar_A_0], _coconut_data_fields__Concat[_coconut_typevar_A_0], _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('parts',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        parts: T.Tuple[Formatted[_coconut_typevar_A_0], ...]  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts',))  #22 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_tuple__Plain(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        pass  #23 (line in Coconut source)
    class _coconut_data_fields__Plain(_coconut_type_first_Formatted, _coconut_data_tuple__Plain[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('value',)  #23 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields__Plain(_coconut.NamedTuple("_Plain", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class _Plain(_coconut_union_Formatted[_coconut_typevar_A_0], _coconut_data_fields__Plain[_coconut_typevar_A_0], _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('value',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        value: _coconut_typevar_A_0  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #23 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_tuple__Format(_coconut.typing.Tuple['str', 'Formatted[_coconut_typevar_A_0]', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        pass  #24 (line in Coconut source)
    class _coconut_data_fields__Format(_coconut_type_first_Formatted, _coconut_data_tuple__Format[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('prefix', 'content', 'suffix')  #24 (line in Coconut source)
        def __new__(cls, prefix: 'str', content: 'Formatted[_coconut_typevar_A_0]', suffix: 'str'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def prefix(self) -> 'str':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def content(self) -> 'Formatted[_coconut_typevar_A_0]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def suffix(self) -> 'str':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields__Format(_coconut.NamedTuple("_Format", [("prefix", 'str'), ("content", 'Formatted[_coconut_typevar_A_0]'), ("suffix", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class _Format(_coconut_union_Formatted[_coconut_typevar_A_0], _coconut_data_fields__Format[_coconut_typevar_A_0], _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('prefix', 'content', 'suffix')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        prefix: str  #24 (line in Coconut source)
        content: Formatted[_coconut_typevar_A_0]  #24 (line in Coconut source)
        suffix: str  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefix, content, suffix,) = _coconut.data_field_getters(3)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefix', 'content', 'suffix'))  #24 (line in Coconut source)

if TYPE_CHECKING:  #18 (line in Coconut source)
    _coconut_never_type_Formatted: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple__Concat[_coconut.typing.Any], _coconut_data_tuple__Plain[_coconut.typing.Any], _coconut_data_tuple__Format[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #18 (line in Coconut source)
    Formatted: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Formatted, _Concat[_coconut_typevar_A_0], _Plain[_coconut_typevar_A_0], _Format[_coconut_typevar_A_0]]  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_union_Formatted.__union_variants__ = (_Concat, _Plain, _Format)  #18 (line in Coconut source)
    _coconut_union_Formatted.__union__ = _coconut_union_Formatted  #18 (line in Coconut source)
    Formatted = _coconut_union_Formatted  #18 (line in Coconut source)

if TYPE_CHECKING:  #61 (line in Coconut source)
    def _parts(x: Formatted[T.Any]) -> T.Tuple[Formatted[T.Any], ...]:  #61 (line in Coconut source)

        if _coconut.isinstance(x, _Concat):  #63 (line in Coconut source)
            parts = x.parts  #63 (line in Coconut source)
            return parts  #63 (line in Coconut source)
        return (x,)  #64 (line in Coconut source)


else:  #61 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'Formatted[T.Any]', "return": 'T.Tuple[Formatted[T.Any], ...]'})  #61 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Concat):  #63 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Concat and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, _Concat, '_Concat', 1)  #63 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #63 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_1[0]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #63 (line in Coconut source)

                return parts  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #64 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                x = _coconut_match_set_name_x  #64 (line in Coconut source)

                return (x,)  #64 (line in Coconut source)



        if _coconut_match_check_0 is False:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs)  #61 (line in Coconut source)




@_coconut_tco  #67 (line in Coconut source)
def _measured(pred: _coconut.typing.Callable[[str], bool], before: AlignInfo, cell: T.Any) -> AlignInfo:  #67 (line in Coconut source)
    """The alignment of what's been seen so far with another cell after it."""  #68 (line in Coconut source)
    _coconut_case_match_to_0 = before.after  #69 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #70 (line in Coconut source)
        _coconut_match_set_name_n = _coconut.unmatched  #70 (line in Coconut source)
        n = _coconut.unmatched  #70 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #70 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #70 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_3[0]  #70 (line in Coconut source)
            _coconut_case_match_check_0 = True  #70 (line in Coconut source)
    if _coconut_case_match_check_0:  #70 (line in Coconut source)
        n = _coconut_match_set_name_n  #70 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #70 (line in Coconut source)
        return _coconut_tail_call_of(AlignInfo)(before.before, Just(n + visibleLength(cell)))  #71 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #72 (line in Coconut source)
        if TYPE_CHECKING:  #72 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #72 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #72 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #72 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #72 (line in Coconut source)
                _coconut_case_match_check_0 = True  #72 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #72 (line in Coconut source)
            info = measureAlignment(pred, cell)  #73 (line in Coconut source)
            return _coconut_tail_call_of(info._replace)(before=before.before + info.before)  #74 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #69 (line in Coconut source)
        if TYPE_CHECKING:  #69 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #69 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #69 (line in Coconut source)
                _coconut.match_already_handled()  #69 (line in Coconut source)
            else:  #69 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #69 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #69 (line in Coconut source)
            assert not _coconut.isinstance(before.after, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #69 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_measured)  #67 (line in Coconut source)


if TYPE_CHECKING:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def _build(x: Formatted[T.Any]) -> str:  #77 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #77 (line in Coconut source)
            if _coconut.isinstance(x, _Concat) or _coconut.isinstance(x, _Plain) or _coconut.isinstance(x, _Format):  #77 (line in Coconut source)
                pass  #77 (line in Coconut source)
            else:  #77 (line in Coconut source)
                _coconut.match_must_be_total(x)  #77 (line in Coconut source)
        if _coconut.isinstance(x, _Concat):  #79 (line in Coconut source)
            parts = x.parts  #79 (line in Coconut source)
            return "".join(map(_build, parts))  #79 (line in Coconut source)
        if _coconut.isinstance(x, _Plain):  #80 (line in Coconut source)
            cell = x.value  #80 (line in Coconut source)
            return buildCell(cell)  #80 (line in Coconut source)
        if _coconut.isinstance(x, _Format):  #81 (line in Coconut source)
            prefix = x.prefix  #81 (line in Coconut source)
            _coconut_case_x_0 = x.content  #81 (line in Coconut source)
            suffix = x.suffix  #81 (line in Coconut source)
            return prefix + _build(_coconut_case_x_0) + suffix  #81 (line in Coconut source)


        raise _coconut.NotImplementedError  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Formatted[T.Any]', "return": 'str'})  #77 (line in Coconut source)
    def _build(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #77 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #77 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
        if not _coconut_match_check_1:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, _Concat):  #79 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Concat and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, _Concat, '_Concat', 1)  #79 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_6[0]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_1 = True  #79 (line in Coconut source)
            if _coconut_match_check_1:  #79 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #79 (line in Coconut source)

                return "".join(map(_build, parts))  #79 (line in Coconut source)

        if not _coconut_match_check_1:  #80 (line in Coconut source)
            if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, _Plain):  #80 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is _Plain and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, _Plain, '_Plain', 1)  #80 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_cell = _coconut_match_temp_8[0]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_1 = True  #80 (line in Coconut source)
            if _coconut_match_check_1:  #80 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #80 (line in Coconut source)

                return _coconut_tail_call_of(buildCell)(cell)  #80 (line in Coconut source)

        if not _coconut_match_check_1:  #81 (line in Coconut source)
            if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, _Format):  #81 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Format and _coconut.len(_coconut_match_temp_9) == 3 else _coconut_match_data_fields(_coconut_match_temp_9, _Format, '_Format', 3)  #81 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #81 (line in Coconut source)
                        _coconut_match_set_name_prefix = _coconut_match_temp_10[0]  #81 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[1]  #81 (line in Coconut source)
                        _coconut_match_set_name_suffix = _coconut_match_temp_10[2]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #81 (line in Coconut source)
                x = _coconut_match_set_name_x  #81 (line in Coconut source)
                suffix = _coconut_match_set_name_suffix  #81 (line in Coconut source)

                return prefix + _build(x) + suffix  #81 (line in Coconut source)



        if _coconut_match_check_1 is False:  #77 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _build', _coconut_match_args, _coconut_match_kwargs)  #77 (line in Coconut source)




if TYPE_CHECKING:  #84 (line in Coconut source)
    def _trimmed(at_end: bool, n: int, x: Formatted[T.Any]) -> (_coconut.typing.Tuple[int, Formatted[T.Any]]):  #84 (line in Coconut source)
        """How much is still to be taken off after taking n off one side, and what's left."""  #84 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #84 (line in Coconut source)
            if n == 0:  #84 (line in Coconut source)
                pass  #84 (line in Coconut source)
            else:  #84 (line in Coconut source)
                _coconut.match_unhandled(n)  #84 (line in Coconut source)
                if _coconut.isinstance(x, _Plain) or _coconut.isinstance(x, _Format) or _coconut.isinstance(x, _Concat):  #84 (line in Coconut source)
                    pass  #84 (line in Coconut source)
                else:  #84 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #84 (line in Coconut source)
        if n == 0:  #87 (line in Coconut source)
            return (0, x)  #87 (line in Coconut source)
        if _coconut.isinstance(x, _Plain):  #89 (line in Coconut source)
            cell = x.value  #89 (line in Coconut source)
            return (max(0, n - visibleLength(cell)),  #89 (line in Coconut source)
                _Plain(dropBoth(0 if at_end else n, n if at_end else 0, cell)))  #90 (line in Coconut source)
        if _coconut.isinstance(x, _Format):  #92 (line in Coconut source)
            prefix = x.prefix  #92 (line in Coconut source)
            _coconut_case_x_1 = x.content  #92 (line in Coconut source)
            suffix = x.suffix  #92 (line in Coconut source)
            _coconut_where_left_over_0, _coconut_where_inside_0 = _trimmed(at_end, n, _coconut_case_x_1)  #96 (line in Coconut source)
            return (_coconut_where_left_over_0, _Format(prefix, _coconut_where_inside_0, suffix))  #92 (line in Coconut source)

        if _coconut.isinstance(x, _Concat):  #97 (line in Coconut source)
            parts = x.parts  #97 (line in Coconut source)
            _coconut_where_start_0: (_coconut.typing.Tuple[int, T.Any]) = (n, None)  #101 (line in Coconut source)
            _coconut_where_steps_0 = list(scan(  #102 (line in Coconut source)
                (lambda state, part: _trimmed(at_end, state[0], part)),  #103 (line in Coconut source)
                parts[::-1] if at_end else parts, _coconut_where_start_0))  #104 (line in Coconut source)
            _coconut_where_trimmed_0 = [x for _, x in _coconut_where_steps_0[1:]]  #107 (line in Coconut source)


            return (  #99 (line in Coconut source)
                _coconut_where_steps_0[-1][0],  #98 (line in Coconut source)
                _Concat(tuple(_coconut_where_trimmed_0[::-1] if at_end else _coconut_where_trimmed_0)))  #99 (line in Coconut source)

        raise _coconut.NotImplementedError  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    @_coconut_match_params('0 at_end, n, x', {"at_end": 'bool', "n": 'int', "x": 'Formatted[T.Any]', "return": '(_coconut.typing.Tuple[int, Formatted[T.Any]])'})  #84 (line in Coconut source)
    def _trimmed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
        """How much is still to be taken off after taking n off one side, and what's left."""  #84 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #84 (line in Coconut source)
        if not _coconut_match_check_2:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                if _coconut_match_args[1] == 0:  #87 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_2 = True  #87 (line in Coconut source)
            if _coconut_match_check_2:  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)

                return (0, x)  #87 (line in Coconut source)

        if not _coconut_match_check_2:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("at_end" not in _coconut_match_kwargs) and ("n" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                _coconut_match_set_name_at_end = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[1]  #88 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _Plain):  #88 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Plain and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, _Plain, '_Plain', 1)  #88 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_cell = _coconut_match_temp_13[0]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_2 = True  #88 (line in Coconut source)
            if _coconut_match_check_2:  #88 (line in Coconut source)
                at_end = _coconut_match_set_name_at_end  #88 (line in Coconut source)
                n = _coconut_match_set_name_n  #88 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #88 (line in Coconut source)

                return (max(0, n - visibleLength(cell)),  #89 (line in Coconut source)
                    _Plain(dropBoth(0 if at_end else n, n if at_end else 0, cell)))  #90 (line in Coconut source)

        if not _coconut_match_check_2:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("at_end" not in _coconut_match_kwargs) and ("n" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                _coconut_match_set_name_at_end = _coconut_match_args[0]  #92 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[1]  #92 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _Format):  #92 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Format and _coconut.len(_coconut_match_temp_14) == 3 else _coconut_match_data_fields(_coconut_match_temp_14, _Format, '_Format', 3)  #92 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_prefix = _coconut_match_temp_15[0]  #92 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[1]  #92 (line in Coconut source)
                        _coconut_match_set_name_suffix = _coconut_match_temp_15[2]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_2 = True  #92 (line in Coconut source)
            if _coconut_match_check_2:  #92 (line in Coconut source)
                at_end = _coconut_match_set_name_at_end  #92 (line in Coconut source)
                n = _coconut_match_set_name_n  #92 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #92 (line in Coconut source)
                x = _coconut_match_set_name_x  #92 (line in Coconut source)
                suffix = _coconut_match_set_name_suffix  #92 (line in Coconut source)

                _coconut_where_left_over_0, _coconut_where_inside_0 = _trimmed(at_end, n, x)  #96 (line in Coconut source)
                return (_coconut_where_left_over_0, _Format(prefix, _coconut_where_inside_0, suffix))  #92 (line in Coconut source)


        if not _coconut_match_check_2:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("at_end" not in _coconut_match_kwargs) and ("n" not in _coconut_match_kwargs):  #97 (line in Coconut source)
                _coconut_match_set_name_at_end = _coconut_match_args[0]  #97 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[1]  #97 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, _Concat):  #97 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _Concat and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, _Concat, '_Concat', 1)  #97 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_17[0]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_2 = True  #97 (line in Coconut source)
            if _coconut_match_check_2:  #97 (line in Coconut source)
                at_end = _coconut_match_set_name_at_end  #97 (line in Coconut source)
                n = _coconut_match_set_name_n  #97 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #97 (line in Coconut source)

                _coconut_where_start_0: (_coconut.typing.Tuple[int, T.Any]) = (n, None)  #101 (line in Coconut source)
                _coconut_where_steps_0 = list(scan(  #102 (line in Coconut source)
                    (lambda state, part: _trimmed(at_end, state[0], part)),  #103 (line in Coconut source)
                    parts[::-1] if at_end else parts, _coconut_where_start_0))  #104 (line in Coconut source)
                _coconut_where_trimmed_0 = [x for _, x in _coconut_where_steps_0[1:]]  #107 (line in Coconut source)


                return (  #99 (line in Coconut source)
                    _coconut_where_steps_0[-1][0],  #98 (line in Coconut source)
                    _Concat(tuple(_coconut_where_trimmed_0[::-1] if at_end else _coconut_where_trimmed_0)))  #99 (line in Coconut source)


        if _coconut_match_check_2 is False:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _trimmed', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #110 (line in Coconut source)

def plain(x: _coconut_typevar_A_1) -> Formatted[_coconut_typevar_A_1]:  #110 (line in Coconut source)
    """
    plain :: a -> Formatted a
    """  #113 (line in Coconut source)
    return _Plain(x)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain)  #110 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #117 (line in Coconut source)

def formatted(prefix: str, x: Formatted[_coconut_typevar_A_2], suffix: str) -> Formatted[_coconut_typevar_A_2]:  #117 (line in Coconut source)
    """
    formatted :: String -> Formatted a -> String -> Formatted a
    -- something with a prefix and a suffix that can't be seen
    """  #121 (line in Coconut source)
    return _Format(prefix, x, suffix)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatted)  #117 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def mapAffix(  #125 (line in Coconut source)
    onPrefix: _coconut.typing.Callable[[str], str],  #126 (line in Coconut source)
    onSuffix: _coconut.typing.Callable[[str], str],  #127 (line in Coconut source)
    x: Formatted[_coconut_typevar_A_3]  #128 (line in Coconut source)
    ) -> Formatted[_coconut_typevar_A_3]:  #129 (line in Coconut source)
    """
    mapAffix :: (String -> String) -> (String -> String) -> Formatted a -> Formatted a
    """  #132 (line in Coconut source)
    def _coconut_where_changed_0(prefix: str, y: T.Any, suffix: str) -> T.Any:  #134 (line in Coconut source)
        return _Format(onPrefix(prefix), y, onSuffix(suffix))  #135 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_changed_0, None, lambda: {"str": lambda: str, "T": lambda: T})  #134 (line in Coconut source)


    return _coconut_tail_call_of(cataFormatted)(_Concat(()), _coconut_base_compose(tuple, (_Concat, 0, False)), plain, _coconut_where_changed_0, x)  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAffix)  #125 (line in Coconut source)


if TYPE_CHECKING:  #138 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #138 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def cataFormatted(onEmpty: _coconut_typevar_B_2, onConcat: _coconut.typing.Callable[[T.List[_coconut_typevar_B_2]], _coconut_typevar_B_2], onPlain: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2], onFormat: _coconut.typing.Callable[[str, _coconut_typevar_B_2, str], _coconut_typevar_B_2], x: Formatted[_coconut_typevar_A_4]) -> _coconut_typevar_B_2:  #138 (line in Coconut source)
        """
    cataFormatted
        :: b -> ([b] -> b) -> (a -> b) -> (String -> b -> String -> b) -> Formatted a -> b
    """  #138 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #138 (line in Coconut source)
            if _coconut.isinstance(x, _Concat) or _coconut.isinstance(x, _Plain) or _coconut.isinstance(x, _Format):  #138 (line in Coconut source)
                pass  #138 (line in Coconut source)
            else:  #138 (line in Coconut source)
                _coconut.match_must_be_total(x)  #138 (line in Coconut source)
        if _coconut.isinstance(x, _Concat) and _coconut.isinstance(x.parts, _coconut.abc.Sequence) and not _coconut.isinstance(x.parts, (_coconut.str, _coconut.bytes)) and _coconut.len(x.parts) == 0 and _coconut.bool():  #150 (line in Coconut source)
            return onEmpty  #150 (line in Coconut source)
        if _coconut.isinstance(x, _Concat):  #151 (line in Coconut source)
            parts = x.parts  #151 (line in Coconut source)
            return onConcat(  #151 (line in Coconut source)
                [cataFormatted(onEmpty, onConcat, onPlain, onFormat, part) for part in parts])  #152 (line in Coconut source)
        if _coconut.isinstance(x, _Plain):  #154 (line in Coconut source)
            _coconut_case_x_2 = x.value  #154 (line in Coconut source)
            return onPlain(_coconut_case_x_2)  #154 (line in Coconut source)
        if _coconut.isinstance(x, _Format):  #155 (line in Coconut source)
            prefix = x.prefix  #155 (line in Coconut source)
            _coconut_case_x_3 = x.content  #155 (line in Coconut source)
            suffix = x.suffix  #155 (line in Coconut source)
            return onFormat(prefix, cataFormatted(onEmpty, onConcat, onPlain, onFormat, _coconut_case_x_3), suffix)  #156 (line in Coconut source)


        raise _coconut.NotImplementedError  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    @_coconut_match_params('5 onEmpty, onConcat, onPlain, onFormat, x')  #138 (line in Coconut source)
    def cataFormatted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)
        """
    cataFormatted
        :: b -> ([b] -> b) -> (a -> b) -> (String -> b -> String -> b) -> Formatted a -> b
    """  #138 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #138 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #138 (line in Coconut source)
        if not _coconut_match_check_3:  #150 (line in Coconut source)
            if not TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[4], _Concat)) if _coconut_match_args_len == 5 else False  #150 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #150 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("onEmpty" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                    _coconut_match_set_name_onEmpty = _coconut_match_args[0]  #150 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[4]  #150 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, _Concat)):  #150 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Concat and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, _Concat, '_Concat', 1)  #150 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #150 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #150 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 0):  #150 (line in Coconut source)
                                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                                    _coconut_match_check_3 = True  #150 (line in Coconut source)
                if _coconut_match_check_3:  #150 (line in Coconut source)
                    onEmpty = _coconut_match_set_name_onEmpty  #150 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #150 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(onEmpty, _, _, _, _Concat(()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)

                    return onEmpty  #150 (line in Coconut source)

        if not _coconut_match_check_3:  #151 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #151 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("onEmpty" not in _coconut_match_kwargs) and ("onConcat" not in _coconut_match_kwargs) and ("onPlain" not in _coconut_match_kwargs) and ("onFormat" not in _coconut_match_kwargs):  #151 (line in Coconut source)
                    _coconut_match_set_name_onEmpty = _coconut_match_args[0]  #151 (line in Coconut source)
                    _coconut_match_set_name_onConcat = _coconut_match_args[1]  #151 (line in Coconut source)
                    _coconut_match_set_name_onPlain = _coconut_match_args[2]  #151 (line in Coconut source)
                    _coconut_match_set_name_onFormat = _coconut_match_args[3]  #151 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[4]  #151 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_21, _Concat)):  #151 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _Concat and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, _Concat, '_Concat', 1)  #151 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #151 (line in Coconut source)
                            _coconut_match_set_name_parts = _coconut_match_temp_22[0]  #151 (line in Coconut source)
                            if not _coconut_match_kwargs:  #151 (line in Coconut source)
                                _coconut_match_check_3 = True  #151 (line in Coconut source)
                if _coconut_match_check_3:  #151 (line in Coconut source)
                    onEmpty = _coconut_match_set_name_onEmpty  #151 (line in Coconut source)
                    onConcat = _coconut_match_set_name_onConcat  #151 (line in Coconut source)
                    onPlain = _coconut_match_set_name_onPlain  #151 (line in Coconut source)
                    onFormat = _coconut_match_set_name_onFormat  #151 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #151 (line in Coconut source)

                    return _coconut_tail_call_of(onConcat)(  #151 (line in Coconut source)
                        [cataFormatted(onEmpty, onConcat, onPlain, onFormat, part) for part in parts])  #152 (line in Coconut source)

        if not _coconut_match_check_3:  #154 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("onPlain" not in _coconut_match_kwargs):  #154 (line in Coconut source)
                _coconut_match_set_name_onPlain = _coconut_match_args[2]  #154 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[4]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, _Plain):  #154 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Plain and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, _Plain, '_Plain', 1)  #154 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #154 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[0]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_3 = True  #154 (line in Coconut source)
            if _coconut_match_check_3:  #154 (line in Coconut source)
                onPlain = _coconut_match_set_name_onPlain  #154 (line in Coconut source)
                x = _coconut_match_set_name_x  #154 (line in Coconut source)

                return _coconut_tail_call_of(onPlain)(x)  #154 (line in Coconut source)

        if not _coconut_match_check_3:  #155 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("onEmpty" not in _coconut_match_kwargs) and ("onConcat" not in _coconut_match_kwargs) and ("onPlain" not in _coconut_match_kwargs) and ("onFormat" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                _coconut_match_set_name_onEmpty = _coconut_match_args[0]  #155 (line in Coconut source)
                _coconut_match_set_name_onConcat = _coconut_match_args[1]  #155 (line in Coconut source)
                _coconut_match_set_name_onPlain = _coconut_match_args[2]  #155 (line in Coconut source)
                _coconut_match_set_name_onFormat = _coconut_match_args[3]  #155 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[4]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, _Format):  #155 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Format and _coconut.len(_coconut_match_temp_25) == 3 else _coconut_match_data_fields(_coconut_match_temp_25, _Format, '_Format', 3)  #155 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #155 (line in Coconut source)
                        _coconut_match_set_name_prefix = _coconut_match_temp_26[0]  #155 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_26[1]  #155 (line in Coconut source)
                        _coconut_match_set_name_suffix = _coconut_match_temp_26[2]  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_3 = True  #155 (line in Coconut source)
            if _coconut_match_check_3:  #155 (line in Coconut source)
                onEmpty = _coconut_match_set_name_onEmpty  #155 (line in Coconut source)
                onConcat = _coconut_match_set_name_onConcat  #155 (line in Coconut source)
                onPlain = _coconut_match_set_name_onPlain  #155 (line in Coconut source)
                onFormat = _coconut_match_set_name_onFormat  #155 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #155 (line in Coconut source)
                x = _coconut_match_set_name_x  #155 (line in Coconut source)
                suffix = _coconut_match_set_name_suffix  #155 (line in Coconut source)

                return _coconut_tail_call_of(onFormat)(prefix, cataFormatted(onEmpty, onConcat, onPlain, onFormat, x), suffix)  #156 (line in Coconut source)



        if _coconut_match_check_3 is False:  #138 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cataFormatted[A, B]', _coconut_match_args, _coconut_match_kwargs)  #138 (line in Coconut source)




__all__ = ["Formatted", "plain", "formatted", "mapAffix", "cataFormatted"]  #159 (line in Coconut source)
