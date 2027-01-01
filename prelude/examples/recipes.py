#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3e1b5393

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/examples/recipes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A book of recipes, as a web application (Web.Scotty) whose pages are made from
templates (Text.Hamlet), and so are their styles (Text.Lucius) and the little
bit of code that runs in them (Text.Julius).

The templates have pages in their links, such as @{Recipe "pancakes" 4}, rather
than addresses: only `address` says what those look like.

    python -m prelude.examples.recipes 3000
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #12 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #12 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #12 (line in Coconut source)
from prelude.Network.Wai import Application  #13 (line in Coconut source)
from prelude.System.Environment import getArgs  #14 (line in Coconut source)
from prelude.Text.Blaze.Html.Renderer.Text import renderHtml  #15 (line in Coconut source)
from prelude.Text.Hamlet import hamlet  #16 (line in Coconut source)
from prelude.Text.Hamlet import HtmlUrl  #16 (line in Coconut source)
from prelude.Text.Julius import julius  #17 (line in Coconut source)
from prelude.Text.Julius import JavascriptUrl  #17 (line in Coconut source)
from prelude.Text.Julius import renderJavascriptUrl  #17 (line in Coconut source)
from prelude.Text.Lucius import colorBlack  #18 (line in Coconut source)
from prelude.Text.Lucius import CssUrl  #18 (line in Coconut source)
from prelude.Text.Lucius import lucius  #18 (line in Coconut source)
from prelude.Text.Lucius import luciusMixin  #18 (line in Coconut source)
from prelude.Text.Lucius import Mixin  #18 (line in Coconut source)
from prelude.Text.Lucius import renderCssUrl  #18 (line in Coconut source)
import prelude.Web.Scotty as S  #26 (line in Coconut source)


# The recipes:


class Ingredient(_coconut.NamedTuple("Ingredient", [("amount", 'float'), ("unit", 'str'), ("what", 'str')])):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('amount', 'unit', 'what')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        amount: float  #32 (line in Coconut source)
        unit: str  #32 (line in Coconut source)
        what: str  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount, unit, what,) = _coconut.data_field_getters(3)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount', 'unit', 'what'))  #32 (line in Coconut source)
class Dish(_coconut.NamedTuple("Dish", [("key", 'str'), ("name", 'str'), ("serves", 'int'), ("ingredients", '_coconut.typing.Sequence[Ingredient]'), ("steps", '_coconut.typing.Sequence[str]')])):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('key', 'name', 'serves', 'ingredients', 'steps')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        key: str  #33 (line in Coconut source)
        name: str  #33 (line in Coconut source)
        serves: int  #33 (line in Coconut source)
        ingredients: _coconut.typing.Sequence[Ingredient]  #33 (line in Coconut source)
        steps: _coconut.typing.Sequence[str]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, name, serves, ingredients, steps,) = _coconut.data_field_getters(5)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'name', 'serves', 'ingredients', 'steps'))  #33 (line in Coconut source)


DISHES: _coconut.typing.Sequence[Dish] = [  #36 (line in Coconut source)
    Dish(  #37 (line in Coconut source)
        "pancakes",  #38 (line in Coconut source)
        "Pancakes",  #39 (line in Coconut source)
        2, [  #40 (line in Coconut source)
            Ingredient(150, "g", "flour"),  #42 (line in Coconut source)
            Ingredient(250, "ml", "milk"),  #43 (line in Coconut source)
            Ingredient(1, "", "egg")], [  #44 (line in Coconut source)
            "Whisk everything until there are no lumps (or < 3).",  #47 (line in Coconut source)
            "Fry a ladleful at a time until both sides are golden."]),  #48 (line in Coconut source)
    Dish(  #51 (line in Coconut source)
        "soup",  #52 (line in Coconut source)
        "Tomato soup",  #53 (line in Coconut source)
        4,  #54 (line in Coconut source)
        [Ingredient(1, "kg", "tomatoes"), Ingredient(0.5, "l", "stock")],  #55 (line in Coconut source)
        ["Roast the tomatoes.", "Blend them with the stock."])]  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def scaled(people: int, dish: Dish) -> Dish:  #61 (line in Coconut source)
    """A dish for another number of people."""  #62 (line in Coconut source)
    return _coconut_tail_call_of(dish._replace)(  #63 (line in Coconut source)
        serves=people,  #64 (line in Coconut source)
        ingredients=[  #65 (line in Coconut source)
            x._replace(amount=x.amount * people / dish.serves) for x in dish.ingredients])  #66 (line in Coconut source)


# The pages there are:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaled)  #61 (line in Coconut source)


class _coconut_union_Page(_coconut.union_base):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Home], _coconut.typing.Type[Recipe], _coconut.typing.Type[Style], _coconut.typing.Type[Script]], ...]]'  #74 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Page]]'  #74 (line in Coconut source)
    else:  #74 (line in Coconut source)
        _coconut_union_variants = ('Home', 'Recipe', 'Style', 'Script')  #74 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Page = _coconut.class_named(_coconut_py_str('Page'))(_coconut_union_Page)  #74 (line in Coconut source)
class Home(_coconut_union_Page, _coconut.collections.namedtuple("Home", ()), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ()  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

class Recipe(_coconut_union_Page, _coconut.NamedTuple("Recipe", [("key", 'str'), ("people", 'int')]), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('key', 'people')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        key: str  #76 (line in Coconut source)
        people: int  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, people,) = _coconut.data_field_getters(2)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'people'))  #76 (line in Coconut source)
class Style(_coconut_union_Page, _coconut.collections.namedtuple("Style", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

class Script(_coconut_union_Page, _coconut.collections.namedtuple("Script", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)



if TYPE_CHECKING:  #74 (line in Coconut source)
    Page: _coconut.typing.TypeAlias = Home | Recipe | Style | Script  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    _coconut_union_Page.__union_variants__ = (Home, Recipe, Style, Script)  #74 (line in Coconut source)
    _coconut_union_Page.__union__ = _coconut_union_Page  #74 (line in Coconut source)
    Page = _coconut_union_Page  #74 (line in Coconut source)

if TYPE_CHECKING:  #81 (line in Coconut source)
    def address(page: Page, query: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> str:  #81 (line in Coconut source)
        """Where a page is."""  #81 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #81 (line in Coconut source)
            if _coconut.isinstance(page, Home) or _coconut.isinstance(page, Recipe) or _coconut.isinstance(page, Style) or _coconut.isinstance(page, Script):  #81 (line in Coconut source)
                pass  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                _coconut.match_must_be_total(page)  #81 (line in Coconut source)
        if _coconut.isinstance(page, Home):  #84 (line in Coconut source)
            return "/"  #84 (line in Coconut source)
        if _coconut.isinstance(page, Recipe):  #85 (line in Coconut source)
            key = page.key  #85 (line in Coconut source)
            people = page.people  #85 (line in Coconut source)
            return f"/recipe/{key}/{people}"  #85 (line in Coconut source)
        if _coconut.isinstance(page, Style):  #86 (line in Coconut source)
            return "/style.css"  #86 (line in Coconut source)
        if _coconut.isinstance(page, Script):  #87 (line in Coconut source)
            return "/script.js"  #87 (line in Coconut source)


        # What's in them:


        raise _coconut.NotImplementedError  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    @_coconut_match_params('2 page, query', {"page": 'Page', "query": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]', "return": 'str'})  #81 (line in Coconut source)
    def address(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """Where a page is."""  #81 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 2:  #84 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Home if TYPE_CHECKING or _coconut_type(Home) is _coconut_type else _coconut_checkable(Home)):  #84 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Home, 'Home', 0)  #84 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)

                return "/"  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 2:  #85 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Recipe if TYPE_CHECKING or _coconut_type(Recipe) is _coconut_type else _coconut_checkable(Recipe)):  #85 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Recipe, 'Recipe', 2)  #85 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #85 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_3[0]  #85 (line in Coconut source)
                        _coconut_match_set_name_people = _coconut_match_temp_3[1]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                key = _coconut_match_set_name_key  #85 (line in Coconut source)
                people = _coconut_match_set_name_people  #85 (line in Coconut source)

                return f"/recipe/{key}/{people}"  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 2:  #86 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Style if TYPE_CHECKING or _coconut_type(Style) is _coconut_type else _coconut_checkable(Style)):  #86 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Style, 'Style', 0)  #86 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)

                return "/style.css"  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 2:  #87 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Script if TYPE_CHECKING or _coconut_type(Script) is _coconut_type else _coconut_checkable(Script)):  #87 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, Script, 'Script', 0)  #87 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)

                return "/script.js"  #87 (line in Coconut source)






        if _coconut_match_check_0 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def address', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




@_coconut_tco  #93 (line in Coconut source)
def layout(title: str, content: HtmlUrl[Page]) -> HtmlUrl[Page]:  #93 (line in Coconut source)
    return _coconut_tail_call_of(hamlet)(  #93 (line in Coconut source)
        """
$doctype 5
<html lang=en>
    <head>
        <title>#{title}
        <link rel=stylesheet href=@{Style}>
    <body>
        <nav>
            <a href=@{Home}>All recipes
        <h1>#{title}
        ^{content}
""",  #105 (line in Coconut source)
        globals(),  #106 (line in Coconut source)
        title=title,  #107 (line in Coconut source)
        content=content)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layout)  #93 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def home(dishes: _coconut.typing.Sequence[Dish]) -> HtmlUrl[Page]:  #112 (line in Coconut source)
    return _coconut_tail_call_of(hamlet)(  #112 (line in Coconut source)
        """
$component layout "Recipes"
    $if null dishes
        <p>There are none yet.
    $else
        <ul>
            $forall Dish key name serves _ _ <- dishes
                <li>
                    <a href=@{Recipe key serves}>#{name}
""",  #122 (line in Coconut source)
        globals(),  #123 (line in Coconut source)
        dishes=dishes)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(home)  #112 (line in Coconut source)


def shown(amount: float) -> str:  #128 (line in Coconut source)
    return f"{amount:g}"  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #128 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def recipe(dish: Dish) -> HtmlUrl[Page]:  #131 (line in Coconut source)
    return _coconut_tail_call_of(hamlet)(  #131 (line in Coconut source)
        """
$component layout (name dish)
    <p>
        For #{show (serves dish)}:
        $forall people <- [2, 4, 6]
            <a :people == serves dish:.chosen href=@{Recipe (key dish) people}>#{people}
    <table>
        $forall Ingredient amount unit what <- ingredients dish
            <tr>
                <td .amount>#{shown amount} #{unit}
                <td>#{what}
    <ol>
        $forall step <- steps dish
            <li>#{step}
    <script src=@{Script}>
""",  #147 (line in Coconut source)
        globals(),  #148 (line in Coconut source)
        dish=dish)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recipe)  #131 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def rounded(size: str) -> Mixin:  #153 (line in Coconut source)
    return _coconut_tail_call_of(luciusMixin)(  #153 (line in Coconut source)
        """
    border: 1px solid #{colorBlack};
    border-radius: #{size};
    &:hover { background: #eee; }
""",  #158 (line in Coconut source)
        size=size,  #159 (line in Coconut source)
        colorBlack=colorBlack)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rounded)  #153 (line in Coconut source)


style: CssUrl[Page] = lucius(  #164 (line in Coconut source)
    """
@wide: 40em;
body { font-family: sans-serif; max-width: #{wide}; margin: auto; }
nav, p {
    a {
        padding: 0 0.5em;
        ^{rounded "4px"}
        &.chosen { font-weight: bold; }
    }
}
table .amount { text-align: right; }
li.done { text-decoration: line-through; }
""",  #177 (line in Coconut source)
    rounded=rounded)  #178 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)


script: JavascriptUrl[Page] = julius(  #182 (line in Coconut source)
    """
document.querySelectorAll(#{"ol li"}).forEach(step =>
    step.addEventListener("click", () => step.classList.toggle(#{done})));
""",  #186 (line in Coconut source)
    done="done")  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)


# The application:


@do  #194 (line in Coconut source)
@_coconut_lazy_annotated  #195 (line in Coconut source)
async def one_recipe() -> S.ActionM[Unit]:  #195 (line in Coconut source)
    key = await S.captureParam("key")  #196 (line in Coconut source)
    people = await S.captureParam("people", int)  #197 (line in Coconut source)
    _coconut_case_match_to_0 = [dish for dish in DISHES if dish.key == key]  #198 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #199 (line in Coconut source)
    if TYPE_CHECKING:  #199 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #199 (line in Coconut source)
        _coconut_match_set_name_dish = _coconut.unmatched  #199 (line in Coconut source)
        dish = _coconut.unmatched  #199 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #199 (line in Coconut source)
        _coconut_match_set_name_dish = _coconut_case_match_to_0[0]  #199 (line in Coconut source)
        _coconut_case_match_check_0 = True  #199 (line in Coconut source)
    if _coconut_case_match_check_0:  #199 (line in Coconut source)
        dish = _coconut_match_set_name_dish  #199 (line in Coconut source)
    if _coconut_case_match_check_0 and not (0 < people):  #199 (line in Coconut source)
        _coconut_case_match_check_0 = False  #199 (line in Coconut source)

    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #199 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [dish]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #199 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #199 (line in Coconut source)
        if TYPE_CHECKING:  #199 (line in Coconut source)
            assert 0 < people  #199 (line in Coconut source)
        return S.html(renderHtml(recipe(scaled(people, dish))(address)))  #200 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #201 (line in Coconut source)
        return S.next_  #202 (line in Coconut source)



@_coconut_tco  #205 (line in Coconut source)
def sent(kind: str, body: str) -> S.ActionM[Unit]:  #205 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(S.setHeader("Content-Type", kind + "; charset=utf-8"), S.raw(body.encode()))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sent)  #205 (line in Coconut source)


@do  #209 (line in Coconut source)
@_coconut_lazy_annotated  #210 (line in Coconut source)
async def routes() -> S.ScottyM[Unit]:  #210 (line in Coconut source)
    await S.get("/", S.html(renderHtml(home(DISHES)(address))))  #211 (line in Coconut source)
    await S.get("/recipe/:key/:people", one_recipe())  #212 (line in Coconut source)
    await S.get("/style.css", sent("text/css", renderCssUrl(address, style)))  #213 (line in Coconut source)
    return S.get(  #214 (line in Coconut source)
        "/script.js", sent("text/javascript", renderJavascriptUrl(address, script)))  #215 (line in Coconut source)



@_coconut_tco  #219 (line in Coconut source)
def application() -> IO[Application]:  #219 (line in Coconut source)
    return _coconut_tail_call_of(S.scottyApp)(routes())  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(application)  #219 (line in Coconut source)


@do  #222 (line in Coconut source)
@_coconut_lazy_annotated  #223 (line in Coconut source)
async def main() -> IO[Unit]:  #223 (line in Coconut source)
    args = await getArgs  #224 (line in Coconut source)
    _coconut_case_match_to_1 = args  #225 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #226 (line in Coconut source)
    if TYPE_CHECKING:  #226 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #226 (line in Coconut source)
        _coconut_match_set_name_port = _coconut.unmatched  #226 (line in Coconut source)
        port = _coconut.unmatched  #226 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #226 (line in Coconut source)
        _coconut_match_set_name_port = _coconut_case_match_to_1[0]  #226 (line in Coconut source)
        _coconut_case_match_check_1 = True  #226 (line in Coconut source)
    if _coconut_case_match_check_1:  #226 (line in Coconut source)
        port = _coconut_match_set_name_port  #226 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #226 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [port]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #226 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #226 (line in Coconut source)
        return S.scotty(int(port), routes())  #227 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #228 (line in Coconut source)
        return putStrLn("Usage: recipes PORT")  #229 (line in Coconut source)



if __name__ == "__main__":  #232 (line in Coconut source)
    unIO(main())  #233 (line in Coconut source)
