#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6fe1dfaf

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../prelude-source/Text/HTML/TagSoup/Tree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.HTML.TagSoup.Tree (from the tagsoup package): tags as trees, whose branches are the
elements that both begin and end.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.Text.HTML.TagSoup.Parser import ParseOptions  #8 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Parser import parseOptions  #8 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Parser import parseTagsOptions  #8 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Render import RenderOptions  #9 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Render import renderOptions  #9 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Render import renderTagsOptions  #9 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Attribute  #10 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Tag  #10 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagClose  #10 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagOpen  #10 (line in Coconut source)
from prelude.util import deriving  #11 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #14 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #24 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_TagTree: 'TagTree[_coconut.typing.Any]'  #14 (line in Coconut source)
class _coconut_union_TagTree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_S_0]):  #14 (line in Coconut source)
    """
    data TagTree str = TagBranch str [Attribute str] [TagTree str] | TagLeaf (Tag str)
    -- an element with what's in it, or anything else (which can be a
    --  TagOpen or a TagClose, if the other one isn't there)
    """  #19 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_TagTree[_coconut.typing.Any]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TagTree[_coconut.typing.Any]]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('TagBranch', 'TagLeaf')  #14 (line in Coconut source)

    if TYPE_CHECKING:  #24 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[TagBranch[_coconut_typevar_S_0], TagLeaf[_coconut_typevar_S_0]], func: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_R_0]) -> TagTree[_coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #24 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #24 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[TagBranch[_coconut_typevar_S_0], TagLeaf[_coconut_typevar_S_0]], func: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_R_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #24 (line in Coconut source)
            if _coconut.isinstance(self, TagBranch) or _coconut.isinstance(self, TagLeaf):  #24 (line in Coconut source)
                pass  #24 (line in Coconut source)
            else:  #24 (line in Coconut source)
                _coconut.match_must_be_total(self)  #24 (line in Coconut source)

    else:  #24 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #24 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #24 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #24 (line in Coconut source)
            if TYPE_CHECKING:  #24 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #24 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #24 (line in Coconut source)
            if not _coconut_match_check_0:  #26 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #26 (line in Coconut source)
                if TYPE_CHECKING:  #26 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #26 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_sentinel  #26 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_sentinel  #26 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #26 (line in Coconut source)
                    name = _coconut_sentinel  #26 (line in Coconut source)
                    attributes = _coconut_sentinel  #26 (line in Coconut source)
                    inside = _coconut_sentinel  #26 (line in Coconut source)
                    func = _coconut_sentinel  #26 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #26 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #26 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #26 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, TagBranch):  #26 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is TagBranch and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, TagBranch, 'TagBranch', 3)  #26 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #26 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #26 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_2[0]  #26 (line in Coconut source)
                            _coconut_match_set_name_attributes = _coconut_match_temp_2[1]  #26 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_2[2]  #26 (line in Coconut source)
                            if not _coconut_match_kwargs:  #26 (line in Coconut source)
                                _coconut_match_check_0 = True  #26 (line in Coconut source)
                if _coconut_match_check_0:  #26 (line in Coconut source)
                    name = _coconut_match_set_name_name  #26 (line in Coconut source)
                    attributes = _coconut_match_set_name_attributes  #26 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #26 (line in Coconut source)
                    func = _coconut_match_set_name_func  #26 (line in Coconut source)

                    return TagBranch(  #26 (line in Coconut source)
                        func(name),  #27 (line in Coconut source)
                        [(func(key), func(value)) for key, value in attributes],  #28 (line in Coconut source)
                        [tree.__fmap__(func) for tree in inside])  #29 (line in Coconut source)

            if not _coconut_match_check_0:  #31 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #31 (line in Coconut source)
                if TYPE_CHECKING:  #31 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #31 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_sentinel  #31 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #31 (line in Coconut source)
                    tag = _coconut_sentinel  #31 (line in Coconut source)
                    func = _coconut_sentinel  #31 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #31 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #31 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, TagLeaf):  #31 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is TagLeaf and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, TagLeaf, 'TagLeaf', 1)  #31 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #31 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #31 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_5[0]  #31 (line in Coconut source)
                            if not _coconut_match_kwargs:  #31 (line in Coconut source)
                                _coconut_match_check_0 = True  #31 (line in Coconut source)
                if _coconut_match_check_0:  #31 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #31 (line in Coconut source)
                    func = _coconut_match_set_name_func  #31 (line in Coconut source)

                    return TagLeaf(tag.__fmap__(func))  #31 (line in Coconut source)



            if _coconut_match_check_0 is False:  #24 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[R]:', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #14 (line in Coconut source)
_coconut.class_named(_coconut_py_str('TagTree'))(_coconut_union_TagTree)  #14 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_data_fields_TagBranch(_coconut.typing.Tuple['_coconut_typevar_S_0', '_coconut.typing.Sequence[Attribute[_coconut_typevar_S_0]]', '_coconut.typing.Sequence[TagTree[_coconut_typevar_S_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #20 (line in Coconut source)
        __match_args__ = ('name', 'attributes', 'inside')  #20 (line in Coconut source)
        def __new__(cls, name: '_coconut_typevar_S_0', attributes: '_coconut.typing.Sequence[Attribute[_coconut_typevar_S_0]]', inside: '_coconut.typing.Sequence[TagTree[_coconut_typevar_S_0]]'):  #20 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def name(self) -> '_coconut_typevar_S_0':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def attributes(self) -> '_coconut.typing.Sequence[Attribute[_coconut_typevar_S_0]]':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def inside(self) -> '_coconut.typing.Sequence[TagTree[_coconut_typevar_S_0]]':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    class _coconut_data_fields_TagBranch(_coconut.typing.NamedTuple("TagBranch", [("name", '_coconut_typevar_S_0'), ("attributes", '_coconut.typing.Sequence[Attribute[_coconut_typevar_S_0]]'), ("inside", '_coconut.typing.Sequence[TagTree[_coconut_typevar_S_0]]')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #20 (line in Coconut source)
        __slots__ = ()  #20 (line in Coconut source)
class TagBranch(_coconut_union_TagTree[_coconut_typevar_S_0], _coconut_data_fields_TagBranch[_coconut_typevar_S_0], _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('name', 'attributes', 'inside')  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        name: _coconut_typevar_S_0  #20 (line in Coconut source)
        attributes: _coconut.typing.Sequence[Attribute[_coconut_typevar_S_0]]  #20 (line in Coconut source)
        inside: _coconut.typing.Sequence[TagTree[_coconut_typevar_S_0]]  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attributes, inside,) = _coconut.data_field_getters(3)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attributes', 'inside'))  #20 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_fields_TagLeaf(_coconut.typing.Tuple['Tag[_coconut_typevar_S_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #21 (line in Coconut source)
        __match_args__ = ('tag',)  #21 (line in Coconut source)
        def __new__(cls, tag: 'Tag[_coconut_typevar_S_0]'):  #21 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def tag(self) -> 'Tag[_coconut_typevar_S_0]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_TagLeaf(_coconut.typing.NamedTuple("TagLeaf", [("tag", 'Tag[_coconut_typevar_S_0]')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class TagLeaf(_coconut_union_TagTree[_coconut_typevar_S_0], _coconut_data_fields_TagLeaf[_coconut_typevar_S_0], _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('tag',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        tag: Tag[_coconut_typevar_S_0]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag',))  #21 (line in Coconut source)

if TYPE_CHECKING:  #14 (line in Coconut source)
    TagTree = _coconut.typing.Union[TagBranch[_coconut_typevar_S_0], TagLeaf[_coconut_typevar_S_0]]  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_TagTree.__union_variants__ = (TagBranch, TagLeaf)  #14 (line in Coconut source)
    _coconut_union_TagTree.__union__ = _coconut_union_TagTree  #14 (line in Coconut source)
    TagTree = _coconut_union_TagTree  #14 (line in Coconut source)

deriving("Ord", "Read")(TagTree)  #34 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #37 (line in Coconut source)

@_coconut_tco  #37 (line in Coconut source)
def tagTree(tags: _coconut.typing.Iterable[Tag[_coconut_typevar_S_1]]) -> T.List[TagTree[_coconut_typevar_S_1]]:  #37 (line in Coconut source)
    """
    tagTree :: Eq str => [Tag str] -> [TagTree str]
    -- an element that doesn't end before something that it's in does is a leaf
    """  #41 (line in Coconut source)
    given = list(tags)  #42 (line in Coconut source)
    ends = _matching(given)  #43 (line in Coconut source)

    def trees(begin: int, end: int) -> T.List[TagTree[_coconut_typevar_S_1]]:  #45 (line in Coconut source)
        starts = unfold(lambda i: (i, ends.get(i, i) + 1) if i < end else None, begin)  #46 (line in Coconut source)
        return [  #47 (line in Coconut source)
            TagBranch(tag.name, tag.attributes, trees(i + 1, ends[i])) if (isinstance)(tag, TagOpen) and i in ends  #48 (line in Coconut source)
            else TagLeaf(tag)  #49 (line in Coconut source)
            for i in starts for tag in [given[i],]]  #50 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(trees, None, lambda: {"int": lambda: int, "T": lambda: T, "TagTree": lambda: TagTree, "_coconut_typevar_S_1": lambda: _coconut_typevar_S_1})  #45 (line in Coconut source)


    return _coconut_tail_call_of(trees)(0, len(given))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagTree)  #37 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #56 (line in Coconut source)

def _matching(tags: _coconut.typing.Sequence[Tag[_coconut_typevar_S_2]]) -> T.Dict[int, int]:  #56 (line in Coconut source)
    """
    Where the element that begins at an index ends. An end goes with the
    last element of its name that's open, and those that began after that
    one are leaves. If there isn't one, everything that's open is a leaf.
    """  #61 (line in Coconut source)
    opened: T.List[int] = []  #62 (line in Coconut source)
    ends: T.Dict[int, int] = {}  #63 (line in Coconut source)

    def place(i: int, tag: Tag[_coconut_typevar_S_2]) -> None:  #65 (line in Coconut source)
        if (isinstance)(tag, TagOpen):  #66 (line in Coconut source)
            opened.append(i)  # NOQA (a stack of what's open)  #67 (line in Coconut source)
        elif (isinstance)(tag, TagClose):  #68 (line in Coconut source)
            names = takewhile(lambda j: T.cast(T.Any, tags[j]).name != tag.name, reversed(opened))  #69 (line in Coconut source)
            begin = len(opened) - 1 - sum((1 for _ in names))  #70 (line in Coconut source)
            if begin >= 0:  #71 (line in Coconut source)
                ends[opened[begin]] = i  # NOQA (what this is all for)  #72 (line in Coconut source)
            del opened[max(0, begin):]  # NOQA (as above)  #73 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(place, None, lambda: {"int": lambda: int, "Tag": lambda: Tag, "_coconut_typevar_S_2": lambda: _coconut_typevar_S_2})  #65 (line in Coconut source)


    consume(starmap(place, enumerate(tags)))  #75 (line in Coconut source)
    return ends  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matching)  #56 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", 'str', 'bytes', infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def parseTree(text: _coconut_typevar_S_3) -> T.List[TagTree[_coconut_typevar_S_3]]:  #79 (line in Coconut source)
    """
    parseTree :: StringLike str => str -> [TagTree str]
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(parseTreeOptions)(parseOptions, text)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTree)  #79 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", 'str', 'bytes', infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def parseTreeOptions(options: ParseOptions, text: _coconut_typevar_S_4) -> T.List[TagTree[_coconut_typevar_S_4]]:  #86 (line in Coconut source)
    """
    parseTreeOptions :: StringLike str => ParseOptions str -> str -> [TagTree str]
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(tagTree)(parseTagsOptions(options, text))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTreeOptions)  #86 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    _coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #93 (line in Coconut source)
    def _flattened(tree: TagTree[_coconut_typevar_S_5]) -> _coconut.typing.Iterable[Tag[_coconut_typevar_S_5]]:  #93 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #93 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(tree: TagTree[_coconut_typevar_S_5]) -> None:  #93 (line in Coconut source)
        if _coconut.isinstance(tree, TagBranch) or _coconut.isinstance(tree, TagLeaf):  #93 (line in Coconut source)
            pass  #93 (line in Coconut source)
        else:  #93 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #93 (line in Coconut source)

else:  #93 (line in Coconut source)
    @_coconut_match_params('1 tree')  #93 (line in Coconut source)
    def _flattened(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        if TYPE_CHECKING:  #93 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #93 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        if not _coconut_match_check_1:  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #95 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_sentinel  #95 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_sentinel  #95 (line in Coconut source)
                name = _coconut_sentinel  #95 (line in Coconut source)
                attributes = _coconut_sentinel  #95 (line in Coconut source)
                inside = _coconut_sentinel  #95 (line in Coconut source)
            if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, TagBranch):  #95 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is TagBranch and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, TagBranch, 'TagBranch', 3)  #95 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #95 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_7[1]  #95 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_7[2]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                name = _coconut_match_set_name_name  #95 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #95 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #95 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [TagOpen(name, attributes),], lambda: flatten(map(_flattened, inside)), lambda: [TagClose(name),])))  #96 (line in Coconut source)

        if not _coconut_match_check_1:  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #97 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_sentinel  #97 (line in Coconut source)
                tag = _coconut_sentinel  #97 (line in Coconut source)
            if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, TagLeaf):  #97 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is TagLeaf and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, TagLeaf, 'TagLeaf', 1)  #97 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_9[0]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_1 = True  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #97 (line in Coconut source)

                return [tag,]  #97 (line in Coconut source)



        if _coconut_match_check_1 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flattened[S]:', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #100 (line in Coconut source)

def flattenTree(trees: _coconut.typing.Iterable[TagTree[_coconut_typevar_S_6]]) -> T.List[Tag[_coconut_typevar_S_6]]:  #100 (line in Coconut source)
    """
    flattenTree :: [TagTree str] -> [Tag str]
    """  #103 (line in Coconut source)
    return list(flatten(map(_flattened, trees)))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenTree)  #100 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", 'str', 'bytes', infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def renderTree(trees: _coconut.typing.Iterable[TagTree[_coconut_typevar_S_7]]) -> _coconut_typevar_S_7:  #107 (line in Coconut source)
    """
    renderTree :: StringLike str => [TagTree str] -> str
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(renderTreeOptions)(renderOptions, trees)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTree)  #107 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", 'str', 'bytes', infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def renderTreeOptions(options: RenderOptions, trees: _coconut.typing.Iterable[TagTree[_coconut_typevar_S_8]]) -> _coconut_typevar_S_8:  #114 (line in Coconut source)
    """
    renderTreeOptions :: StringLike str => RenderOptions str -> [TagTree str] -> str
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(renderTagsOptions)(options, flattenTree(trees))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTreeOptions)  #114 (line in Coconut source)


_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #121 (line in Coconut source)

def universeTree(trees: _coconut.typing.Iterable[TagTree[_coconut_typevar_S_9]]) -> T.List[TagTree[_coconut_typevar_S_9]]:  #121 (line in Coconut source)
    """
    universeTree :: [TagTree str] -> [TagTree str]
    -- these trees and all the ones inside of them, from first to last
    """  #125 (line in Coconut source)
    return [  #126 (line in Coconut source)
        found for tree in trees  #127 (line in Coconut source)
        for found in ([tree, *universeTree(tree.inside)] if (isinstance)(tree, TagBranch) else [tree,])]  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universeTree)  #121 (line in Coconut source)


_coconut_typevar_S_10 = _coconut.typing.TypeVar("_coconut_typevar_S_10", infer_variance=True)  #132 (line in Coconut source)

def transformTree(func: _coconut.typing.Callable[[TagTree[_coconut_typevar_S_10]], _coconut.typing.Iterable[TagTree[_coconut_typevar_S_10]]], trees: _coconut.typing.Iterable[TagTree[_coconut_typevar_S_10]]) -> T.List[TagTree[_coconut_typevar_S_10]]:  #132 (line in Coconut source)
    """
    transformTree :: (TagTree str -> [TagTree str]) -> [TagTree str] -> [TagTree str]
    -- puts any number of trees in the place of each one, from the inside out
    """  #136 (line in Coconut source)
    return [  #137 (line in Coconut source)
        new for tree in trees  #138 (line in Coconut source)
        for new in func(  #139 (line in Coconut source)
            TagBranch(tree.name, tree.attributes, transformTree(func, tree.inside)) if (isinstance)(tree, TagBranch)  #140 (line in Coconut source)
            else tree)]  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformTree)  #132 (line in Coconut source)


__all__ = [  #146 (line in Coconut source)
    "TagTree",  #147 (line in Coconut source)
    "tagTree",  #148 (line in Coconut source)
    "parseTree",  #149 (line in Coconut source)
    "parseTreeOptions",  #150 (line in Coconut source)
    "flattenTree",  #151 (line in Coconut source)
    "renderTree",  #152 (line in Coconut source)
    "renderTreeOptions",  #153 (line in Coconut source)
    "universeTree",  #154 (line in Coconut source)
    "transformTree",  #155 (line in Coconut source)
    "TagBranch",  #156 (line in Coconut source)
    "TagLeaf"]  #157 (line in Coconut source)
