#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x696d702e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/List.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.List (from the clay package): how lists look.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



from prelude.Clay.Property import _call  #5 (line in Coconut source)
from prelude.Clay.Property import Literal  #5 (line in Coconut source)
from prelude.Clay.Property import Value  #5 (line in Coconut source)
from prelude.Clay.Stylesheet import Css  #6 (line in Coconut source)
from prelude.Clay.Stylesheet import key  #6 (line in Coconut source)


class ListStyleType(Value):  #9 (line in Coconut source)
    """
    newtype ListStyleType = ListStyleType Value
    -- it can be initial, inherit, none too
    """  #13 (line in Coconut source)


#: disc, armenian, circleListStyle, cjkIdeographic, decimal, decimalLeadingZero,
#:     georgian, hebrew, hiragana, hiraganaIroha, katakana, katakanaIroha, lowerAlpha,
#:     lowerGreek, lowerLatin, lowerRoman, square, upperAlpha, upperLatin, upperRoman ::
#:     ListStyleType
disc: ListStyleType = ListStyleType("disc")  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)
armenian: ListStyleType = ListStyleType("armenian")  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)
circleListStyle: ListStyleType = ListStyleType("circle")  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)
cjkIdeographic: ListStyleType = ListStyleType("cjk-ideographic")  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)
decimal: ListStyleType = ListStyleType("decimal")  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)
decimalLeadingZero: ListStyleType = ListStyleType("decimal-leading-zero")  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)
georgian: ListStyleType = ListStyleType("georgian")  #26 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)
hebrew: ListStyleType = ListStyleType("hebrew")  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)
hiragana: ListStyleType = ListStyleType("hiragana")  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)
hiraganaIroha: ListStyleType = ListStyleType("hiragana-iroha")  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)
katakana: ListStyleType = ListStyleType("katakana")  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)
katakanaIroha: ListStyleType = ListStyleType("katakana-iroha")  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)
lowerAlpha: ListStyleType = ListStyleType("lower-alpha")  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)
lowerGreek: ListStyleType = ListStyleType("lower-greek")  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)
lowerLatin: ListStyleType = ListStyleType("lower-latin")  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)
lowerRoman: ListStyleType = ListStyleType("lower-roman")  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
square: ListStyleType = ListStyleType("square")  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
upperAlpha: ListStyleType = ListStyleType("upper-alpha")  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
upperLatin: ListStyleType = ListStyleType("upper-latin")  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)
upperRoman: ListStyleType = ListStyleType("upper-roman")  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)

#: listStyleType :: ListStyleType -> Css
listStyleType: _coconut.typing.Callable[[ListStyleType], Css] = _coconut_partial(key, "list-style-type")  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)


class ListStylePosition(Value):  #45 (line in Coconut source)
    """
    newtype ListStylePosition = ListStylePosition Value
    -- it can be initial, inherit too
    """  #49 (line in Coconut source)


#: inside, outside :: ListStylePosition
inside: ListStylePosition = ListStylePosition("inside")  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
outside: ListStylePosition = ListStylePosition("outside")  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)

#: listStylePosition :: ListStylePosition -> Css
listStylePosition: _coconut.typing.Callable[[ListStylePosition], Css] = _coconut_partial(key, "list-style-position")  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


class ListStyleImage(Value):  #60 (line in Coconut source)
    """
    newtype ListStyleImage = ListStyleImage Value
    -- it can be initial, inherit, none too
    """  #64 (line in Coconut source)


#: listStyleImage :: ListStyleImage -> Css
listStyleImage: _coconut.typing.Callable[[ListStyleImage], Css] = _coconut_partial(key, "list-style-image")  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)


def imageUrl(u: str) -> ListStyleImage:  #71 (line in Coconut source)
    """
    imageUrl :: Text -> ListStyleImage
    """  #74 (line in Coconut source)
    return ListStyleImage(_call("url", Literal(u)).unValue)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imageUrl)  #71 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def listStyle(a: ListStyleType, b: ListStylePosition, c: ListStyleImage) -> Css:  #78 (line in Coconut source)
    """
    listStyle :: ListStyleType -> ListStylePosition -> ListStyleImage -> Css
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(key)("list-style", a, b, c)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listStyle)  #78 (line in Coconut source)


__all__ = [  #85 (line in Coconut source)
    "disc",  #86 (line in Coconut source)
    "armenian",  #87 (line in Coconut source)
    "circleListStyle",  #88 (line in Coconut source)
    "cjkIdeographic",  #89 (line in Coconut source)
    "decimal",  #90 (line in Coconut source)
    "decimalLeadingZero",  #91 (line in Coconut source)
    "georgian",  #92 (line in Coconut source)
    "hebrew",  #93 (line in Coconut source)
    "hiragana",  #94 (line in Coconut source)
    "hiraganaIroha",  #95 (line in Coconut source)
    "katakana",  #96 (line in Coconut source)
    "katakanaIroha",  #97 (line in Coconut source)
    "lowerAlpha",  #98 (line in Coconut source)
    "lowerGreek",  #99 (line in Coconut source)
    "lowerLatin",  #100 (line in Coconut source)
    "lowerRoman",  #101 (line in Coconut source)
    "square",  #102 (line in Coconut source)
    "upperAlpha",  #103 (line in Coconut source)
    "upperLatin",  #104 (line in Coconut source)
    "upperRoman",  #105 (line in Coconut source)
    "listStyleType",  #106 (line in Coconut source)
    "inside",  #107 (line in Coconut source)
    "outside",  #108 (line in Coconut source)
    "listStylePosition",  #109 (line in Coconut source)
    "listStyleImage",  #110 (line in Coconut source)
    "ListStyleType",  #111 (line in Coconut source)
    "ListStylePosition",  #112 (line in Coconut source)
    "ListStyleImage",  #113 (line in Coconut source)
    "imageUrl",  #114 (line in Coconut source)
    "listStyle"]  #115 (line in Coconut source)
