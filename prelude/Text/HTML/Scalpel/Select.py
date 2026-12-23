#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9ef97f0b

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Text/HTML/Scalpel/Select.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.HTML.Scalpel.Select (from the scalpel-core package): selectors, and finding what they match in a page.

A selector is the name of a tag, `@` predicates of its attributes, and `//` what to find inside of it:

    "div" @ hasClass("comment") // "a" @ ("rel" @== "author")

A str can be used wherever a selector can, but two of them can't be combined with `//`, so
start with tagSelector("ul") // "li". In Haskell, `@:` takes a list of predicates; here,
either write `@` again or give it a list, on a selector that isn't just a str.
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.types import error  #15 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Attribute  #16 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Tag  #16 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagClose  #16 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagOpen  #16 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagText  #16 (line in Coconut source)
from prelude.Text.Regex.Base import matchTest  #17 (line in Coconut source)


# Predicates:


class AttributePredicate(_coconut.typing.NamedTuple("AttributePredicate", [("check", '_coconut.typing.Callable[[_coconut.typing.Sequence[Attribute[str]]], bool]')])):  #23 (line in Coconut source)
    """
    data AttributePredicate
    -- something that a tag's attributes can be, or not
    """  #27 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('check',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        check: _coconut.typing.Callable[[_coconut.typing.Sequence[Attribute[str]]], bool]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (check,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    def __rmatmul__(self, tag: str) -> Selector:  #28 (line in Coconut source)
        return toSelector(tag) @ self  #28 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('check',))  #28 (line in Coconut source)

class AnyAttribute(_coconut.collections.namedtuple("AnyAttribute", ())):  #31 (line in Coconut source)
    """
    data AttributeName = AnyAttribute | AttributeString String
    -- any name of an attribute; the others are strs
    """  #35 (line in Coconut source)


    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    AttributeName = _coconut.TypeAliasType("AttributeName", '_coconut.typing.Union[str, AnyAttribute]')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    AttributeName = _coconut_type_alias('AttributeName', '_coconut.typing.Union[str, AnyAttribute]', _coconut.globals())  #38 (line in Coconut source)



def _any_attribute(name: AttributeName, matches: _coconut.typing.Callable[[str], bool]) -> AttributePredicate:  #41 (line in Coconut source)
    return AttributePredicate(lambda attributes: any(  #42 (line in Coconut source)
        (((isinstance)(name, AnyAttribute) or name.lower() == key) and matches(value) for key, value in attributes)))  #43 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_attribute)  #41 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def _coconut_op_U40_U3d_U3d(name: AttributeName, value: str) -> AttributePredicate:  #51 (line in Coconut source)
    """
    (@=) :: AttributeName -> String -> AttributePredicate
    -- an attribute that has this value, all of it
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(_any_attribute)(name, (_coconut_complex_partial(_coconut.operator.eq, {1: value}, 2, ())))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3d_U3d)  #51 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def _coconut_op_U40_U3d_U7e(name: AttributeName, regex: T.Any) -> AttributePredicate:  #59 (line in Coconut source)
    """
    (@=~) :: RegexLike re String => AttributeName -> re -> AttributePredicate
    -- an attribute whose value a regular expression from one of the
    --  modules under Text.Regex matches (somewhere)
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(_any_attribute)(name, _coconut_partial(matchTest, regex))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3d_U7e)  #59 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def hasClass(name: str) -> AttributePredicate:  #68 (line in Coconut source)
    """
    hasClass :: String -> AttributePredicate
    -- which has other classes too, maybe
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(_any_attribute)("class", lambda value: name in value.split(" "))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasClass)  #68 (line in Coconut source)


def notP(predicate: AttributePredicate) -> AttributePredicate:  #76 (line in Coconut source)
    """
    notP :: AttributePredicate -> AttributePredicate
    """  #79 (line in Coconut source)
    return AttributePredicate(lambda attributes: not predicate.check(attributes))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notP)  #76 (line in Coconut source)


def match(func: _coconut.typing.Callable[[str, str], bool]) -> AttributePredicate:  #83 (line in Coconut source)
    """
    match :: (String -> String -> Bool) -> AttributePredicate
    -- an attribute whose name and value func is true for
    """  #87 (line in Coconut source)
    return AttributePredicate(lambda attributes: any((func(key, value) for key, value in attributes)))  #88 (line in Coconut source)


# Selectors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match)  #83 (line in Coconut source)


class _coconut_union_SelectNode(_coconut.union_base):  #94 (line in Coconut source)
    """
    data SelectNode = SelectNode Text [AttributePredicate] | SelectAny [AttributePredicate] | SelectText
    """  #97 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    if TYPE_CHECKING:  #94 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SelectNamed], _coconut.typing.Type[SelectAny], _coconut.typing.Type[SelectText]], ...]]'  #94 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SelectNode]]'  #94 (line in Coconut source)
    else:  #94 (line in Coconut source)
        _coconut_union_variants = ('SelectNamed', 'SelectAny', 'SelectText')  #94 (line in Coconut source)

    if TYPE_CHECKING:  #103 (line in Coconut source)
        @_coconut_tco  #103 (line in Coconut source)
        def constrained(self: SelectNode, predicates: _coconut.typing.Sequence[AttributePredicate]) -> SelectNode:  # pyright: ignore[reportGeneralTypeIssues]  #103 (line in Coconut source)
            """The same, with more predicates."""  #103 (line in Coconut source)

            if _coconut.isinstance(self, SelectNamed):  #106 (line in Coconut source)
                name = self.name  #106 (line in Coconut source)
                _coconut_case_before_0 = self.predicates  #106 (line in Coconut source)
                return SelectNamed(name, (*_coconut_case_before_0, *predicates))  #106 (line in Coconut source)
            if _coconut.isinstance(self, SelectAny):  #107 (line in Coconut source)
                _coconut_case_before_1 = self.predicates  #107 (line in Coconut source)
                return SelectAny((*_coconut_case_before_1, *predicates))  #107 (line in Coconut source)
            if _coconut.isinstance(self, SelectText):  #108 (line in Coconut source)
                return error("Scalpel: text doesn't have attributes")  #108 (line in Coconut source)

            raise _coconut.NotImplementedError  #103 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: SelectNode, predicates: _coconut.typing.Sequence[AttributePredicate]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #103 (line in Coconut source)
            if _coconut.isinstance(self, SelectNamed) or _coconut.isinstance(self, SelectAny) or _coconut.isinstance(self, SelectText):  #103 (line in Coconut source)
                pass  #103 (line in Coconut source)
            else:  #103 (line in Coconut source)
                _coconut.match_must_be_total(self)  #103 (line in Coconut source)

    else:  #103 (line in Coconut source)
        @_coconut_tco  #103 (line in Coconut source)
        @_coconut_match_params('1 self, predicates', {"predicates": '_coconut.typing.Sequence[AttributePredicate]', "return": 'SelectNode'}, classdict=_coconut.locals())  #104 (line in Coconut source)
        def constrained(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
            """The same, with more predicates."""  #103 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #103 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #103 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #103 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #103 (line in Coconut source)
            if not _coconut_match_check_0:  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("predicates" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #106 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("predicates")  #106 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, SelectNamed):  #106 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is SelectNamed and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, SelectNamed, 'SelectNamed', 2)  #106 (line in Coconut source)
                        _coconut_match_set_name_predicates = _coconut_match_temp_1  #106 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #106 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_2[0]  #106 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_2[1]  #106 (line in Coconut source)
                            if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                _coconut_match_check_0 = True  #106 (line in Coconut source)
                if _coconut_match_check_0:  #106 (line in Coconut source)
                    name = _coconut_match_set_name_name  #106 (line in Coconut source)
                    before = _coconut_match_set_name_before  #106 (line in Coconut source)
                    predicates = _coconut_match_set_name_predicates  #106 (line in Coconut source)

                    return SelectNamed(name, (*before, *predicates))  #106 (line in Coconut source)

            if not _coconut_match_check_0:  #107 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("predicates" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #107 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("predicates")  #107 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, SelectAny):  #107 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is SelectAny and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, SelectAny, 'SelectAny', 1)  #107 (line in Coconut source)
                        _coconut_match_set_name_predicates = _coconut_match_temp_4  #107 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #107 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_5[0]  #107 (line in Coconut source)
                            if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                _coconut_match_check_0 = True  #107 (line in Coconut source)
                if _coconut_match_check_0:  #107 (line in Coconut source)
                    before = _coconut_match_set_name_before  #107 (line in Coconut source)
                    predicates = _coconut_match_set_name_predicates  #107 (line in Coconut source)

                    return SelectAny((*before, *predicates))  #107 (line in Coconut source)

            if not _coconut_match_check_0:  #108 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
                if _coconut_match_args_len == 2:  #108 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #108 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, SelectText):  #108 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is SelectText and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, SelectText, 'SelectText', 0)  #108 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #108 (line in Coconut source)
                            if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                _coconut_match_check_0 = True  #108 (line in Coconut source)
                if _coconut_match_check_0:  #108 (line in Coconut source)

                    return _coconut_tail_call_of(error)("Scalpel: text doesn't have attributes")  #108 (line in Coconut source)


            if _coconut_match_check_0 is False:  #103 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def constrained:', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)




    if TYPE_CHECKING:  #110 (line in Coconut source)
        def matches(self: SelectNode, tag: Tag[str]) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #112 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, TagText, 'TagText', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #116 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, TagText, 'TagText', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
            if _coconut.isinstance(self, SelectNamed) and _coconut.isinstance(tag, TagOpen) and _coconut.bool():  #113 (line in Coconut source)
                _coconut_case_item_0 = _coconut.fields_of(TagOpen)(tag)[0]  #113 (line in Coconut source)
                name = self.name  #113 (line in Coconut source)
                _coconut_case_predicates_0 = self.predicates  #113 (line in Coconut source)
                _coconut_case_attributes_0 = _coconut.fields_of(TagOpen)(tag)[1]  #113 (line in Coconut source)
                return all((p.check(_coconut_case_attributes_0) for p in _coconut_case_predicates_0))  #114 (line in Coconut source)
            if _coconut.isinstance(self, SelectAny) and _coconut.isinstance(self.predicates, _coconut.abc.Sequence) and not _coconut.isinstance(self.predicates, (_coconut.str, _coconut.bytes)) and _coconut.len(self.predicates) == 0 and _coconut.isinstance(tag, TagText) and _coconut.bool():  #115 (line in Coconut source)
                return True  #115 (line in Coconut source)
            if _coconut.isinstance(self, SelectAny) and _coconut.isinstance(tag, TagOpen):  #116 (line in Coconut source)
                _coconut_case_predicates_1 = self.predicates  #116 (line in Coconut source)
                _coconut_case_attributes_1 = _coconut.fields_of(TagOpen)(tag)[1]  #116 (line in Coconut source)
                return all((p.check(_coconut_case_attributes_1) for p in _coconut_case_predicates_1))  #116 (line in Coconut source)
            if _coconut.isinstance(self, SelectText) and _coconut.isinstance(tag, TagText):  #117 (line in Coconut source)
                return True  #117 (line in Coconut source)
            return False  #118 (line in Coconut source)


    else:  #110 (line in Coconut source)
        @_coconut_match_params('2 self, tag', {"tag": 'Tag[str]', "return": 'bool'}, classdict=_coconut.locals())  #110 (line in Coconut source)
        def matches(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #110 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #110 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #110 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
            if not _coconut_match_check_1:  #112 (line in Coconut source)
                if _coconut_match_args_len == 2:  #112 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #112 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #112 (line in Coconut source)
                    if (  #112 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_8, SelectNamed)) and (_coconut.isinstance(_coconut_match_temp_9, TagOpen)):  #113 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is SelectNamed and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, SelectNamed, 'SelectNamed', 2)  #112 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                        if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #112 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_10[0]  #112 (line in Coconut source)
                            _coconut_match_set_name_predicates = _coconut_match_temp_10[1]  #112 (line in Coconut source)
                            name = _coconut_match_set_name_name  #112 (line in Coconut source)
                            _coconut_match_set_name_attributes = _coconut_match_temp_11[1]  #112 (line in Coconut source)
                            if _coconut_match_temp_11[0] == name:  #112 (line in Coconut source)
                                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                                    _coconut_match_check_1 = True  #112 (line in Coconut source)
                if _coconut_match_check_1:  #112 (line in Coconut source)
                    name = _coconut_match_set_name_name  #112 (line in Coconut source)
                    predicates = _coconut_match_set_name_predicates  #112 (line in Coconut source)
                    attributes = _coconut_match_set_name_attributes  #112 (line in Coconut source)

                    return all((p.check(attributes) for p in predicates))  #114 (line in Coconut source)

            if not _coconut_match_check_1:  #115 (line in Coconut source)
                if _coconut_match_args_len == 2:  #115 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #115 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_12, SelectAny)) and (_coconut.isinstance(_coconut_match_temp_13, TagText)):  #115 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is SelectAny and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, SelectAny, 'SelectAny', 1)  #115 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, TagText, 'TagText', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #115 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14[0]  #115 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 0):  #115 (line in Coconut source)
                                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                    _coconut_match_check_1 = True  #115 (line in Coconut source)
                if _coconut_match_check_1:  #115 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #115 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def matches:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)

                    return True  #115 (line in Coconut source)

            if not _coconut_match_check_1:  #116 (line in Coconut source)
                if _coconut_match_args_len == 2:  #116 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #116 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #116 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_17, SelectAny)) and (_coconut.isinstance(_coconut_match_temp_18, TagOpen)):  #116 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is SelectAny and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, SelectAny, 'SelectAny', 1)  #116 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                        if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #116 (line in Coconut source)
                            _coconut_match_set_name_predicates = _coconut_match_temp_19[0]  #116 (line in Coconut source)
                            _coconut_match_set_name_attributes = _coconut_match_temp_20[1]  #116 (line in Coconut source)
                            if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                _coconut_match_check_1 = True  #116 (line in Coconut source)
                if _coconut_match_check_1:  #116 (line in Coconut source)
                    predicates = _coconut_match_set_name_predicates  #116 (line in Coconut source)
                    attributes = _coconut_match_set_name_attributes  #116 (line in Coconut source)

                    return all((p.check(attributes) for p in predicates))  #116 (line in Coconut source)

            if not _coconut_match_check_1:  #117 (line in Coconut source)
                if _coconut_match_args_len == 2:  #117 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #117 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #117 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_21, SelectText)) and (_coconut.isinstance(_coconut_match_temp_22, TagText)):  #117 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is SelectText and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, SelectText, 'SelectText', 0)  #117 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, TagText, 'TagText', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                        if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None):  #117 (line in Coconut source)
                            if not _coconut_match_kwargs:  #117 (line in Coconut source)
                                _coconut_match_check_1 = True  #117 (line in Coconut source)
                if _coconut_match_check_1:  #117 (line in Coconut source)

                    return True  #117 (line in Coconut source)

            if not _coconut_match_check_1:  #118 (line in Coconut source)
                if _coconut_match_args_len == 2:  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_1 = True  #118 (line in Coconut source)
                if _coconut_match_check_1:  #118 (line in Coconut source)

                    return False  #118 (line in Coconut source)



            if _coconut_match_check_1 is False:  #110 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def matches:', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SelectNode'))(_coconut_union_SelectNode)  #94 (line in Coconut source)
class SelectNamed(_coconut_union_SelectNode, _coconut.typing.NamedTuple("SelectNamed", [("name", 'str'), ("predicates", '_coconut.typing.Sequence[AttributePredicate]')]), _coconut.union_variant):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('name', 'predicates')  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        name: str  #98 (line in Coconut source)
        predicates: _coconut.typing.Sequence[AttributePredicate]  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, predicates,) = _coconut.data_field_getters(2)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'predicates'))  #98 (line in Coconut source)
class SelectAny(_coconut_union_SelectNode, _coconut.typing.NamedTuple("SelectAny", [("predicates", '_coconut.typing.Sequence[AttributePredicate]')]), _coconut.union_variant):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('predicates',)  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        predicates: _coconut.typing.Sequence[AttributePredicate]  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (predicates,) = _coconut.data_field_getters(1)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('predicates',))  #99 (line in Coconut source)
class SelectText(_coconut_union_SelectNode, _coconut.collections.namedtuple("SelectText", ()), _coconut.union_variant):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ()  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    SelectNode = SelectNamed | SelectAny | SelectText  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    _coconut_union_SelectNode.__union_variants__ = (SelectNamed, SelectAny, SelectText)  #94 (line in Coconut source)
    _coconut_union_SelectNode.__union__ = _coconut_union_SelectNode  #94 (line in Coconut source)
    SelectNode = _coconut_union_SelectNode  #94 (line in Coconut source)

if TYPE_CHECKING:  #121 (line in Coconut source)
    Step = _coconut.TypeAliasType("Step", '(_coconut.typing.Tuple[SelectNode, _coconut.typing.Optional[int]])')  # type: _coconut.typing.TypeAlias  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    Step = _coconut_type_alias('Step', '(_coconut.typing.Tuple[SelectNode, _coconut.typing.Optional[int]])', _coconut.globals())  #121 (line in Coconut source)



class Selector(_coconut.typing.NamedTuple("Selector", [("steps", '_coconut.typing.Sequence[Step]')])):  #124 (line in Coconut source)
    """
    newtype Selector
    -- what to find, inside of what, …, and how deep each has to be, if it matters
    """  #128 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('steps',)  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        steps: _coconut.typing.Sequence[Step]  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (steps,) = _coconut.data_field_getters(1)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)

    def __floordiv__(self, other: _coconut.typing.Union[Selector, str]) -> Selector:  #129 (line in Coconut source)
        return Selector((*self.steps, *toSelector(other).steps))  #129 (line in Coconut source)


    def __rfloordiv__(self, other: str) -> Selector:  #131 (line in Coconut source)
        return toSelector(other) // self  #131 (line in Coconut source)


    @_coconut_tco  #133 (line in Coconut source)
    def __matmul__(self, predicates: _coconut.typing.Union[AttributePredicate, _coconut.typing.Sequence[AttributePredicate]]) -> Selector:  #133 (line in Coconut source)
        _coconut_where_more_0 = (predicates,) if (isinstance)(predicates, AttributePredicate) else predicates  #135 (line in Coconut source)

        return _coconut_tail_call_of(self._with_last)(lambda node, depth: (node.constrained(_coconut_where_more_0), depth))  #134 (line in Coconut source)


    def _with_last(self, func: _coconut.typing.Callable[[SelectNode, _coconut.typing.Optional[int]], Step]) -> Selector:  #137 (line in Coconut source)
        return Selector((*self.steps[:-1], func(*self.steps[-1])))  #138 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('steps',))  #138 (line in Coconut source)

def tagSelector(name: str) -> Selector:  #141 (line in Coconut source)
    """
    tagSelector :: String -> Selector
    -- a tag with this name, of whatever case
    """  #145 (line in Coconut source)
    return Selector(((SelectNamed(name.lower(), ()), None),))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagSelector)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def toSelector(selector: _coconut.typing.Union[Selector, str]) -> Selector:  #149 (line in Coconut source)
    """
    fromString :: String -> Selector
    """  #152 (line in Coconut source)
    if (isinstance)(selector, Selector):  #153 (line in Coconut source)
        return selector  #153 (line in Coconut source)
    return _coconut_tail_call_of(tagSelector)(selector)  #153 (line in Coconut source)


#: anySelector :: Selector
#: -- any tag, or text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSelector)  #149 (line in Coconut source)


anySelector = Selector(((SelectAny(()), None),))  #158 (line in Coconut source)

#: AnyTag :: TagName
#: -- any tag, `@` some predicates
AnyTag = anySelector  #162 (line in Coconut source)

#: textSelector :: Selector
textSelector = Selector(((SelectText(), None),))  #165 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def atDepth(selector: _coconut.typing.Union[Selector, str], depth: int) -> Selector:  #168 (line in Coconut source)
    """
    atDepth :: Selector -> Int -> Selector
    -- only so many tags deep inside of what comes before it, as in
    --  tagSelector("ul") // "li" `atDepth` 1 for its own items
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(toSelector(selector)._with_last)(lambda node, _: (node, depth))  #174 (line in Coconut source)


# Pages:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atDepth)  #168 (line in Coconut source)


class Node(_coconut.typing.NamedTuple("Node", [("start", 'int'), ("end", 'int'), ("inside", 'T.Any'), ("nested", 'bool')])):  #180 (line in Coconut source)
    """
    What starts at a tag and ends at another one (which is the same one for
    text and for tags that aren't closed), by their numbers, with the nodes
    inside of it. If all of those were closed before what they're in was, it's
    nested.
    """  #186 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    _coconut_is_data = True  #180 (line in Coconut source)
    __match_args__ = ('start', 'end', 'inside', 'nested')  #180 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
    def __eq__(self, other):  #180 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #180 (line in Coconut source)
    def __hash__(self):  #180 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #180 (line in Coconut source)
    if not TYPE_CHECKING:  #180 (line in Coconut source)
        start: int  #180 (line in Coconut source)
        end: int  #180 (line in Coconut source)
        inside: T.Any  #180 (line in Coconut source)
        nested: bool  #180 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #180 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end, inside, nested,) = _coconut.data_field_getters(4)  #180 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)

    def holds(self, other: Node) -> bool:  #187 (line in Coconut source)
        return self.start < other.start and other.end < self.end  #187 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end', 'inside', 'nested'))  #187 (line in Coconut source)

class TagSpec(_coconut.typing.NamedTuple("TagSpec", [("tags", '_coconut.typing.Sequence[Tag[str]]'), ("forest", '_coconut.typing.Sequence[Node]'), ("nested", 'bool'), ("place", 'int'), ("inChroot", 'bool')])):  #190 (line in Coconut source)
    """
    type TagSpec str = (TagVector str, TagForest, SelectContext)
    -- part of a page: all of its tags, and which nodes are in this part.
    --  Also where that was among what a selector found, if one did.
    """  #195 (line in Coconut source)


    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ('tags', 'forest', 'nested', 'place', 'inChroot')  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        tags: _coconut.typing.Sequence[Tag[str]]  #190 (line in Coconut source)
        forest: _coconut.typing.Sequence[Node]  #190 (line in Coconut source)
        nested: bool  #190 (line in Coconut source)
        place: int  #190 (line in Coconut source)
        inChroot: bool  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tags, forest, nested, place, inChroot,) = _coconut.data_field_getters(5)  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tags', 'forest', 'nested', 'place', 'inChroot'))  #190 (line in Coconut source)

def tagsToSpec(tags: _coconut.typing.Sequence[Tag[str]]) -> TagSpec:  #198 (line in Coconut source)
    """
    tagsToSpec :: StringLike str => [Tag str] -> TagSpec str
    """  #201 (line in Coconut source)
    _coconut_where_forest_0 = tuple(_unlinked(reduce(_coconut_partial(_enclosed, tags, _ends(tags)), reversed(range(len(tags))), ())))  #203 (line in Coconut source)


    return TagSpec(tags, _coconut_where_forest_0, all(map(((lambda _coconut_obj: _coconut_obj.nested) if TYPE_CHECKING else _coconut.operator.attrgetter("nested")), _coconut_where_forest_0)), 0, False)  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagsToSpec)  #198 (line in Coconut source)


if TYPE_CHECKING:  #206 (line in Coconut source)
    def _name_of(tag: Tag[str]) -> _coconut.typing.Optional[str]:  #206 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        if _coconut.isinstance(tag, TagOpen):  #208 (line in Coconut source)
            _coconut_case_name_0 = _coconut.fields_of(TagOpen)(tag)[0]  #208 (line in Coconut source)
            return _coconut_case_name_0  #208 (line in Coconut source)
        if _coconut.isinstance(tag, TagClose):  #209 (line in Coconut source)
            _coconut_case_name_1 = _coconut.fields_of(TagClose)(tag)[0]  #209 (line in Coconut source)
            return _coconut_case_name_1  #209 (line in Coconut source)
        return None  #210 (line in Coconut source)


else:  #206 (line in Coconut source)
    @_coconut_match_params('1 tag', {"tag": 'Tag[str]', "return": '_coconut.typing.Optional[str]'})  #206 (line in Coconut source)
    def _name_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        if not _coconut_match_check_2:  #208 (line in Coconut source)
            if _coconut_match_args_len == 1:  #208 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, TagOpen):  #208 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #208 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_26[0]  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_2 = True  #208 (line in Coconut source)
            if _coconut_match_check_2:  #208 (line in Coconut source)
                name = _coconut_match_set_name_name  #208 (line in Coconut source)

                return name  #208 (line in Coconut source)

        if not _coconut_match_check_2:  #209 (line in Coconut source)
            if _coconut_match_args_len == 1:  #209 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, TagClose):  #209 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_28[0]  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_2 = True  #209 (line in Coconut source)
            if _coconut_match_check_2:  #209 (line in Coconut source)
                name = _coconut_match_set_name_name  #209 (line in Coconut source)

                return name  #209 (line in Coconut source)

        if not _coconut_match_check_2:  #210 (line in Coconut source)
            if _coconut_match_args_len == 1:  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_2 = True  #210 (line in Coconut source)
            if _coconut_match_check_2:  #210 (line in Coconut source)

                return None  #210 (line in Coconut source)



        if _coconut_match_check_2 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _name_of:', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)




def _ends(tags: _coconut.typing.Sequence[Tag[str]]) -> T.Mapping[int, int]:  #213 (line in Coconut source)
    """Where each tag that's closed is closed."""  #214 (line in Coconut source)
    if TYPE_CHECKING:  #215 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((i, opens)) for [i, _coconut_wildcard, opens] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #215 (line in Coconut source)
    else:  #215 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #215 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #215 (line in Coconut source)
            _coconut_match_check_3 = False  #215 (line in Coconut source)
            if TYPE_CHECKING:  #215 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #215 (line in Coconut source)
                _coconut_match_set_name_opens = _coconut_sentinel  #215 (line in Coconut source)
                i = _coconut_sentinel  #215 (line in Coconut source)
                opens = _coconut_sentinel  #215 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #215 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #215 (line in Coconut source)
            if _coconut_match_args_len == 1:  #215 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #215 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 3):  #215 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_29[0]  #215 (line in Coconut source)
                    _coconut_match_set_name_opens = _coconut_match_temp_29[2]  #215 (line in Coconut source)
                    if not _coconut_match_kwargs:  #215 (line in Coconut source)
                        _coconut_match_check_3 = True  #215 (line in Coconut source)
            if _coconut_match_check_3:  #215 (line in Coconut source)
                i = _coconut_match_set_name_i  #215 (line in Coconut source)
                opens = _coconut_match_set_name_opens  #215 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #215 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'|> collectby$(.[1], ?, value_func=(def ((i, _, opens)) => (i, opens)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #215 (line in Coconut source)
            if _coconut_match_check_3 is False:  #215 (line in Coconut source)
                raise _coconut_FunctionMatchError('|> collectby$(.[1], ?, value_func=(def ((i, _, opens)) => (i, opens)))', _coconut_match_args, _coconut_match_kwargs)  #215 (line in Coconut source)
            return (i, opens)  #215 (line in Coconut source)

    _coconut_where_by_name_0 = (  #216 (line in Coconut source)
        (_coconut_lambda_partial(collectby, _coconut.operator.itemgetter((1)), value_func=(((lambda _coconut_lambda_arg_0: ([((i, opens)) for [i, _coconut_wildcard, opens] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))))(  #219 (line in Coconut source)
        (filter)(_coconut_base_compose(_coconut.operator.itemgetter((1)), ((_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ())), 0, False)),  #218 (line in Coconut source)
        [(i, _name_of(tag), (isinstance)(tag, TagOpen)) for i, tag in enumerate(tags)])))  #217 (line in Coconut source)


    return {start: end for closes in _coconut_where_by_name_0.values() for _, (start, end) in _coconut_iter_getitem(scan(_closing, closes, ((), (0, 0))), _coconut.slice(1, None))}  #215 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ends)  #213 (line in Coconut source)


if TYPE_CHECKING:  #223 (line in Coconut source)
    def _closing(state: (_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[int, int])]), tag: (_coconut.typing.Tuple[int, bool])) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[int, int])]):  #223 (line in Coconut source)
        """The tags of one name that are open, and the start and end of one that just closed."""  #223 (line in Coconut source)

        _coconut_case_item_1 = state  #226 (line in Coconut source)
        _coconut_case_item_2 = tag  #226 (line in Coconut source)
        if _coconut.bool():  #226 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #226 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #226 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #226 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #226 (line in Coconut source)
            _coconut_case_opened_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #226 (line in Coconut source)
            _coconut_case_i_0 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #226 (line in Coconut source)
            opens = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #226 (line in Coconut source)
            if opens:  #226 (line in Coconut source)
                return ((_coconut_case_i_0, _coconut_case_opened_0), (_coconut_case_i_0, _coconut_case_i_0))  #226 (line in Coconut source)
        _coconut_case_item_3 = state  #227 (line in Coconut source)
        _coconut_case_item_4 = tag  #227 (line in Coconut source)
        if _coconut.bool():  #227 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #227 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #227 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #227 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #227 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #227 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #227 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #227 (line in Coconut source)
            start = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #227 (line in Coconut source)
            _coconut_case_opened_1 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #227 (line in Coconut source)
            _coconut_case_i_1 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #227 (line in Coconut source)
            return (_coconut_case_opened_1, (start, _coconut_case_i_1))  #227 (line in Coconut source)
        _coconut_case_item_6 = state  #228 (line in Coconut source)
        _coconut_case_item_7 = tag  #228 (line in Coconut source)
        if _coconut.bool():  #228 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #228 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #228 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #228 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #228 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 0  #228 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #228 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #228 (line in Coconut source)
            _coconut_case_i_2 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #228 (line in Coconut source)
            return ((), (_coconut_case_i_2, _coconut_case_i_2))  #228 (line in Coconut source)


# The nodes from a tag on are a linked list. The tag before takes those that
#  start inside of it, and leaves those that end outside of it after itself
#  (where Haskell would then find what's in them, but not in it, twice).


        raise _coconut.NotImplementedError  #223 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(state: (_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[int, int])]), tag: (_coconut.typing.Tuple[int, bool])) -> None:  #223 (line in Coconut source)
        if _coconut.isinstance(state, _coconut.tuple) and _coconut.len(state) == 2:  #223 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = state[0]  #223 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #223 (line in Coconut source)
                if _coconut.isinstance(tag, _coconut.tuple) and _coconut.len(tag) == 2:  #223 (line in Coconut source)
                    pass  #223 (line in Coconut source)
                else:  #223 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(tag, tag if not _coconut.isinstance(tag, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #223 (line in Coconut source)
            elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 0:  #223 (line in Coconut source)
                _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #223 (line in Coconut source)
                if _coconut.isinstance(tag, _coconut.tuple) and _coconut.len(tag) == 2:  #223 (line in Coconut source)
                    pass  #223 (line in Coconut source)
                else:  #223 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(tag, tag if not _coconut.isinstance(tag, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #223 (line in Coconut source)
            else:  #223 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #223 (line in Coconut source)
        else:  #223 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(state, state if not _coconut.isinstance(state, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #223 (line in Coconut source)

else:  #223 (line in Coconut source)
    @_coconut_match_params('2 state, tag', {"state": '(_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[int, int])])', "tag": '(_coconut.typing.Tuple[int, bool])', "return": '(_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[int, int])])'})  #223 (line in Coconut source)
    def _closing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #223 (line in Coconut source)
        """The tags of one name that are open, and the start and end of one that just closed."""  #223 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #223 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #223 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #223 (line in Coconut source)
        if not _coconut_match_check_4:  #226 (line in Coconut source)
            if _coconut_match_args_len == 2:  #226 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #226 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #226 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_30) == 2) and ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 2):  #226 (line in Coconut source)
                    _coconut_match_set_name_opened = _coconut_match_temp_30[0]  #226 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_31[0]  #226 (line in Coconut source)
                    _coconut_match_set_name_opens = _coconut_match_temp_31[1]  #226 (line in Coconut source)
                    if not _coconut_match_kwargs:  #226 (line in Coconut source)
                        _coconut_match_check_4 = True  #226 (line in Coconut source)
            if _coconut_match_check_4:  #226 (line in Coconut source)
                opened = _coconut_match_set_name_opened  #226 (line in Coconut source)
                i = _coconut_match_set_name_i  #226 (line in Coconut source)
                opens = _coconut_match_set_name_opens  #226 (line in Coconut source)
                if opens:  #226 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #226 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _closing:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #226 (line in Coconut source)

                    return ((i, opened), (i, i))  #226 (line in Coconut source)
                else:  #226 (line in Coconut source)
                    _coconut_match_check_4 = False  #226 (line in Coconut source)

        if not _coconut_match_check_4:  #227 (line in Coconut source)
            if _coconut_match_args_len == 2:  #227 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #227 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #227 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 2) and ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 2):  #227 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_32[0]  #227 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_33[0]  #227 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #227 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_34[0]  #227 (line in Coconut source)
                        _coconut_match_set_name_opened = _coconut_match_temp_34[1]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_4 = True  #227 (line in Coconut source)
            if _coconut_match_check_4:  #227 (line in Coconut source)
                start = _coconut_match_set_name_start  #227 (line in Coconut source)
                opened = _coconut_match_set_name_opened  #227 (line in Coconut source)
                i = _coconut_match_set_name_i  #227 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #227 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _closing:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #227 (line in Coconut source)

                return (opened, (start, i))  #227 (line in Coconut source)

        if not _coconut_match_check_4:  #228 (line in Coconut source)
            if _coconut_match_args_len == 2:  #228 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #228 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #228 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2) and ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_36) == 2):  #228 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_35[0]  #228 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_36[0]  #228 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_37) == 0):  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_4 = True  #228 (line in Coconut source)
            if _coconut_match_check_4:  #228 (line in Coconut source)
                i = _coconut_match_set_name_i  #228 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #228 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _closing:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #228 (line in Coconut source)

                return ((), (i, i))  #228 (line in Coconut source)








        if _coconut_match_check_4 is False:  #223 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _closing:', _coconut_match_args, _coconut_match_kwargs)  #223 (line in Coconut source)




def _enclosed(tags: _coconut.typing.Sequence[Tag[str]], ends: T.Mapping[int, int], after: T.Any, i: int) -> T.Any:  #236 (line in Coconut source)
    if not (isinstance)(tags[i], (TagOpen, TagText)):  #237 (line in Coconut source)
        return after  #238 (line in Coconut source)
    end = ends.get(i, i)  #239 (line in Coconut source)
    inside, rest = _starting_before(end, after, ())  #240 (line in Coconut source)
    kept = [node for node in inside if node.end <= end]  #241 (line in Coconut source)
    moved = [node for node in inside if node.end > end]  #242 (line in Coconut source)
    return (  #243 (line in Coconut source)
        Node(i, end, tuple(kept), not moved and all(map(((lambda _coconut_obj: _coconut_obj.nested) if TYPE_CHECKING else _coconut.operator.attrgetter("nested")), inside))),  #244 (line in Coconut source)
        reduce(lambda others, node: (node, others), reversed(moved), rest))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enclosed)  #236 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def _starting_before(end: int, nodes: T.Any, found: T.Any) -> (_coconut.typing.Tuple[T.List[Node], T.Any]):  #249 (line in Coconut source)
    while True:  #249 (line in Coconut source)
        if nodes and nodes[0].start < end:  #250 (line in Coconut source)
            try:  #250 (line in Coconut source)
                _coconut_tre_check_0 = _starting_before is _coconut_recursive_func_0  #250 (line in Coconut source)
            except _coconut.NameError:  #250 (line in Coconut source)
                _coconut_tre_check_0 = False  #250 (line in Coconut source)
            if _coconut_tre_check_0:  #250 (line in Coconut source)
                (end, nodes, found,) = (end, nodes[1], (nodes[0], found),)  #250 (line in Coconut source)
                continue  #250 (line in Coconut source)
            else:  #250 (line in Coconut source)
                return _coconut_tail_call_of(_starting_before)(end, nodes[1], (nodes[0], found))  #250 (line in Coconut source)
        return ([*_unlinked(found),][::-1], nodes)  #251 (line in Coconut source)
        return None  #249 (line in Coconut source)


_coconut_recursive_func_0 = _starting_before  #249 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starting_before)  #249 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def _unlinked(nodes: T.Any) -> _coconut.typing.Iterable[Node]:  #255 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda rest: rest or None, nodes)  #256 (line in Coconut source)


# Finding what a selector matches, by going through a stack of nodes that
#  haven't been looked at, each of which is the ith of its siblings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlinked)  #255 (line in Coconut source)


class Search(_coconut.typing.NamedTuple("Search", [("steps", '_coconut.typing.Sequence[Step]'), ("forest", '_coconut.typing.Sequence[Node]'), ("i", 'int'), ("root", '_coconut.typing.Sequence[Node]'), ("depth", 'int')])):  #263 (line in Coconut source)
    """
    Where to look next, and for what. root is where the first of the steps
    is being looked for, and depth is how many nodes of it this is in.
    """  #267 (line in Coconut source)


    __slots__ = ()  #263 (line in Coconut source)
    _coconut_is_data = True  #263 (line in Coconut source)
    __match_args__ = ('steps', 'forest', 'i', 'root', 'depth')  #263 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #263 (line in Coconut source)
    def __eq__(self, other):  #263 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #263 (line in Coconut source)
    def __hash__(self):  #263 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #263 (line in Coconut source)
    if not TYPE_CHECKING:  #263 (line in Coconut source)
        steps: _coconut.typing.Sequence[Step]  #263 (line in Coconut source)
        forest: _coconut.typing.Sequence[Node]  #263 (line in Coconut source)
        i: int  #263 (line in Coconut source)
        root: _coconut.typing.Sequence[Node]  #263 (line in Coconut source)
        depth: int  #263 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #263 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #263 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #263 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #263 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #263 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (steps, forest, i, root, depth,) = _coconut.data_field_getters(5)  #263 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #263 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('steps', 'forest', 'i', 'root', 'depth'))  #263 (line in Coconut source)

def select(selector: _coconut.typing.Union[Selector, str], spec: TagSpec) -> T.List[TagSpec]:  #270 (line in Coconut source)
    """
    select :: StringLike str => Selector -> TagSpec str -> [TagSpec str]
    -- each part that a selector matches, from the start, including those
    --  that are inside of each other
    """  #275 (line in Coconut source)
    _coconut_where_start_0 = (Search(toSelector(selector).steps, spec.forest, 0, spec.forest, 0), ())  #280 (line in Coconut source)


    return [  #276 (line in Coconut source)
        TagSpec(spec.tags, (node,), spec.nested, i, True)  #277 (line in Coconut source)
        for i, node in enumerate(flatten(unfold(_coconut_partial(_searched, spec), _coconut_where_start_0)))]  #278 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(select)  #270 (line in Coconut source)


def _searched(spec: TagSpec, searches: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Sequence[Node], T.Any])]:  #283 (line in Coconut source)
    """What's found at the first place to look, and where to go on."""  #284 (line in Coconut source)
    if not searches:  #285 (line in Coconut source)
        return None  #286 (line in Coconut source)
    here, others = searches  #287 (line in Coconut source)
    if here.i == len(here.forest):  #288 (line in Coconut source)
        return ((), others)  #289 (line in Coconut source)
    node = here.forest[here.i]  #290 (line in Coconut source)
    (wanted, limit), *later = here.steps  #291 (line in Coconut source)
    beyond = (here._replace(i=here.i + 1), others)  #292 (line in Coconut source)
    depth = 0 if limit is None else here.depth if spec.nested else _depth(node, here.root)  #293 (line in Coconut source)
    if limit is not None and depth > limit:  #294 (line in Coconut source)
        return ((), beyond)  #295 (line in Coconut source)
    inside = (Search(here.steps, node.inside, 0, here.root, here.depth + 1), beyond)  #296 (line in Coconut source)
    if (limit is not None and depth < limit) or not wanted.matches(spec.tags[node.start]):  #297 (line in Coconut source)
        return ((), inside)  #298 (line in Coconut source)
    if not later:  #299 (line in Coconut source)
        return ((node,), inside)  #300 (line in Coconut source)
    beside = () if spec.nested else tuple(_overlapping(node, here.forest[here.i + 1:]))  #301 (line in Coconut source)
    return ((), (Search(later, (*node.inside, *beside), 0, (node, *beside), 1), beyond))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_searched)  #283 (line in Coconut source)


def _depth(node: Node, forest: _coconut.typing.Sequence[Node]) -> int:  #305 (line in Coconut source)
    """How many of the nodes in a forest another one is in, which may be of different branches."""  #306 (line in Coconut source)
    return sum((1 + _depth(node, other.inside) for other in forest if other.holds(node)))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_depth)  #305 (line in Coconut source)


def _overlapping(node: Node, forest: _coconut.typing.Sequence[Node]) -> _coconut.typing.Iterable[Node]:  #310 (line in Coconut source)
    """The nodes that are in this one, although they're in the forest beside it."""  #311 (line in Coconut source)
    return [node_or_deeper for other in forest for node_or_deeper in (  #312 (line in Coconut source)
        (other,) if node.holds(other)  #313 (line in Coconut source)
        else () if node.end < other.start or other.end < node.start  #314 (line in Coconut source)
        else _overlapping(node, other.inside))]  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_overlapping)  #310 (line in Coconut source)


__all__ = [  #319 (line in Coconut source)
    "AttributePredicate",  #320 (line in Coconut source)
    "AnyAttribute",  #321 (line in Coconut source)
    "hasClass",  #322 (line in Coconut source)
    "notP",  #323 (line in Coconut source)
    "match",  #324 (line in Coconut source)
    "SelectNode",  #325 (line in Coconut source)
    "Selector",  #326 (line in Coconut source)
    "tagSelector",  #327 (line in Coconut source)
    "toSelector",  #328 (line in Coconut source)
    "anySelector",  #329 (line in Coconut source)
    "AnyTag",  #330 (line in Coconut source)
    "textSelector",  #331 (line in Coconut source)
    "atDepth",  #332 (line in Coconut source)
    "Node",  #333 (line in Coconut source)
    "TagSpec",  #334 (line in Coconut source)
    "tagsToSpec",  #335 (line in Coconut source)
    "Search",  #336 (line in Coconut source)
    "select", "_coconut_op_U40_U3d_U3d", "_coconut_op_U40_U3d_U7e",  #337 (line in Coconut source)
    "AttributeName",  #340 (line in Coconut source)
    "Step",  #341 (line in Coconut source)
    "SelectNamed",  #342 (line in Coconut source)
    "SelectAny",  #343 (line in Coconut source)
    "SelectText"]  #344 (line in Coconut source)
