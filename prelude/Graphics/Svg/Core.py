#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3d82acae

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Graphics/Svg/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Svg.Core (the svg-builder package): what elements are, and how to
turn them into text.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.builder import Rope  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #11 (line in Coconut source)
from prelude.Graphics.Svg.Path import toText  #12 (line in Coconut source)


class Attribute(_coconut.NamedTuple("Attribute", [("name", 'str'), ("value", 'str')])):  #15 (line in Coconut source)
    """
    data Attribute = Attribute !Text !Text
    """  #18 (line in Coconut source)


    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('name', 'value')  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        name: str  #15 (line in Coconut source)
        value: str  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #15 (line in Coconut source)

class _Node(_coconut.NamedTuple("_Node", [("name", 'str'), ("attributes", 'T.Tuple[Attribute, ...]'), ("end", 'str'), ("children", '_coconut.typing.Union[Element, None]')])):  #21 (line in Coconut source)
    """An element: end is what its first tag ends with."""  #27 (line in Coconut source)

    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('name', 'attributes', 'end', 'children')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        name: str  #21 (line in Coconut source)
        attributes: T.Tuple[Attribute, ...]  #21 (line in Coconut source)
        end: str  #21 (line in Coconut source)
        children: _coconut.typing.Union[Element, None]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attributes, end, children,) = _coconut.data_field_getters(4)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

    def _opening(self) -> str:  #29 (line in Coconut source)
        """Attributes that are given more than once are joined."""  #30 (line in Coconut source)
        return "".join((  #31 (line in Coconut source)
            "<",  #32 (line in Coconut source)
            self.name, *(  #33 (line in Coconut source)
                f' {name}="{_escaped("".join(values))}"' if any(values) else f" {name}"  #35 (line in Coconut source)
                for name,  #36 (line in Coconut source)
                values in collectby(((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name")), self.attributes, value_func=((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value"))).items()),  #37 (line in Coconut source)
            self.end))  #39 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attributes', 'end', 'children'))  #31 (line in Coconut source)

class Element(Rope):  #43 (line in Coconut source)
    """
    newtype Element = Element (HashMap Text Text -> Builder)
    -- a Monoid; str of it is the SVG
    """  #47 (line in Coconut source)
    _empty = ""  #48 (line in Coconut source)

    def build(self) -> str:  #50 (line in Coconut source)
        return "".join(_collected([self,]))  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __str__(self) -> str:  #52 (line in Coconut source)
        return _coconut_tail_call_of(self.build)()  #52 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #52 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #52 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def _collected(elements: _coconut.typing.Sequence[Element]) -> _coconut.typing.Iterable[str]:  #55 (line in Coconut source)
    """The text of elements, which a stack of what's left keeps from being nested too deep."""  #56 (line in Coconut source)

    if TYPE_CHECKING:  #58 (line in Coconut source)
        def step(todo: T.Any) -> T.Any:  #58 (line in Coconut source)

            if todo is None:  #60 (line in Coconut source)
                return None  #60 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #61 (line in Coconut source)
            if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #61 (line in Coconut source)
                _coconut_case_item_0 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, _Node)  #61 (line in Coconut source)
                node = _coconut_case_item_0  #61 (line in Coconut source)
                rest = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)
                return (node._opening(),  #62 (line in Coconut source)
                    rest if node.children is None else _pushed(  #63 (line in Coconut source)
                        node.children, (f"</{node.name}>", rest)))  #64 (line in Coconut source)
            _coconut_case_todo_0 = _coconut_sentinel  #67 (line in Coconut source)
            return _coconut_case_todo_0  #67 (line in Coconut source)

    else:  #58 (line in Coconut source)
        @_coconut_match_params('0 todo', {"todo": 'T.Any', "return": 'T.Any'}, closure={"T": lambda: T})  #58 (line in Coconut source)
        def step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #58 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
            if not _coconut_match_check_0:  #60 (line in Coconut source)
                if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
                if _coconut_match_check_0:  #60 (line in Coconut source)

                    return None  #60 (line in Coconut source)

            if not _coconut_match_check_0:  #61 (line in Coconut source)
                if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #61 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #61 (line in Coconut source)
                        _coconut_match_set_name_node = _coconut_match_temp_0[0]  #61 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0[0]  #61 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #61 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_1, _Node):  #61 (line in Coconut source)
                            if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                _coconut_match_check_0 = True  #61 (line in Coconut source)
                if _coconut_match_check_0:  #61 (line in Coconut source)
                    node = _coconut_match_set_name_node  #61 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #61 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #61 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((class _Node() as node, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #61 (line in Coconut source)

                    return (node._opening(),  #62 (line in Coconut source)
                        rest if node.children is None else _pushed(  #63 (line in Coconut source)
                            node.children, (f"</{node.name}>", rest)))  #64 (line in Coconut source)

            if not _coconut_match_check_0:  #67 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("todo" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("todo")  #67 (line in Coconut source)
                    _coconut_match_set_name_todo = _coconut_match_temp_2  #67 (line in Coconut source)
                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                        _coconut_match_check_0 = True  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    todo = _coconut_match_set_name_todo  #67 (line in Coconut source)

                    return todo  #67 (line in Coconut source)


            if _coconut_match_check_0 is False:  #58 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def step', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)




    return _coconut_tail_call_of(unfold)(  #69 (line in Coconut source)
        step, reduce(lambda todo, element: _pushed(element, todo), reversed(elements), None))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collected)  #55 (line in Coconut source)


def _pushed(element: Element, todo: T.Any) -> T.Any:  #74 (line in Coconut source)
    return reduce(lambda rest, piece: (piece, rest), reversed(tuple(element.chunks())), todo)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pushed)  #74 (line in Coconut source)


_escapes = str.maketrans(  #78 (line in Coconut source)
    {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"})  #79 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _escaped(text: str) -> str:  #83 (line in Coconut source)
    return _coconut_tail_call_of(text.translate)(_escapes)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped)  #83 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    def toElement(x: _coconut.typing.Union[str, Element]) -> Element:  #86 (line in Coconut source)
        """
    toElement :: ToElement a => a -> Element
    -- text, escaped, or an element as it is
    """  #86 (line in Coconut source)

        if _coconut.isinstance(x, str):  #92 (line in Coconut source)
            _coconut_case_x_0 = x  #92 (line in Coconut source)
            return Element(_escaped(_coconut_case_x_0))  #92 (line in Coconut source)
        return x  #93 (line in Coconut source)


else:  #86 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[str, Element]', "return": 'Element'})  #86 (line in Coconut source)
    def toElement(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        """
    toElement :: ToElement a => a -> Element
    -- text, escaped, or an element as it is
    """  #86 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #86 (line in Coconut source)
        if not _coconut_match_check_1:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #92 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, str):  #92 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                x = _coconut_match_set_name_x  #92 (line in Coconut source)

                return Element(_escaped(x))  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #93 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                x = _coconut_match_set_name_x  #93 (line in Coconut source)

                return x  #93 (line in Coconut source)



        if _coconut_match_check_1 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toElement', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




def makeAttribute(name: str, value: _coconut.typing.Union[str, float]) -> Attribute:  #96 (line in Coconut source)
    """
    makeAttribute :: Text -> Text -> Attribute
    """  #99 (line in Coconut source)
    return Attribute(  #100 (line in Coconut source)
        name,  #101 (line in Coconut source)
        value if (_coconut.isinstance)(value, str) else str(  #102 (line in Coconut source)
            value  #103 (line in Coconut source)
        ) if (_coconut.isinstance)(value, int) else toText(value))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAttribute)  #96 (line in Coconut source)


def makeElement(name: str, *inside: _coconut.typing.Union[str, Element]) -> Element:  #108 (line in Coconut source)
    """
    makeElement :: Text -> Element -> Element
    -- with a tag at its end too
    """  #112 (line in Coconut source)
    return Element(  #113 (line in Coconut source)
        _Node(  #114 (line in Coconut source)
            name, (),  #115 (line in Coconut source)
            ">",  #117 (line in Coconut source)
            reduce(lambda x, y: x.__mappend__(y), map(toElement, inside), Element(""))))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeElement)  #108 (line in Coconut source)


def makeElementNoEnd(name: str) -> Element:  #123 (line in Coconut source)
    """
    makeElementNoEnd :: Text -> Element
    -- with only one tag
    """  #127 (line in Coconut source)
    return Element(_Node(name, (), "/>", None))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeElementNoEnd)  #123 (line in Coconut source)


def makeElementDoctype(name: str) -> Element:  #131 (line in Coconut source)
    """
    makeElementDoctype :: Text -> Element
    """  #134 (line in Coconut source)
    return Element(_Node(name, (), ">", None))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeElementDoctype)  #131 (line in Coconut source)


def with_(element: Element, attributes: _coconut.typing.Iterable[Attribute]) -> Element:  #138 (line in Coconut source)
    """
    with :: Element -> [Attribute] -> Element
    -- adds attributes to an element, or to each of several
    """  #142 (line in Coconut source)
    more = tuple(attributes)  #143 (line in Coconut source)
    return reduce(  #144 (line in Coconut source)
        lambda x, y: x.__mappend__(y), (  #145 (line in Coconut source)
            Element(  #147 (line in Coconut source)
                chunk._replace(attributes=more + chunk.attributes)  #148 (line in Coconut source)
                if (_coconut.isinstance)(chunk, _Node)  #149 (line in Coconut source)
                else chunk)  #150 (line in Coconut source)
            for chunk in element.chunks()),  #152 (line in Coconut source)
        Element(""))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #138 (line in Coconut source)


def term(name: str, attributes: _coconut.typing.Iterable[Attribute]=(), *inside: _coconut.typing.Union[str, Element]) -> Element:  #158 (line in Coconut source)
    """
    term :: Term result => Text -> [Attribute] -> result
    -- an element, which has one tag if there's nothing inside
    """  #162 (line in Coconut source)
    return Element(_Node(name, tuple(attributes), ">", reduce(  #163 (line in Coconut source)
        lambda x, y: x.__mappend__(y), map(toElement, inside)  #164 (line in Coconut source)
        )) if inside else _Node(name, tuple(attributes), "/>", None))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(term)  #158 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def renderText(element: Element) -> str:  #168 (line in Coconut source)
    """
    renderText :: Element -> Text
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(element.build)()  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderText)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def renderBS(element: Element) -> bytes:  #175 (line in Coconut source)
    """
    renderBS :: Element -> ByteString
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(element.build().encode)("utf-8")  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBS)  #175 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def renderToFile(path: str, element: Element) -> IO[Unit]:  #182 (line in Coconut source)
    """
    renderToFile :: FilePath -> Element -> IO ()
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, renderBS(element))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderToFile)  #182 (line in Coconut source)


__all__ = [  #189 (line in Coconut source)
    "Attribute",  #190 (line in Coconut source)
    "Element",  #191 (line in Coconut source)
    "toElement",  #192 (line in Coconut source)
    "term",  #193 (line in Coconut source)
    "makeAttribute",  #194 (line in Coconut source)
    "makeElement",  #195 (line in Coconut source)
    "makeElementNoEnd",  #196 (line in Coconut source)
    "makeElementDoctype",  #197 (line in Coconut source)
    "with_",  #198 (line in Coconut source)
    "renderBS",  #199 (line in Coconut source)
    "renderToFile",  #200 (line in Coconut source)
    "renderText"]  #201 (line in Coconut source)
