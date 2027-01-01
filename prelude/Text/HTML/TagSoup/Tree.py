#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9807f610

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/HTML/TagSoup/Tree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.HTML.TagSoup.Tree (from the tagsoup package): tags as trees, whose branches are the
elements that both begin and end.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Text.HTML.TagSoup.Parser import ParseOptions  #8 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Parser import parseOptions  #8 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Parser import parseTagsOptions  #8 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Render import RenderOptions  #9 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Render import renderOptions  #9 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Render import renderTagsOptions  #9 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Attribute  #14 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Tag  #14 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagClose  #14 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagOpen  #14 (line in Coconut source)
from prelude.base.deriving import deriving  #15 (line in Coconut source)
from prelude.base.deriving import Ord  #15 (line in Coconut source)
from prelude.base.deriving import Read  #15 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #29 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_type_first_TagTree(_coconut.type_first['TagTree']): pass  # pyright: ignore[reportMissingTypeArgument]  #19 (line in Coconut source)
@deriving(Ord, Read)  #18 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('TagTree'))  #19 (line in Coconut source)
class _coconut_union_TagTree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_S_0]):  #19 (line in Coconut source)
    """
    data TagTree str = TagBranch str [Attribute str] [TagTree str] | TagLeaf (Tag str)
    -- an element with what's in it, or anything else (which can be a
    --  TagOpen or a TagClose, if the other one isn't there)
    """  #24 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    if TYPE_CHECKING:  #19 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_TagTree[_coconut.typing.Any]], ...]]'  #19 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TagTree[_coconut.typing.Any]]]'  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        _coconut_union_variants = ('TagBranch', 'TagLeaf')  #19 (line in Coconut source)

    if TYPE_CHECKING:  #29 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[TagBranch[_coconut_typevar_S_0], TagLeaf[_coconut_typevar_S_0]], func: _coconut.typing.Callable[[T.Any], _coconut_typevar_R_0]) -> TagTree[_coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #29 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #29 (line in Coconut source)
                if _coconut.isinstance(self, TagBranch) or _coconut.isinstance(self, TagLeaf):  #29 (line in Coconut source)
                    pass  #29 (line in Coconut source)
                else:  #29 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #29 (line in Coconut source)
            if _coconut.isinstance(self, TagBranch):  #31 (line in Coconut source)
                name = self.name  #31 (line in Coconut source)
                attributes = self.attributes  #31 (line in Coconut source)
                inside = self.inside  #31 (line in Coconut source)
                return TagBranch(  #31 (line in Coconut source)
                    func(name),  #32 (line in Coconut source)
                    [(func(key), func(value)) for key, value in attributes],  #33 (line in Coconut source)
                    [tree.__fmap__(func) for tree in inside])  #34 (line in Coconut source)
            if _coconut.isinstance(self, TagLeaf):  #36 (line in Coconut source)
                tag = self.tag  #36 (line in Coconut source)
                return TagLeaf(tag.__fmap__(func))  #36 (line in Coconut source)


            raise _coconut.NotImplementedError  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #29 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #29 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #29 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #29 (line in Coconut source)
            if not _coconut_match_check_0:  #31 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #31 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #31 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, TagBranch):  #31 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, TagBranch, 'TagBranch', 3)  #31 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #31 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #31 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_2[0]  #31 (line in Coconut source)
                            _coconut_match_set_name_attributes = _coconut_match_temp_2[1]  #31 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_2[2]  #31 (line in Coconut source)
                            if not _coconut_match_kwargs:  #31 (line in Coconut source)
                                _coconut_match_check_0 = True  #31 (line in Coconut source)
                if _coconut_match_check_0:  #31 (line in Coconut source)
                    name = _coconut_match_set_name_name  #31 (line in Coconut source)
                    attributes = _coconut_match_set_name_attributes  #31 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #31 (line in Coconut source)
                    func = _coconut_match_set_name_func  #31 (line in Coconut source)

                    return TagBranch(  #31 (line in Coconut source)
                        func(name),  #32 (line in Coconut source)
                        [(func(key), func(value)) for key, value in attributes],  #33 (line in Coconut source)
                        [tree.__fmap__(func) for tree in inside])  #34 (line in Coconut source)

            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #36 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, TagLeaf):  #36 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, TagLeaf, 'TagLeaf', 1)  #36 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #36 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #36 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_5[0]  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #36 (line in Coconut source)
                    func = _coconut_match_set_name_func  #36 (line in Coconut source)

                    return TagLeaf(tag.__fmap__(func))  #36 (line in Coconut source)



            if _coconut_match_check_0 is False:  #29 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[R]', _coconut_match_args, _coconut_match_kwargs)  #29 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #19 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_tuple_TagBranch(_coconut.typing.Tuple['_coconut_typevar_S_0', '_coconut.typing.Sequence[Attribute[_coconut_typevar_S_0]]', '_coconut.typing.Sequence[TagTree[_coconut_typevar_S_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #25 (line in Coconut source)
        pass  #25 (line in Coconut source)
    class _coconut_data_fields_TagBranch(_coconut_type_first_TagTree, _coconut_data_tuple_TagBranch[_coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_S_0]):  #25 (line in Coconut source)
        __match_args__ = ('name', 'attributes', 'inside')  #25 (line in Coconut source)
        def __new__(cls, name: '_coconut_typevar_S_0', attributes: '_coconut.typing.Sequence[Attribute[_coconut_typevar_S_0]]', inside: '_coconut.typing.Sequence[TagTree[_coconut_typevar_S_0]]'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def name(self) -> '_coconut_typevar_S_0':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def attributes(self) -> '_coconut.typing.Sequence[Attribute[_coconut_typevar_S_0]]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def inside(self) -> '_coconut.typing.Sequence[TagTree[_coconut_typevar_S_0]]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_TagBranch(_coconut.NamedTuple("TagBranch", [("name", '_coconut_typevar_S_0'), ("attributes", '_coconut.typing.Sequence[Attribute[_coconut_typevar_S_0]]'), ("inside", '_coconut.typing.Sequence[TagTree[_coconut_typevar_S_0]]')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class TagBranch(_coconut_union_TagTree[_coconut_typevar_S_0], _coconut_data_fields_TagBranch[_coconut_typevar_S_0], _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('name', 'attributes', 'inside')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        name: _coconut_typevar_S_0  #25 (line in Coconut source)
        attributes: _coconut.typing.Sequence[Attribute[_coconut_typevar_S_0]]  #25 (line in Coconut source)
        inside: _coconut.typing.Sequence[TagTree[_coconut_typevar_S_0]]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attributes, inside,) = _coconut.data_field_getters(3)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attributes', 'inside'))  #25 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_tuple_TagLeaf(_coconut.typing.Tuple['Tag[_coconut_typevar_S_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #26 (line in Coconut source)
        pass  #26 (line in Coconut source)
    class _coconut_data_fields_TagLeaf(_coconut_type_first_TagTree, _coconut_data_tuple_TagLeaf[_coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_S_0]):  #26 (line in Coconut source)
        __match_args__ = ('tag',)  #26 (line in Coconut source)
        def __new__(cls, tag: 'Tag[_coconut_typevar_S_0]'):  #26 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def tag(self) -> 'Tag[_coconut_typevar_S_0]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    class _coconut_data_fields_TagLeaf(_coconut.NamedTuple("TagLeaf", [("tag", 'Tag[_coconut_typevar_S_0]')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #26 (line in Coconut source)
        __slots__ = ()  #26 (line in Coconut source)
class TagLeaf(_coconut_union_TagTree[_coconut_typevar_S_0], _coconut_data_fields_TagLeaf[_coconut_typevar_S_0], _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('tag',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        tag: Tag[_coconut_typevar_S_0]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag',))  #26 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    _coconut_never_type_TagTree: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_TagBranch[_coconut.typing.Any], _coconut_data_tuple_TagLeaf[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #19 (line in Coconut source)
    TagTree: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_TagTree, TagBranch[_coconut_typevar_S_0], TagLeaf[_coconut_typevar_S_0]]  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_union_TagTree.__union_variants__ = (TagBranch, TagLeaf)  #19 (line in Coconut source)
    _coconut_union_TagTree.__union__ = _coconut_union_TagTree  #19 (line in Coconut source)
    TagTree = _coconut_union_TagTree  #19 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #39 (line in Coconut source)

@_coconut_tco  #43 (line in Coconut source)
def tagTree(tags: _coconut.typing.Iterable[Tag[_coconut_typevar_S_1]]) -> T.List[TagTree[_coconut_typevar_S_1]]:  #39 (line in Coconut source)
    """
    tagTree :: Eq str => [Tag str] -> [TagTree str]
    -- an element that doesn't end before something that it's in does is a leaf
    """  #43 (line in Coconut source)
    given = list(tags)  #44 (line in Coconut source)
    ends = _matching(given)  #45 (line in Coconut source)

    def trees(begin: int, end: int) -> T.List[TagTree[_coconut_typevar_S_1]]:  #47 (line in Coconut source)
        starts = unfold(lambda i: (i, ends.get(i, i) + 1) if i < end else None, begin)  #48 (line in Coconut source)
        return [  #49 (line in Coconut source)
            TagBranch(tag.name, tag.attributes, trees(i + 1, ends[i]))  #50 (line in Coconut source)
            if (isinstance)(tag, TagOpen) and i in ends  #51 (line in Coconut source)
            else TagLeaf(tag)  #52 (line in Coconut source)
            for i in starts for tag in [given[i],]]  #53 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(trees, None, lambda: {"int": lambda: int, "T": lambda: T, "TagTree": lambda: TagTree, "_coconut_typevar_S_1": lambda: _coconut_typevar_S_1})  #47 (line in Coconut source)


    return _coconut_tail_call_of(trees)(0, len(given))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagTree)  #39 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #59 (line in Coconut source)

def _matching(tags: _coconut.typing.Sequence[Tag[_coconut_typevar_S_2]]) -> T.Dict[int, int]:  #59 (line in Coconut source)
    """
    Where the element that begins at an index ends. An end goes with the
    last element of its name that's open, and those that began after that
    one are leaves. If there isn't one, everything that's open is a leaf.
    """  #64 (line in Coconut source)
    opened: T.List[int] = []  #65 (line in Coconut source)
    ends: T.Dict[int, int] = {}  #66 (line in Coconut source)

    def place(i: int, tag: Tag[_coconut_typevar_S_2]) -> None:  #68 (line in Coconut source)
        if (isinstance)(tag, TagOpen):  #69 (line in Coconut source)
            opened.append(i)  # NOQA (a stack of what's open)  #70 (line in Coconut source)
        elif (isinstance)(tag, TagClose):  #71 (line in Coconut source)
            names = takewhile(  #72 (line in Coconut source)
                lambda j: T.cast(T.Any, tags[j]).name != tag.name, reversed(opened))  #73 (line in Coconut source)
            begin = len(opened) - 1 - sum((1 for _ in names))  #75 (line in Coconut source)
            if begin >= 0:  #76 (line in Coconut source)
                ends[opened[begin]] = i  # NOQA (what this is all for)  #77 (line in Coconut source)
            del opened[max(0, begin):]  # NOQA (as above)  #78 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(place, None, lambda: {"int": lambda: int, "Tag": lambda: Tag, "_coconut_typevar_S_2": lambda: _coconut_typevar_S_2})  #68 (line in Coconut source)


    (  #80 (line in Coconut source)
        (consume)(  #84 (line in Coconut source)
        (starmap)(place,  #83 (line in Coconut source)
        (enumerate)(tags))))  #82 (line in Coconut source)
    return ends  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matching)  #59 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", 'str', 'bytes', infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def parseTree(text: _coconut_typevar_S_3) -> T.List[TagTree[_coconut_typevar_S_3]]:  #89 (line in Coconut source)
    """
    parseTree :: StringLike str => str -> [TagTree str]
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(parseTreeOptions)(parseOptions, text)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTree)  #89 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", 'str', 'bytes', infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def parseTreeOptions(  #96 (line in Coconut source)
    options: ParseOptions,  #97 (line in Coconut source)
    text:  #98 (line in Coconut source)
    _coconut_typevar_S_4) -> T.List[TagTree[_coconut_typevar_S_4]]:  #99 (line in Coconut source)
    """
    parseTreeOptions :: StringLike str => ParseOptions str -> str -> [TagTree str]
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(tagTree)(parseTagsOptions(options, text))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTreeOptions)  #96 (line in Coconut source)


if TYPE_CHECKING:  #106 (line in Coconut source)
    _coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #106 (line in Coconut source)
    def _flattened(tree: TagTree[_coconut_typevar_S_5]) -> _coconut.typing.Iterable[Tag[_coconut_typevar_S_5]]:  #106 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #106 (line in Coconut source)
            if _coconut.isinstance(tree, TagBranch) or _coconut.isinstance(tree, TagLeaf):  #106 (line in Coconut source)
                pass  #106 (line in Coconut source)
            else:  #106 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #106 (line in Coconut source)
        if _coconut.isinstance(tree, TagBranch):  #108 (line in Coconut source)
            name = tree.name  #108 (line in Coconut source)
            attributes = tree.attributes  #108 (line in Coconut source)
            inside = tree.inside  #108 (line in Coconut source)
            return (_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [TagOpen(name, attributes),],  #109 (line in Coconut source)
                lambda: flatten(map(_flattened, inside)),  #110 (line in Coconut source)
                lambda: [TagClose(name),]))))  #111 (line in Coconut source)
        if _coconut.isinstance(tree, TagLeaf):  #113 (line in Coconut source)
            tag = tree.tag  #113 (line in Coconut source)
            return [tag,]  #113 (line in Coconut source)


        raise _coconut.NotImplementedError  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    @_coconut_match_params('1 tree')  #106 (line in Coconut source)
    def _flattened(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        if not _coconut_match_check_1:  #108 (line in Coconut source)
            if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, TagBranch):  #108 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, TagBranch, 'TagBranch', 3)  #108 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #108 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_7[1]  #108 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_7[2]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_1 = True  #108 (line in Coconut source)
            if _coconut_match_check_1:  #108 (line in Coconut source)
                name = _coconut_match_set_name_name  #108 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #108 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #108 (line in Coconut source)

                return (_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [TagOpen(name, attributes),],  #109 (line in Coconut source)
                    lambda: flatten(map(_flattened, inside)),  #110 (line in Coconut source)
                    lambda: [TagClose(name),]))))  #111 (line in Coconut source)

        if not _coconut_match_check_1:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, TagLeaf):  #113 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, TagLeaf, 'TagLeaf', 1)  #113 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_9[0]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_1 = True  #113 (line in Coconut source)
            if _coconut_match_check_1:  #113 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #113 (line in Coconut source)

                return [tag,]  #113 (line in Coconut source)



        if _coconut_match_check_1 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flattened[S]', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)




_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #116 (line in Coconut source)

def flattenTree(trees: _coconut.typing.Iterable[TagTree[_coconut_typevar_S_6]]) -> T.List[Tag[_coconut_typevar_S_6]]:  #116 (line in Coconut source)
    """
    flattenTree :: [TagTree str] -> [Tag str]
    """  #119 (line in Coconut source)
    return (  #120 (line in Coconut source)
        (list)(  #124 (line in Coconut source)
        (flatten)(  #123 (line in Coconut source)
        (map)(_flattened, trees))))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenTree)  #116 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", 'str', 'bytes', infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def renderTree(trees: _coconut.typing.Iterable[TagTree[_coconut_typevar_S_7]]) -> _coconut_typevar_S_7:  #128 (line in Coconut source)
    """
    renderTree :: StringLike str => [TagTree str] -> str
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(renderTreeOptions)(renderOptions, trees)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTree)  #128 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", 'str', 'bytes', infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def renderTreeOptions(  #135 (line in Coconut source)
    options: RenderOptions,  #136 (line in Coconut source)
    trees: _coconut.typing.Iterable[TagTree[_coconut_typevar_S_8]]) -> _coconut_typevar_S_8:  #137 (line in Coconut source)
    """
    renderTreeOptions :: StringLike str => RenderOptions str -> [TagTree str] -> str
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(renderTagsOptions)(options, flattenTree(trees))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTreeOptions)  #135 (line in Coconut source)


_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #145 (line in Coconut source)

def universeTree(trees: _coconut.typing.Iterable[TagTree[_coconut_typevar_S_9]]) -> T.List[TagTree[_coconut_typevar_S_9]]:  #145 (line in Coconut source)
    """
    universeTree :: [TagTree str] -> [TagTree str]
    -- these trees and all the ones inside of them, from first to last
    """  #149 (line in Coconut source)
    return [  #150 (line in Coconut source)
        found for tree in trees  #151 (line in Coconut source)
        for found in (  #152 (line in Coconut source)
            [tree, *universeTree(tree.inside)] if (_coconut.isinstance)(tree, TagBranch) else [tree,])]  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universeTree)  #145 (line in Coconut source)


_coconut_typevar_S_10 = _coconut.typing.TypeVar("_coconut_typevar_S_10", infer_variance=True)  #158 (line in Coconut source)

def transformTree(  #158 (line in Coconut source)
    func: _coconut.typing.Callable[[TagTree[_coconut_typevar_S_10]], _coconut.typing.Iterable[TagTree[_coconut_typevar_S_10]]],  #159 (line in Coconut source)
    trees: _coconut.typing.Iterable[TagTree[_coconut_typevar_S_10]]  #160 (line in Coconut source)
    ) -> T.List[TagTree[_coconut_typevar_S_10]]:  #161 (line in Coconut source)
    """
    transformTree :: (TagTree str -> [TagTree str]) -> [TagTree str] -> [TagTree str]
    -- puts any number of trees in the place of each one, from the inside out
    """  #165 (line in Coconut source)
    return [  #166 (line in Coconut source)
        new for tree in trees  #167 (line in Coconut source)
        for new in func(  #168 (line in Coconut source)
            TagBranch(tree.name, tree.attributes, transformTree(func, tree.inside))  #169 (line in Coconut source)
            if (_coconut.isinstance)(tree, TagBranch)  #170 (line in Coconut source)
            else tree)]  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformTree)  #158 (line in Coconut source)


__all__ = [  #176 (line in Coconut source)
    "TagTree",  #177 (line in Coconut source)
    "tagTree",  #178 (line in Coconut source)
    "parseTree",  #179 (line in Coconut source)
    "parseTreeOptions",  #180 (line in Coconut source)
    "flattenTree",  #181 (line in Coconut source)
    "renderTree",  #182 (line in Coconut source)
    "renderTreeOptions",  #183 (line in Coconut source)
    "universeTree",  #184 (line in Coconut source)
    "transformTree",  #185 (line in Coconut source)
    "TagBranch",  #186 (line in Coconut source)
    "TagLeaf"]  #187 (line in Coconut source)
