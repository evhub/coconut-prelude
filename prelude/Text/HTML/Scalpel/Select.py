#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x221e0480

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.types import error  #15 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Attribute  #16 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Tag  #16 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagClose  #16 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagOpen  #16 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagText  #16 (line in Coconut source)
from prelude.Text.Regex.Base import matchTest  #17 (line in Coconut source)


# Predicates:


class AttributePredicate(_coconut.NamedTuple("AttributePredicate", [("check", '_coconut.typing.Callable[[_coconut.typing.Sequence[Attribute[str]]], bool]')])):  #23 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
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
        (((_coconut.isinstance)(name, AnyAttribute) or name.lower() == key) and matches(value)  #43 (line in Coconut source)
        for key, value in attributes)))  #44 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_attribute)  #41 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def _coconut_op_U40_U3d_U3d(name: AttributeName, value: str) -> AttributePredicate:  #52 (line in Coconut source)
    """
    (@=) :: AttributeName -> String -> AttributePredicate
    -- an attribute that has this value, all of it
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(_any_attribute)(name, (_coconut_complex_partial(_coconut.operator.eq, {1: value}, 2, ())))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3d_U3d)  #52 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _coconut_op_U40_U3d_U7e(name: AttributeName, regex: T.Any) -> AttributePredicate:  #60 (line in Coconut source)
    """
    (@=~) :: RegexLike re String => AttributeName -> re -> AttributePredicate
    -- an attribute whose value a regular expression from one of the
    --  modules under Text.Regex matches (somewhere)
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(_any_attribute)(name, _coconut_partial(matchTest, regex))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3d_U7e)  #60 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def hasClass(name: str) -> AttributePredicate:  #69 (line in Coconut source)
    """
    hasClass :: String -> AttributePredicate
    -- which has other classes too, maybe
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(_any_attribute)("class", lambda value: name in value.split(" "))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasClass)  #69 (line in Coconut source)


def notP(predicate: AttributePredicate) -> AttributePredicate:  #77 (line in Coconut source)
    """
    notP :: AttributePredicate -> AttributePredicate
    """  #80 (line in Coconut source)
    return AttributePredicate(lambda attributes: not predicate.check(attributes))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notP)  #77 (line in Coconut source)


def match(func: _coconut.typing.Callable[[str, str], bool]) -> AttributePredicate:  #84 (line in Coconut source)
    """
    match :: (String -> String -> Bool) -> AttributePredicate
    -- an attribute whose name and value func is true for
    """  #88 (line in Coconut source)
    return AttributePredicate(lambda attributes: any((func(key, value) for key, value in attributes)))  #89 (line in Coconut source)


# Selectors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match)  #84 (line in Coconut source)


class _coconut_union_SelectNode(_coconut.union_base):  #95 (line in Coconut source)
    """
    data SelectNode = SelectNode Text [AttributePredicate] | SelectAny [AttributePredicate] | SelectText
    """  #98 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    if TYPE_CHECKING:  #95 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SelectNamed], _coconut.typing.Type[SelectAny], _coconut.typing.Type[SelectText]], ...]]'  #95 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SelectNode]]'  #95 (line in Coconut source)
    else:  #95 (line in Coconut source)
        _coconut_union_variants = ('SelectNamed', 'SelectAny', 'SelectText')  #95 (line in Coconut source)

    if TYPE_CHECKING:  #104 (line in Coconut source)
        @_coconut_tco  #104 (line in Coconut source)
        def constrained(self: SelectNode, predicates: _coconut.typing.Sequence[AttributePredicate]) -> SelectNode:  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            """The same, with more predicates."""  #104 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #104 (line in Coconut source)
                if _coconut.isinstance(self, SelectNamed) or _coconut.isinstance(self, SelectAny) or _coconut.isinstance(self, SelectText):  #104 (line in Coconut source)
                    pass  #104 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #104 (line in Coconut source)
            if _coconut.isinstance(self, SelectNamed):  #107 (line in Coconut source)
                name = self.name  #107 (line in Coconut source)
                _coconut_case_before_0 = self.predicates  #107 (line in Coconut source)
                return SelectNamed(name, (*_coconut_case_before_0, *predicates))  #107 (line in Coconut source)
            if _coconut.isinstance(self, SelectAny):  #110 (line in Coconut source)
                _coconut_case_before_1 = self.predicates  #110 (line in Coconut source)
                return SelectAny((*_coconut_case_before_1, *predicates))  #110 (line in Coconut source)
            if _coconut.isinstance(self, SelectText):  #111 (line in Coconut source)
                return error("Scalpel: text doesn't have attributes")  #111 (line in Coconut source)

            raise _coconut.NotImplementedError  #104 (line in Coconut source)
    else:  #104 (line in Coconut source)
        @_coconut_tco  #104 (line in Coconut source)
        @_coconut_match_params('1 self, predicates', {"predicates": '_coconut.typing.Sequence[AttributePredicate]', "return": 'SelectNode'}, classdict=_coconut.locals())  #104 (line in Coconut source)
        def constrained(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
            """The same, with more predicates."""  #104 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #104 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #104 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
            if not _coconut_match_check_0:  #107 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("predicates" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #107 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("predicates")  #107 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, SelectNamed):  #107 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is SelectNamed and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, SelectNamed, 'SelectNamed', 2)  #107 (line in Coconut source)
                        _coconut_match_set_name_predicates = _coconut_match_temp_1  #107 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #107 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_2[0]  #107 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_2[1]  #107 (line in Coconut source)
                            if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                _coconut_match_check_0 = True  #107 (line in Coconut source)
                if _coconut_match_check_0:  #107 (line in Coconut source)
                    name = _coconut_match_set_name_name  #107 (line in Coconut source)
                    before = _coconut_match_set_name_before  #107 (line in Coconut source)
                    predicates = _coconut_match_set_name_predicates  #107 (line in Coconut source)

                    return SelectNamed(  #107 (line in Coconut source)
                        name, (*before, *predicates))  #108 (line in Coconut source)

            if not _coconut_match_check_0:  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("predicates" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #110 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("predicates")  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, SelectAny):  #110 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is SelectAny and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, SelectAny, 'SelectAny', 1)  #110 (line in Coconut source)
                        _coconut_match_set_name_predicates = _coconut_match_temp_4  #110 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #110 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_5[0]  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_0 = True  #110 (line in Coconut source)
                if _coconut_match_check_0:  #110 (line in Coconut source)
                    before = _coconut_match_set_name_before  #110 (line in Coconut source)
                    predicates = _coconut_match_set_name_predicates  #110 (line in Coconut source)

                    return SelectAny((*before, *predicates))  #110 (line in Coconut source)

            if not _coconut_match_check_0:  #111 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
                if _coconut_match_args_len == 2:  #111 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, SelectText):  #111 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is SelectText and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, SelectText, 'SelectText', 0)  #111 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #111 (line in Coconut source)
                            if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                _coconut_match_check_0 = True  #111 (line in Coconut source)
                if _coconut_match_check_0:  #111 (line in Coconut source)

                    return _coconut_tail_call_of(error)("Scalpel: text doesn't have attributes")  #111 (line in Coconut source)


            if _coconut_match_check_0 is False:  #104 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def constrained', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




    if TYPE_CHECKING:  #113 (line in Coconut source)
        def matches(self: SelectNode, tag: Tag[str]) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #113 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #115 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, TagText, 'TagText', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #120 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, TagText, 'TagText', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
            if _coconut.isinstance(self, SelectNamed) and _coconut.isinstance(tag,  #116 (line in Coconut source)
                TagOpen) and _coconut.bool():  #117 (line in Coconut source)
                _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[0]  #117 (line in Coconut source)
                name = self.name  #116 (line in Coconut source)
                _coconut_case_predicates_0 = self.predicates  #117 (line in Coconut source)
                _coconut_case_attributes_0 = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[1]  #117 (line in Coconut source)
                return all((p.check(_coconut_case_attributes_0) for p in _coconut_case_predicates_0))  #118 (line in Coconut source)
            if _coconut.isinstance(self, SelectAny) and _coconut.isinstance(self.predicates, _coconut.abc.Sequence) and not _coconut.isinstance(self.predicates, (_coconut.str, _coconut.bytes)) and _coconut.len(self.predicates) == 0 and _coconut.isinstance(tag, TagText) and _coconut.bool():  #119 (line in Coconut source)
                return True  #119 (line in Coconut source)
            if _coconut.isinstance(self, SelectAny) and _coconut.isinstance(tag,  #121 (line in Coconut source)
                TagOpen):  #122 (line in Coconut source)
                _coconut_case_predicates_1 = self.predicates  #122 (line in Coconut source)
                _coconut_case_attributes_1 = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[1]  #122 (line in Coconut source)
                return all((p.check(_coconut_case_attributes_1) for p in _coconut_case_predicates_1))  #123 (line in Coconut source)
            if _coconut.isinstance(self, SelectText) and _coconut.isinstance(tag, TagText):  #124 (line in Coconut source)
                return True  #124 (line in Coconut source)
            return False  #125 (line in Coconut source)


    else:  #113 (line in Coconut source)
        @_coconut_match_params('2 self, tag', {"tag": 'Tag[str]', "return": 'bool'}, classdict=_coconut.locals())  #113 (line in Coconut source)
        def matches(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #113 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #113 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #113 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
            if not TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_temp_9 = _coconut_sentinel  #113 (line in Coconut source)
            if not _coconut_match_check_1:  #115 (line in Coconut source)
                if _coconut_match_args_len == 2:  #115 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #115 (line in Coconut source)
                    if (  #115 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_10, SelectNamed)) and (_coconut.isinstance(_coconut_match_temp_11,  #116 (line in Coconut source)
                        TagOpen if TYPE_CHECKING or _coconut_type(TagOpen) is _coconut_type else _coconut_checkable(TagOpen))):  #117 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is SelectNamed and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, SelectNamed, 'SelectNamed', 2)  #115 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_11, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                        if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_8 is not None):  #115 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_12[0]  #115 (line in Coconut source)
                            _coconut_match_set_name_predicates = _coconut_match_temp_12[1]  #115 (line in Coconut source)
                            name = _coconut_match_set_name_name  #115 (line in Coconut source)
                            _coconut_match_set_name_attributes = _coconut_match_temp_8[1]  #115 (line in Coconut source)
                            if _coconut_match_temp_8[0] == name:  #115 (line in Coconut source)
                                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                    _coconut_match_check_1 = True  #115 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #115 (line in Coconut source)
                            _coconut_match_check_1 = None  #115 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_11, TagOpen, 'TagOpen', 2, ())  #115 (line in Coconut source)
                if _coconut_match_check_1:  #115 (line in Coconut source)
                    name = _coconut_match_set_name_name  #115 (line in Coconut source)
                    predicates = _coconut_match_set_name_predicates  #115 (line in Coconut source)
                    attributes = _coconut_match_set_name_attributes  #115 (line in Coconut source)

                    return all((p.check(attributes) for p in predicates))  #118 (line in Coconut source)

            if not _coconut_match_check_1:  #119 (line in Coconut source)
                if not TYPE_CHECKING:  #119 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], SelectAny)) if _coconut_match_args_len == 2 else False  #119 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #119 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #119 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[0]  #119 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_args[1]  #119 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, SelectAny))) and (_coconut.isinstance(_coconut_match_temp_14, TagText if TYPE_CHECKING or _coconut_type(TagText) is _coconut_type else _coconut_checkable(TagText))):  #119 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is SelectAny and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, SelectAny, 'SelectAny', 1)  #119 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_14, TagText, 'TagText', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                            if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_9 is not None):  #119 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_temp_15[0]  #119 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 0):  #119 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                                        _coconut_match_check_1 = True  #119 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #119 (line in Coconut source)
                                _coconut_match_check_1 = None  #119 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_14, TagText, 'TagText', 1, ())  #119 (line in Coconut source)
                    if _coconut_match_check_1:  #119 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #119 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(SelectAny(()), TagText(_))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)

                        return True  #119 (line in Coconut source)

            if not _coconut_match_check_1:  #120 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #120 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #120 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[0]  #120 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[1]  #120 (line in Coconut source)
                        if ((not TYPE_CHECKING or  #120 (line in Coconut source)
                            _coconut.isinstance(_coconut_match_temp_17, SelectAny))) and ((not TYPE_CHECKING and _coconut_match_temp_8 is _coconut_match_temp_18 or _coconut.isinstance(_coconut_match_temp_18,  #121 (line in Coconut source)
                            TagOpen if TYPE_CHECKING or _coconut_type(TagOpen) is _coconut_type else _coconut_checkable(TagOpen)))):  #122 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is SelectAny and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, SelectAny, 'SelectAny', 1)  #120 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, TagOpen, 'TagOpen', 2) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #120 (line in Coconut source)
                            if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #120 (line in Coconut source)
                                _coconut_match_set_name_predicates = _coconut_match_temp_19[0]  #120 (line in Coconut source)
                                _coconut_match_set_name_attributes = _coconut_match_temp_20[1]  #120 (line in Coconut source)
                                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                                    _coconut_match_check_1 = True  #120 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #120 (line in Coconut source)
                                _coconut_match_check_1 = None  #120 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_18, TagOpen, 'TagOpen', 2, ())  #120 (line in Coconut source)
                    if _coconut_match_check_1:  #120 (line in Coconut source)
                        predicates = _coconut_match_set_name_predicates  #120 (line in Coconut source)
                        attributes = _coconut_match_set_name_attributes  #120 (line in Coconut source)

                        return all((p.check(attributes) for p in predicates))  #123 (line in Coconut source)

            if not _coconut_match_check_1:  #124 (line in Coconut source)
                if _coconut_match_args_len == 2:  #124 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #124 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #124 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_21, SelectText)) and ((not TYPE_CHECKING and _coconut_match_temp_9 is _coconut_match_temp_22 or _coconut.isinstance(_coconut_match_temp_22, TagText if TYPE_CHECKING or _coconut_type(TagText) is _coconut_type else _coconut_checkable(TagText)))):  #124 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is SelectText and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, SelectText, 'SelectText', 0)  #124 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, TagText, 'TagText', 1) if TYPE_CHECKING or _coconut_match_temp_9 is not _coconut_match_temp_22 else _coconut_match_temp_22  # type: _coconut_matched_fields  #124 (line in Coconut source)
                        if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None):  #124 (line in Coconut source)
                            if not _coconut_match_kwargs:  #124 (line in Coconut source)
                                _coconut_match_check_1 = True  #124 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #124 (line in Coconut source)
                            _coconut_match_check_1 = None  #124 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_22, TagText, 'TagText', 1, ())  #124 (line in Coconut source)
                if _coconut_match_check_1:  #124 (line in Coconut source)

                    return True  #124 (line in Coconut source)

            if not _coconut_match_check_1:  #125 (line in Coconut source)
                if _coconut_match_args_len == 2:  #125 (line in Coconut source)
                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                        _coconut_match_check_1 = True  #125 (line in Coconut source)
                if _coconut_match_check_1:  #125 (line in Coconut source)

                    return False  #125 (line in Coconut source)



            if not _coconut_match_check_1:  #113 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def matches', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #113 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #95 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SelectNode = _coconut.class_named(_coconut_py_str('SelectNode'))(_coconut_union_SelectNode)  #95 (line in Coconut source)
class SelectNamed(_coconut_union_SelectNode, _coconut.NamedTuple("SelectNamed", [("name", 'str'), ("predicates", '_coconut.typing.Sequence[AttributePredicate]')]), _coconut.union_variant):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('name', 'predicates')  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        name: str  #99 (line in Coconut source)
        predicates: _coconut.typing.Sequence[AttributePredicate]  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, predicates,) = _coconut.data_field_getters(2)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'predicates'))  #99 (line in Coconut source)
class SelectAny(_coconut_union_SelectNode, _coconut.NamedTuple("SelectAny", [("predicates", '_coconut.typing.Sequence[AttributePredicate]')]), _coconut.union_variant):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('predicates',)  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        predicates: _coconut.typing.Sequence[AttributePredicate]  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (predicates,) = _coconut.data_field_getters(1)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('predicates',))  #100 (line in Coconut source)
class SelectText(_coconut_union_SelectNode, _coconut.collections.namedtuple("SelectText", ()), _coconut.union_variant):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ()  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)


if TYPE_CHECKING:  #95 (line in Coconut source)
    SelectNode: _coconut.typing.TypeAlias = SelectNamed | SelectAny | SelectText  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    _coconut_union_SelectNode.__union_variants__ = (SelectNamed, SelectAny, SelectText)  #95 (line in Coconut source)
    _coconut_union_SelectNode.__union__ = _coconut_union_SelectNode  #95 (line in Coconut source)
    SelectNode = _coconut_union_SelectNode  #95 (line in Coconut source)

if TYPE_CHECKING:  #128 (line in Coconut source)
    Step = _coconut.TypeAliasType("Step", '(_coconut.typing.Tuple[SelectNode, _coconut.typing.Optional[int]])')  # type: _coconut.typing.TypeAlias  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    Step = _coconut_type_alias('Step', '(_coconut.typing.Tuple[SelectNode, _coconut.typing.Optional[int]])', _coconut.globals())  #128 (line in Coconut source)



class Selector(_coconut.NamedTuple("Selector", [("steps", '_coconut.typing.Sequence[Step]')])):  #131 (line in Coconut source)
    """
    newtype Selector
    -- what to find, inside of what, …, and how deep each has to be, if it matters
    """  #135 (line in Coconut source)

    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('steps',)  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        steps: _coconut.typing.Sequence[Step]  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (steps,) = _coconut.data_field_getters(1)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)

    def __floordiv__(self, other: _coconut.typing.Union[Selector, str]) -> Selector:  #137 (line in Coconut source)
        return Selector(  #137 (line in Coconut source)
            (*self.steps, *toSelector(other).steps))  #138 (line in Coconut source)


    def __rfloordiv__(self, other: str) -> Selector:  #141 (line in Coconut source)
        return toSelector(other) // self  #141 (line in Coconut source)


    @_coconut_tco  #143 (line in Coconut source)
    def __matmul__(  #143 (line in Coconut source)
        self,  #144 (line in Coconut source)
        predicates: _coconut.typing.Union[AttributePredicate, _coconut.typing.Sequence[AttributePredicate]]  #145 (line in Coconut source)
        ) -> Selector:  #146 (line in Coconut source)
        _coconut_where_more_0 = (  #148 (line in Coconut source)
            (predicates,)  #149 (line in Coconut source)
            if (_coconut.isinstance)(predicates, AttributePredicate)  #150 (line in Coconut source)
            else predicates)  #151 (line in Coconut source)

        return _coconut_tail_call_of(self._with_last)(lambda node, depth: (node.constrained(_coconut_where_more_0), depth))  #147 (line in Coconut source)


    def _with_last(self, func: _coconut.typing.Callable[[SelectNode, _coconut.typing.Optional[int]], Step]) -> Selector:  #154 (line in Coconut source)
        return Selector((*self.steps[:-1], func(*self.steps[-1])))  #155 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('steps',))  #155 (line in Coconut source)

def tagSelector(name: str) -> Selector:  #158 (line in Coconut source)
    """
    tagSelector :: String -> Selector
    -- a tag with this name, of whatever case
    """  #162 (line in Coconut source)
    return Selector(((SelectNamed(name.lower(), ()), None),))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagSelector)  #158 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def toSelector(selector: _coconut.typing.Union[Selector, str]) -> Selector:  #166 (line in Coconut source)
    """
    fromString :: String -> Selector
    """  #169 (line in Coconut source)
    if (_coconut.isinstance)(selector, Selector):  #170 (line in Coconut source)
        return selector  #170 (line in Coconut source)
    return _coconut_tail_call_of(tagSelector)(selector)  #170 (line in Coconut source)


#: anySelector :: Selector
#: -- any tag, or text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSelector)  #166 (line in Coconut source)


anySelector = Selector(((SelectAny(()), None),))  #175 (line in Coconut source)

#: AnyTag :: TagName
#: -- any tag, `@` some predicates
AnyTag = anySelector  #179 (line in Coconut source)

#: textSelector :: Selector
textSelector = Selector(((SelectText(), None),))  #182 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def atDepth(selector: _coconut.typing.Union[Selector, str], depth: int) -> Selector:  #185 (line in Coconut source)
    """
    atDepth :: Selector -> Int -> Selector
    -- only so many tags deep inside of what comes before it, as in
    --  tagSelector("ul") // "li" `atDepth` 1 for its own items
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(toSelector(selector)._with_last)(lambda node, _: (node, depth))  #191 (line in Coconut source)


# Pages:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atDepth)  #185 (line in Coconut source)


class Node(_coconut.NamedTuple("Node", [("start", 'int'), ("end", 'int'), ("inside", 'T.Any'), ("nested", 'bool')])):  #197 (line in Coconut source)
    """
    What starts at a tag and ends at another one (which is the same one for
    text and for tags that aren't closed), by their numbers, with the nodes
    inside of it. If all of those were closed before what they're in was, it's
    nested.
    """  #203 (line in Coconut source)

    __slots__ = ()  #197 (line in Coconut source)
    _coconut_is_data = True  #197 (line in Coconut source)
    __match_args__ = ('start', 'end', 'inside', 'nested')  #197 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #197 (line in Coconut source)
    def __eq__(self, other):  #197 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #197 (line in Coconut source)
    def __hash__(self):  #197 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #197 (line in Coconut source)
    if not TYPE_CHECKING:  #197 (line in Coconut source)
        start: int  #197 (line in Coconut source)
        end: int  #197 (line in Coconut source)
        inside: T.Any  #197 (line in Coconut source)
        nested: bool  #197 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #197 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #197 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #197 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #197 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #197 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end, inside, nested,) = _coconut.data_field_getters(4)  #197 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #197 (line in Coconut source)

    def holds(self, other: Node) -> bool:  #205 (line in Coconut source)
        return (self.start < other.start and other.end < self.end)  #206 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end', 'inside', 'nested'))  #205 (line in Coconut source)

class TagSpec(_coconut.NamedTuple("TagSpec", [("tags", '_coconut.typing.Sequence[Tag[str]]'), ("forest", '_coconut.typing.Sequence[Node]'), ("nested", 'bool'), ("place", 'int'), ("inChroot", 'bool')])):  #210 (line in Coconut source)
    """
    type TagSpec str = (TagVector str, TagForest, SelectContext)
    -- part of a page: all of its tags, and which nodes are in this part.
    --  Also where that was among what a selector found, if one did.
    """  #215 (line in Coconut source)


    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('tags', 'forest', 'nested', 'place', 'inChroot')  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        tags: _coconut.typing.Sequence[Tag[str]]  #210 (line in Coconut source)
        forest: _coconut.typing.Sequence[Node]  #210 (line in Coconut source)
        nested: bool  #210 (line in Coconut source)
        place: int  #210 (line in Coconut source)
        inChroot: bool  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tags, forest, nested, place, inChroot,) = _coconut.data_field_getters(5)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tags', 'forest', 'nested', 'place', 'inChroot'))  #210 (line in Coconut source)

def tagsToSpec(tags: _coconut.typing.Sequence[Tag[str]]) -> TagSpec:  #218 (line in Coconut source)
    """
    tagsToSpec :: StringLike str => [Tag str] -> TagSpec str
    """  #221 (line in Coconut source)
    _coconut_where_forest_0 = tuple(  #223 (line in Coconut source)
        _unlinked(  #224 (line in Coconut source)
            reduce(_coconut_partial(_enclosed, tags, _ends(tags)), reversed(range(len(tags))), ())))  #225 (line in Coconut source)


    return TagSpec(tags, _coconut_where_forest_0, all(_coconut_obj.nested for _coconut_obj in _coconut_where_forest_0), 0, False)  #222 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagsToSpec)  #218 (line in Coconut source)


if TYPE_CHECKING:  #230 (line in Coconut source)
    def _name_of(tag: Tag[str]) -> _coconut.typing.Optional[str]:  #230 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #232 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        if _coconut.isinstance(tag, TagOpen):  #232 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[0]  #232 (line in Coconut source)
            return _coconut_case_name_0  #232 (line in Coconut source)
        if _coconut.isinstance(tag, TagClose):  #233 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(TagClose)(tag))[0]  #233 (line in Coconut source)
            return _coconut_case_name_1  #233 (line in Coconut source)
        return None  #234 (line in Coconut source)


else:  #230 (line in Coconut source)
    @_coconut_match_params('1 tag', {"tag": 'Tag[str]', "return": '_coconut.typing.Optional[str]'})  #230 (line in Coconut source)
    def _name_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #230 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #230 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
        if not _coconut_match_check_2:  #232 (line in Coconut source)
            if _coconut_match_args_len == 1:  #232 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, TagOpen if TYPE_CHECKING or _coconut_type(TagOpen) is _coconut_type else _coconut_checkable(TagOpen)):  #232 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #232 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #232 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_26[0]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_2 = True  #232 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #232 (line in Coconut source)
                        _coconut_match_check_2 = None  #232 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_25, TagOpen, 'TagOpen', 2, ())  #232 (line in Coconut source)
            if _coconut_match_check_2:  #232 (line in Coconut source)
                name = _coconut_match_set_name_name  #232 (line in Coconut source)

                return name  #232 (line in Coconut source)

        if not _coconut_match_check_2:  #233 (line in Coconut source)
            if _coconut_match_args_len == 1:  #233 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, TagClose if TYPE_CHECKING or _coconut_type(TagClose) is _coconut_type else _coconut_checkable(TagClose)):  #233 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #233 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_28[0]  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_2 = True  #233 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #233 (line in Coconut source)
                        _coconut_match_check_2 = None  #233 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_27, TagClose, 'TagClose', 1, ())  #233 (line in Coconut source)
            if _coconut_match_check_2:  #233 (line in Coconut source)
                name = _coconut_match_set_name_name  #233 (line in Coconut source)

                return name  #233 (line in Coconut source)

        if not _coconut_match_check_2:  #234 (line in Coconut source)
            if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                if not _coconut_match_kwargs:  #234 (line in Coconut source)
                    _coconut_match_check_2 = True  #234 (line in Coconut source)
            if _coconut_match_check_2:  #234 (line in Coconut source)

                return None  #234 (line in Coconut source)



        if not _coconut_match_check_2:  #230 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _name_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #230 (line in Coconut source)




def _ends(tags: _coconut.typing.Sequence[Tag[str]]) -> T.Mapping[int, int]:  #237 (line in Coconut source)
    """Where each tag that's closed is closed."""  #238 (line in Coconut source)
    if TYPE_CHECKING:  #244 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((i, opens)) for [i, _coconut_wildcard, opens] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #247 (line in Coconut source)
    else:  #244 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #244 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #244 (line in Coconut source)
                _coconut_match_set_name_opens = _coconut.unmatched  #244 (line in Coconut source)
                i = _coconut.unmatched  #247 (line in Coconut source)
                opens = _coconut.unmatched  #247 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #244 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, _, opens))', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_args[0]  #244 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) == 3)):  #244 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, _, opens))', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_29[0]  #244 (line in Coconut source)
            _coconut_match_set_name_opens = _coconut_match_temp_29[2]  #244 (line in Coconut source)
            if _coconut_match_kwargs:  #244 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, _, opens))', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)
            i = _coconut_match_set_name_i  #244 (line in Coconut source)
            opens = _coconut_match_set_name_opens  #244 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #244 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, _, opens))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #244 (line in Coconut source)
            return (i, opens)  #247 (line in Coconut source)

    _coconut_where_by_name_0 = (  #244 (line in Coconut source)
        (_coconut_lambda_partial(collectby, _coconut.operator.itemgetter((1)), value_func=(((lambda _coconut_lambda_arg_0: ([((i, opens)) for [i, _coconut_wildcard, opens] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))))(  #247 (line in Coconut source)
        (filter)(_coconut_base_compose(_coconut.operator.itemgetter((1)), ((_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ())), 0, False)),  #246 (line in Coconut source)
        [(i, _name_of(tag), (isinstance)(tag, TagOpen)) for i, tag in enumerate(tags)])))  #245 (line in Coconut source)


    return {  #239 (line in Coconut source)
        start: end  #240 (line in Coconut source)
        for closes in _coconut_where_by_name_0.values()  #241 (line in Coconut source)
        for _, (start, end) in _coconut_iter_getitem(scan(_closing, closes, ((), (0, 0))), _coconut.slice(1, None))}  #242 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ends)  #237 (line in Coconut source)


if TYPE_CHECKING:  #251 (line in Coconut source)
    def _closing(state: (_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[int, int])]), tag: (_coconut.typing.Tuple[int, bool])) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[int, int])]):  #251 (line in Coconut source)
        """The tags of one name that are open, and the start and end of one that just closed."""  #251 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #251 (line in Coconut source)
            if _coconut.isinstance(state, _coconut.tuple) and _coconut.len(state) == 2:  #251 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = state[0]  #251 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #251 (line in Coconut source)
                    if _coconut.isinstance(tag, _coconut.tuple) and _coconut.len(tag) == 2:  #251 (line in Coconut source)
                        pass  #251 (line in Coconut source)
                    else:  #251 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(tag, tag if not _coconut.isinstance(tag, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #251 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 0:  #251 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #251 (line in Coconut source)
                    if _coconut.isinstance(tag, _coconut.tuple) and _coconut.len(tag) == 2:  #251 (line in Coconut source)
                        pass  #251 (line in Coconut source)
                    else:  #251 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(tag, tag if not _coconut.isinstance(tag, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #251 (line in Coconut source)
                else:  #251 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #251 (line in Coconut source)
            else:  #251 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(state, state if not _coconut.isinstance(state, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #251 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #254 (line in Coconut source)
        _coconut_case_item_1 = state  #254 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((tag,)))  #254 (line in Coconut source)
        _coconut_case_item_2 = tag  #254 (line in Coconut source)
        if _coconut.bool():  #254 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #254 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #254 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #254 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #254 (line in Coconut source)
            _coconut_case_opened_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #254 (line in Coconut source)
            _coconut_case_i_0 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #254 (line in Coconut source)
            opens = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #254 (line in Coconut source)
            if opens:  #254 (line in Coconut source)
                return ((_coconut_case_i_0, _coconut_case_opened_0), (_coconut_case_i_0, _coconut_case_i_0))  #254 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #255 (line in Coconut source)
        _coconut_case_item_3 = state  #255 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((tag,)))  #255 (line in Coconut source)
        _coconut_case_item_4 = tag  #255 (line in Coconut source)
        if _coconut.bool():  #255 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #255 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #255 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #255 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #255 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #255 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #255 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #255 (line in Coconut source)
            start = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #255 (line in Coconut source)
            _coconut_case_opened_1 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #255 (line in Coconut source)
            _coconut_case_i_1 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #255 (line in Coconut source)
            return (_coconut_case_opened_1, (start, _coconut_case_i_1))  #255 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #256 (line in Coconut source)
        _coconut_case_item_6 = state  #256 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((tag,)))  #256 (line in Coconut source)
        _coconut_case_item_7 = tag  #256 (line in Coconut source)
        if _coconut.bool():  #256 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #256 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #256 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #256 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #256 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 0  #256 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #256 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #256 (line in Coconut source)
            _coconut_case_i_2 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #256 (line in Coconut source)
            return ((), (_coconut_case_i_2, _coconut_case_i_2))  #256 (line in Coconut source)


        # The nodes from a tag on are a linked list. The tag before takes those that
        #  start inside of it, and leaves those that end outside of it after itself
        #  (where Haskell would then find what's in them, but not in it, twice).


        raise _coconut.NotImplementedError  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    @_coconut_match_params('2 state, tag', {"state": '(_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[int, int])])', "tag": '(_coconut.typing.Tuple[int, bool])', "return": '(_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[int, int])])'})  #251 (line in Coconut source)
    def _closing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)
        """The tags of one name that are open, and the start and end of one that just closed."""  #251 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #251 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
        if not _coconut_match_check_3:  #254 (line in Coconut source)
            if not TYPE_CHECKING:  #254 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #254 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_case_fact_1 == 2 else -1  #254 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #254 (line in Coconut source)
                if _coconut_match_args_len == 2:  #254 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #254 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1]  #254 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_30, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_30) == 2) and ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 2):  #254 (line in Coconut source)
                        _coconut_match_set_name_opened = _coconut_match_temp_30[0]  #254 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_31[0]  #254 (line in Coconut source)
                        _coconut_match_set_name_opens = _coconut_match_temp_31[1]  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_3 = True  #254 (line in Coconut source)
                if _coconut_match_check_3:  #254 (line in Coconut source)
                    opened = _coconut_match_set_name_opened  #254 (line in Coconut source)
                    i = _coconut_match_set_name_i  #254 (line in Coconut source)
                    opens = _coconut_match_set_name_opens  #254 (line in Coconut source)
                    if opens:  #254 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #254 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((opened, _), (i, opens) if opens)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #254 (line in Coconut source)

                        return ((i, opened), (i, i))  #254 (line in Coconut source)
                    else:  #254 (line in Coconut source)
                        _coconut_match_check_3 = False  #254 (line in Coconut source)
                        if not TYPE_CHECKING:  #254 (line in Coconut source)
                            _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #254 (line in Coconut source)
                            _coconut_case_fact_2 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_case_fact_1 == 2 else -1  #254 (line in Coconut source)

        if not _coconut_match_check_3:  #255 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #255 (line in Coconut source)
                if _coconut_match_args_len == 2:  #255 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #255 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #255 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) == 2) and ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) == 2):  #255 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_32[0]  #255 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_33[0]  #255 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 2):  #255 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_34[0]  #255 (line in Coconut source)
                            _coconut_match_set_name_opened = _coconut_match_temp_34[1]  #255 (line in Coconut source)
                            if not _coconut_match_kwargs:  #255 (line in Coconut source)
                                _coconut_match_check_3 = True  #255 (line in Coconut source)
                if _coconut_match_check_3:  #255 (line in Coconut source)
                    start = _coconut_match_set_name_start  #255 (line in Coconut source)
                    opened = _coconut_match_set_name_opened  #255 (line in Coconut source)
                    i = _coconut_match_set_name_i  #255 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #255 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(((start, opened), _), (i, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #255 (line in Coconut source)

                    return (opened, (start, i))  #255 (line in Coconut source)

        if not _coconut_match_check_3:  #256 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #256 (line in Coconut source)
                if _coconut_match_args_len == 2:  #256 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #256 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1]  #256 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_35) == 2) and ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 2):  #256 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_35[0]  #256 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_36[0]  #256 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_37, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_37) == 0):  #256 (line in Coconut source)
                            if not _coconut_match_kwargs:  #256 (line in Coconut source)
                                _coconut_match_check_3 = True  #256 (line in Coconut source)
                if _coconut_match_check_3:  #256 (line in Coconut source)
                    i = _coconut_match_set_name_i  #256 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #256 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(((), _), (i, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #256 (line in Coconut source)

                    return ((), (i, i))  #256 (line in Coconut source)








        if _coconut_match_check_3 is False:  #251 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _closing', _coconut_match_args, _coconut_match_kwargs)  #251 (line in Coconut source)




def _enclosed(  #264 (line in Coconut source)
    tags: _coconut.typing.Sequence[Tag[str]],  #265 (line in Coconut source)
    ends: T.Mapping[int, int],  #266 (line in Coconut source)
    after: T.Any,  #267 (line in Coconut source)
    i: int  #268 (line in Coconut source)
    ) -> T.Any:  #269 (line in Coconut source)
    if not (isinstance)(tags[i], (TagOpen, TagText)):  #270 (line in Coconut source)
        return after  #271 (line in Coconut source)
    end = ends.get(i, i)  #272 (line in Coconut source)
    inside, rest = _starting_before(end, after, ())  #273 (line in Coconut source)
    kept = [node for node in inside if node.end <= end]  #274 (line in Coconut source)
    moved = [node for node in inside if node.end > end]  #275 (line in Coconut source)
    return (  #276 (line in Coconut source)
        Node(i, end, tuple(kept), not moved and all(_coconut_obj.nested for _coconut_obj in inside)),  #277 (line in Coconut source)
        reduce(lambda others, node: (node, others), reversed(moved), rest))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enclosed)  #264 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def _starting_before(end: int, nodes: T.Any, found: T.Any) -> (_coconut.typing.Tuple[T.List[Node], T.Any]):  #282 (line in Coconut source)
    while True:  #282 (line in Coconut source)
        if nodes and nodes[0].start < end:  #283 (line in Coconut source)
            try:  #283 (line in Coconut source)
                _coconut_tre_check_0 = _starting_before is _coconut_recursive_func_0  #283 (line in Coconut source)
            except _coconut.NameError:  #283 (line in Coconut source)
                _coconut_tre_check_0 = False  #283 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #283 (line in Coconut source)
                (end, nodes, found,) = (end, nodes[1], (nodes[0], found),)  #283 (line in Coconut source)
                continue  #283 (line in Coconut source)
            else:  #283 (line in Coconut source)
                return _coconut_tail_call_of(_starting_before)(end, nodes[1], (nodes[0], found))  #283 (line in Coconut source)
        return ([*_unlinked(found),][::-1], nodes)  #284 (line in Coconut source)
        return None  #282 (line in Coconut source)


_coconut_recursive_func_0 = _starting_before  #282 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starting_before)  #282 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def _unlinked(nodes: T.Any) -> _coconut.typing.Iterable[Node]:  #288 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda rest: rest or None, nodes)  #289 (line in Coconut source)


# Finding what a selector matches, by going through a stack of nodes that
#  haven't been looked at, each of which is the ith of its siblings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlinked)  #288 (line in Coconut source)


class Search(_coconut.NamedTuple("Search", [("steps", '_coconut.typing.Sequence[Step]'), ("forest", '_coconut.typing.Sequence[Node]'), ("i", 'int'), ("root", '_coconut.typing.Sequence[Node]'), ("depth", 'int')])):  #296 (line in Coconut source)
    """
    Where to look next, and for what. root is where the first of the steps
    is being looked for, and depth is how many nodes of it this is in.
    """  #300 (line in Coconut source)


    __slots__ = ()  #296 (line in Coconut source)
    _coconut_is_data = True  #296 (line in Coconut source)
    __match_args__ = ('steps', 'forest', 'i', 'root', 'depth')  #296 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #296 (line in Coconut source)
    def __eq__(self, other):  #296 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #296 (line in Coconut source)
    def __hash__(self):  #296 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #296 (line in Coconut source)
    if not TYPE_CHECKING:  #296 (line in Coconut source)
        steps: _coconut.typing.Sequence[Step]  #296 (line in Coconut source)
        forest: _coconut.typing.Sequence[Node]  #296 (line in Coconut source)
        i: int  #296 (line in Coconut source)
        root: _coconut.typing.Sequence[Node]  #296 (line in Coconut source)
        depth: int  #296 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #296 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #296 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #296 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #296 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #296 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (steps, forest, i, root, depth,) = _coconut.data_field_getters(5)  #296 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #296 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('steps', 'forest', 'i', 'root', 'depth'))  #296 (line in Coconut source)

def select(selector: _coconut.typing.Union[Selector, str], spec: TagSpec) -> T.List[TagSpec]:  #303 (line in Coconut source)
    """
    select :: StringLike str => Selector -> TagSpec str -> [TagSpec str]
    -- each part that a selector matches, from the start, including those
    --  that are inside of each other
    """  #308 (line in Coconut source)
    _coconut_where_start_0 = (Search(toSelector(selector).steps, spec.forest, 0, spec.forest, 0), ())  #313 (line in Coconut source)


    return [  #309 (line in Coconut source)
        TagSpec(spec.tags, (node,), spec.nested, i, True)  #310 (line in Coconut source)
        for i, node in enumerate(flatten(unfold(_coconut_partial(_searched, spec), _coconut_where_start_0)))]  #311 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(select)  #303 (line in Coconut source)


def _searched(spec: TagSpec, searches: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Sequence[Node], T.Any])]:  #316 (line in Coconut source)
    """What's found at the first place to look, and where to go on."""  #317 (line in Coconut source)
    if not searches:  #318 (line in Coconut source)
        return None  #319 (line in Coconut source)
    here, others = searches  #320 (line in Coconut source)
    if here.i == len(here.forest):  #321 (line in Coconut source)
        return ((), others)  #322 (line in Coconut source)
    node = here.forest[here.i]  #323 (line in Coconut source)
    (wanted, limit), *later = here.steps  #324 (line in Coconut source)
    beyond = (here._replace(i=here.i + 1), others)  #325 (line in Coconut source)
    depth = (  #326 (line in Coconut source)
        0 if limit is None else here.depth if spec.nested else _depth(node, here.root))  #327 (line in Coconut source)
    if limit is not None and depth > limit:  #329 (line in Coconut source)
        return ((), beyond)  #330 (line in Coconut source)
    inside = (Search(here.steps, node.inside, 0, here.root, here.depth + 1), beyond)  #331 (line in Coconut source)
    if (limit is not None and depth < limit) or not wanted.matches(  #332 (line in Coconut source)
        spec.tags[node.start]):  #333 (line in Coconut source)
        return ((), inside)  #335 (line in Coconut source)
    if not later:  #336 (line in Coconut source)
        return ((node,), inside)  #337 (line in Coconut source)
    beside = () if spec.nested else tuple(_overlapping(node, here.forest[here.i + 1:]))  #338 (line in Coconut source)
    return ((), (Search(later, (*node.inside, *beside), 0, (node, *beside), 1), beyond))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_searched)  #316 (line in Coconut source)


def _depth(node: Node, forest: _coconut.typing.Sequence[Node]) -> int:  #342 (line in Coconut source)
    """How many of the nodes in a forest another one is in, which may be of different branches."""  #343 (line in Coconut source)
    return sum((1 + _depth(node, other.inside) for other in forest if other.holds(node)))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_depth)  #342 (line in Coconut source)


def _overlapping(node: Node, forest: _coconut.typing.Sequence[Node]) -> _coconut.typing.Iterable[Node]:  #347 (line in Coconut source)
    """The nodes that are in this one, although they're in the forest beside it."""  #348 (line in Coconut source)
    return [node_or_deeper for other in forest for node_or_deeper in (  #349 (line in Coconut source)
        (other,) if node.holds(other)  #350 (line in Coconut source)
        else () if node.end < other.start or other.end < node.start  #351 (line in Coconut source)
        else _overlapping(node, other.inside))]  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_overlapping)  #347 (line in Coconut source)


__all__ = [  #356 (line in Coconut source)
    "AttributePredicate",  #357 (line in Coconut source)
    "AnyAttribute",  #358 (line in Coconut source)
    "hasClass",  #359 (line in Coconut source)
    "notP",  #360 (line in Coconut source)
    "match",  #361 (line in Coconut source)
    "SelectNode",  #362 (line in Coconut source)
    "Selector",  #363 (line in Coconut source)
    "tagSelector",  #364 (line in Coconut source)
    "toSelector",  #365 (line in Coconut source)
    "anySelector",  #366 (line in Coconut source)
    "AnyTag",  #367 (line in Coconut source)
    "textSelector",  #368 (line in Coconut source)
    "atDepth",  #369 (line in Coconut source)
    "Node",  #370 (line in Coconut source)
    "TagSpec",  #371 (line in Coconut source)
    "tagsToSpec",  #372 (line in Coconut source)
    "Search",  #373 (line in Coconut source)
    "select", "_coconut_op_U40_U3d_U3d", "_coconut_op_U40_U3d_U7e",  #374 (line in Coconut source)
    "AttributeName",  #377 (line in Coconut source)
    "Step",  #378 (line in Coconut source)
    "SelectNamed",  #379 (line in Coconut source)
    "SelectAny",  #380 (line in Coconut source)
    "SelectText"]  #381 (line in Coconut source)
