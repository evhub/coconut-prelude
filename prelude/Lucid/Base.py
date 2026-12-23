#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1b76d057

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../prelude-source/Lucid/Base.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Lucid.Base (the lucid package): HTML as a monad, and how to render it. An
Html[A] is some HTML with a result, usually Unit; HtmlT adds HTML to another
monad, like StateT adds a state.

Elements are functions, which the prelude.Lucid module has all of. Give one a
list of attributes, if there are any, and then what's inside, which can be
strings (which are escaped), other HTML, or anything that has a __toHtml__()
method:

    p_([class_("note")], "1 < 2, ", em_("always"))

Join HTML with (<>) or foldMap, or in a do block.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.builder import Rope  #18 (line in Coconut source)
from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import Mempty  #19 (line in Coconut source)
from prelude.base.classes import Monadic  #19 (line in Coconut source)
from prelude.base.classes import Pure  #19 (line in Coconut source)
from prelude.base.classes import asActionOf  #19 (line in Coconut source)
from prelude.base.classes import noInstance  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.classes import seqM  #19 (line in Coconut source)
from prelude.base.instances import defines  #20 (line in Coconut source)
from prelude.base.instances import method  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.base.types import error  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import censor  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import mapWriterT  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #23 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #24 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #25 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #25 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import Builder  #26 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import fromText  #26 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import toLazyText  #26 (line in Coconut source)


# What HTML is made of:


class Attribute(_coconut.typing.NamedTuple("Attribute", [("name", 'str'), ("value", 'str')])):  #32 (line in Coconut source)
    """
    data Attribute = Attribute !Text !Text
    """  #35 (line in Coconut source)


    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('name', 'value')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        name: str  #32 (line in Coconut source)
        value: str  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #32 (line in Coconut source)

class _Raw(_coconut.typing.NamedTuple("_Raw", [("text", 'str')])):  #38 (line in Coconut source)
    """HTML that attributes can't be added to, like text."""  #39 (line in Coconut source)


    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('text',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        text: str  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #38 (line in Coconut source)

class _Tag(_coconut.typing.NamedTuple("_Tag", [("name", 'str'), ("attributes", 'T.Tuple[Attribute, ...]'), ("end", 'str'), ("rest", 'Builder')])):  #42 (line in Coconut source)
    """An element: end is what ends its start tag, and rest is everything after that."""  #43 (line in Coconut source)


    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('name', 'attributes', 'end', 'rest')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        name: str  #42 (line in Coconut source)
        attributes: T.Tuple[Attribute, ...]  #42 (line in Coconut source)
        end: str  #42 (line in Coconut source)
        rest: Builder  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attributes, end, rest,) = _coconut.data_field_getters(4)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attributes', 'end', 'rest'))  #42 (line in Coconut source)

class _Markup(Rope):  #46 (line in Coconut source)
    """A Rope of _Raws and _Tags, whose outermost elements can still be given more attributes."""  #47 (line in Coconut source)
    _empty = _Raw("")  #48 (line in Coconut source)

    @_coconut_tco  #50 (line in Coconut source)
    def build(self) -> T.Any:  #50 (line in Coconut source)
        return _coconut_tail_call_of(_render)(self)  #50 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #50 (line in Coconut source)

_no_markup = _Markup(_Raw(""))  #53 (line in Coconut source)
_escapes = str.maketrans({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"})  #54 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def _render(markup: _Markup) -> Builder:  #57 (line in Coconut source)
    return _coconut_tail_call_of(Builder)("".join(flatten(map(_render_piece, markup.chunks()))))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #57 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    def _render_piece(piece: _coconut.typing.Union[_Raw, _Tag]) -> _coconut.typing.Iterable[str]:  #60 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #60 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(piece: _coconut.typing.Union[_Raw, _Tag]) -> None:  #60 (line in Coconut source)
        if _coconut.isinstance(piece, _Raw) or _coconut.isinstance(piece, _Tag):  #60 (line in Coconut source)
            pass  #60 (line in Coconut source)
        else:  #60 (line in Coconut source)
            _coconut.match_must_be_total(piece)  #60 (line in Coconut source)

else:  #60 (line in Coconut source)
    @_coconut_match_params('1 piece', {"piece": '_coconut.typing.Union[_Raw, _Tag]', "return": '_coconut.typing.Iterable[str]'})  #60 (line in Coconut source)
    def _render_piece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        if TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #60 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #62 (line in Coconut source)
                text = _coconut_sentinel  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Raw):  #62 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Raw and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, _Raw, '_Raw', 1)  #62 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #62 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_1[0]  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                text = _coconut_match_set_name_text  #62 (line in Coconut source)

                return [text,]  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #63 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #63 (line in Coconut source)
                name = _coconut_sentinel  #63 (line in Coconut source)
                attributes = _coconut_sentinel  #63 (line in Coconut source)
                end = _coconut_sentinel  #63 (line in Coconut source)
                rest = _coconut_sentinel  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _Tag):  #63 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Tag and _coconut.len(_coconut_match_temp_2) == 4 else _coconut_match_data_fields(_coconut_match_temp_2, _Tag, '_Tag', 4)  #63 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #63 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[0]  #63 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_3[1]  #63 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_3[2]  #63 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_3[3]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                name = _coconut_match_set_name_name  #63 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #63 (line in Coconut source)
                end = _coconut_match_set_name_end  #63 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #63 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ["<", name, *map(_render_attribute, _merged(attributes)), end], lambda: rest.chunks())))  #64 (line in Coconut source)



        if _coconut_match_check_0 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_piece:', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




if TYPE_CHECKING:  #67 (line in Coconut source)
    def _render_attribute(attribute: Attribute) -> str:  #67 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #67 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(attribute: Attribute) -> None:  #67 (line in Coconut source)
        if _coconut.isinstance(attribute, Attribute):  #67 (line in Coconut source)
            pass  #67 (line in Coconut source)
        else:  #67 (line in Coconut source)
            _coconut.match_must_be_total(attribute)  #67 (line in Coconut source)

else:  #67 (line in Coconut source)
    @_coconut_match_params('1 attribute', {"attribute": 'Attribute', "return": 'str'})  #67 (line in Coconut source)
    def _render_attribute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

        if TYPE_CHECKING:  #67 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #67 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        if not _coconut_match_check_1:  #69 (line in Coconut source)
            if TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #69 (line in Coconut source)
                name = _coconut_sentinel  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Attribute):  #69 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Attribute and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, Attribute, 'Attribute', 2)  #69 (line in Coconut source)
                    if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[1] == ""):  #69 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_1 = True  #69 (line in Coconut source)
            if _coconut_match_check_1:  #69 (line in Coconut source)
                name = _coconut_match_set_name_name  #69 (line in Coconut source)

                return " " + name  #69 (line in Coconut source)

        if not _coconut_match_check_1:  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #70 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #70 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #70 (line in Coconut source)
                name = _coconut_sentinel  #70 (line in Coconut source)
                value = _coconut_sentinel  #70 (line in Coconut source)
            if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Attribute):  #70 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Attribute and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, Attribute, 'Attribute', 2)  #70 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #70 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #70 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_7[1]  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_1 = True  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)
                name = _coconut_match_set_name_name  #70 (line in Coconut source)
                value = _coconut_match_set_name_value  #70 (line in Coconut source)

                return f' {name}="{value.translate(_escapes)}"'  #70 (line in Coconut source)



        if _coconut_match_check_1 is False:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_attribute:', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)




def _merged(attributes: T.Tuple[Attribute, ...]) -> _coconut.typing.Sequence[Attribute]:  #73 (line in Coconut source)
    """Attributes, where the values of any with the same name are joined."""  #74 (line in Coconut source)
    return [Attribute(name, "".join(values)) for name, values in collectby(((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name")), attributes, ((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value"))).items()]  #75 (line in Coconut source)


# HtmlT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #73 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #90 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #94 (line in Coconut source)
if TYPE_CHECKING:  #81 (line in Coconut source)
    class _coconut_data_fields_HtmlT(_coconut.typing.Tuple['WriterT', '_coconut.typing.Optional[Attribute]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #81 (line in Coconut source)
        __match_args__ = ('writer', 'attribute')  #81 (line in Coconut source)
        def __new__(cls, writer: 'WriterT', attribute: '_coconut.typing.Optional[Attribute]') -> 'HtmlT[_coconut.typing.Any, _coconut.typing.Any]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def writer(self) -> 'WriterT':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def attribute(self) -> '_coconut.typing.Optional[Attribute]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    class _coconut_data_fields_HtmlT(_coconut.typing.NamedTuple("HtmlT", [("writer", 'WriterT'), ("attribute", '_coconut.typing.Optional[Attribute]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #81 (line in Coconut source)
        __slots__ = ()  #81 (line in Coconut source)
class HtmlT(_coconut_data_fields_HtmlT[_coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #81 (line in Coconut source)
    """
    newtype HtmlT m a = HtmlT {runHtmlT :: m (Seq Attribute -> Builder, a)}
    -- HTML from the monad m, with a result; a Monad, Monoid, MonadTrans, and
    --  MonadIO, and get, ask, catch, etc. work in it if they do in m.
    --  attribute is what this is as an attribute, for the elements that are
    --  attributes too, such as title_("Home")
    """  #88 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('writer', 'attribute')  #81 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        writer: WriterT  #81 (line in Coconut source)
        attribute: _coconut.typing.Optional[Attribute]  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (writer, attribute,) = _coconut.data_field_getters(2)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    def __new__(cls, writer: WriterT, attribute: _coconut.typing.Optional[Attribute]=None) -> 'HtmlT[_coconut.typing.Any, _coconut.typing.Any]':  #81 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (writer, attribute))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #81 (line in Coconut source)
        _field_defaults = {"attribute": __new__.__defaults__[0]}  #81 (line in Coconut source)

    @staticmethod  #89 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> HtmlT[T.Any, _coconut_typevar_B_0]:  #90 (line in Coconut source)
        return _coconut_tail_call_of(_html)(x, _no_markup)  #90 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> HtmlT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #92 (line in Coconut source)
        return HtmlT(self.writer.__fmap__(func))  #92 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], HtmlT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> HtmlT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #94 (line in Coconut source)
        return HtmlT(  #94 (line in Coconut source)
            self.writer.__bind__(lambda x: asHtmlT(func(x)).writer))  #95 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> HtmlT[T.Any, T.Any]:  #98 (line in Coconut source)
        return _coconut_tail_call_of(_append)(self, toHtml(other))  #98 (line in Coconut source)


    @staticmethod  #100 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def __mempty__() -> HtmlT[T.Any, Unit]:  #101 (line in Coconut source)
        return _coconut_tail_call_of(_html)((), _no_markup)  #101 (line in Coconut source)


    @staticmethod  #103 (line in Coconut source)
    def __fail__(msg: str) -> HtmlT[T.Any, T.Any]:  #104 (line in Coconut source)
        return HtmlT(WriterT.__fail__(msg))  #104 (line in Coconut source)


    @staticmethod  #106 (line in Coconut source)
    def __lift__(m: T.Any) -> HtmlT[T.Any, T.Any]:  #107 (line in Coconut source)
        return HtmlT(WriterT.__lift__(m))  #107 (line in Coconut source)


    @staticmethod  #109 (line in Coconut source)
    def __liftIO__(io: T.Any) -> HtmlT[T.Any, T.Any]:  #110 (line in Coconut source)
        return HtmlT(WriterT.__liftIO__(io))  #110 (line in Coconut source)


    @staticmethod  #112 (line in Coconut source)
    def __controlT__(func: T.Any) -> HtmlT[T.Any, T.Any]:  #113 (line in Coconut source)
        return HtmlT(WriterT(func(runHtmlT)))  #113 (line in Coconut source)


    @staticmethod  #115 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def __resultT__(state: (_coconut.typing.Tuple[T.Any, _Markup])) -> Maybe[T.Any]:  #116 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state[0])  #116 (line in Coconut source)


    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> HtmlT[_coconut_typevar_M_0, _coconut_typevar_A_0]:  #118 (line in Coconut source)
        return HtmlT(mapWriterT(nat, self.writer))  #118 (line in Coconut source)


    @_coconut_tco  #120 (line in Coconut source)
    def __show__(self) -> str:  #120 (line in Coconut source)
        return _coconut_tail_call_of(renderText)(T.cast(T.Any, self))  #120 (line in Coconut source)


    @_coconut_tco  #122 (line in Coconut source)
    def __repr__(self) -> str:  #122 (line in Coconut source)
        """The HTML, if it doesn't need another monad's effects."""  #123 (line in Coconut source)
        _coconut_case_match_to_0 = self.writer.action  #124 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Pure):  #125 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #125 (line in Coconut source)
                _coconut_case_match_check_0 = True  #125 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #125 (line in Coconut source)
            return _coconut_tail_call_of(renderText)(T.cast(T.Any, self))  #125 (line in Coconut source)
        return "<HtmlT>"  #126 (line in Coconut source)


#: type Html = HtmlT Identity

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('writer', 'attribute'))  #126 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #130 (line in Coconut source)
if TYPE_CHECKING:  #130 (line in Coconut source)
    Html = _coconut.TypeAliasType("Html", 'HtmlT[Identity, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    Html = _coconut_type_alias('Html', 'HtmlT[Identity, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #130 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #133 (line in Coconut source)

def _html(x: _coconut_typevar_A_2, markup: _Markup) -> HtmlT[T.Any, _coconut_typevar_A_2]:  #133 (line in Coconut source)
    return HtmlT(WriterT(Pure((x, markup))))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html)  #133 (line in Coconut source)


if TYPE_CHECKING:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def _append(m: HtmlT[T.Any, T.Any], n: HtmlT[T.Any, T.Any]) -> HtmlT[T.Any, T.Any]:  #136 (line in Coconut source)
        """(>>), in constant time for HTML with no effects."""  #136 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_match_params('0 m, n', {"m": 'HtmlT[T.Any, T.Any]', "n": 'HtmlT[T.Any, T.Any]', "return": 'HtmlT[T.Any, T.Any]'})  #137 (line in Coconut source)
    def _append(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """(>>), in constant time for HTML with no effects."""  #136 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

        if TYPE_CHECKING:  #136 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #136 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
        if not _coconut_match_check_2:  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_sentinel  #139 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #139 (line in Coconut source)
                _coconut_match_set_name_below = _coconut_sentinel  #139 (line in Coconut source)
                above = _coconut_sentinel  #139 (line in Coconut source)
                x = _coconut_sentinel  #139 (line in Coconut source)
                below = _coconut_sentinel  #139 (line in Coconut source)
            if _coconut_match_args_len == 2:  #139 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #139 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #139 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_9, HtmlT)) and (_coconut.isinstance(_coconut_match_temp_10, HtmlT)):  #139 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_9, HtmlT, 'HtmlT', 2)  #139 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_10, HtmlT, 'HtmlT', 2)  #139 (line in Coconut source)
                    if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_12 is not None):  #139 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11[0]  #139 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12[0]  #139 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_13, WriterT)) and (_coconut.isinstance(_coconut_match_temp_14, WriterT)):  #139 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, WriterT, 'WriterT', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, WriterT, 'WriterT', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                            if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #139 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_temp_15[0]  #139 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_temp_16[0]  #139 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_17, Pure)) and (_coconut.isinstance(_coconut_match_temp_18, Pure)):  #139 (line in Coconut source)
                                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                                    if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #139 (line in Coconut source)
                                        _coconut_match_temp_21 = _coconut_match_temp_19[0]  #139 (line in Coconut source)
                                        _coconut_match_temp_22 = _coconut_match_temp_20[0]  #139 (line in Coconut source)
                                        if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2) and ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2):  #139 (line in Coconut source)
                                            _coconut_match_set_name_above = _coconut_match_temp_21[1]  #139 (line in Coconut source)
                                            _coconut_match_set_name_x = _coconut_match_temp_22[0]  #139 (line in Coconut source)
                                            _coconut_match_set_name_below = _coconut_match_temp_22[1]  #139 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                                _coconut_match_check_2 = True  #139 (line in Coconut source)
            if _coconut_match_check_2:  #139 (line in Coconut source)
                above = _coconut_match_set_name_above  #139 (line in Coconut source)
                x = _coconut_match_set_name_x  #139 (line in Coconut source)
                below = _coconut_match_set_name_below  #139 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #139 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _append:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #139 (line in Coconut source)

                return _coconut_tail_call_of(_html)(x, above.__mappend__(below))  #139 (line in Coconut source)

        if not _coconut_match_check_2:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #140 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #140 (line in Coconut source)
                m = _coconut_sentinel  #140 (line in Coconut source)
                n = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #140 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #140 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_23  #140 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_24  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_2 = True  #140 (line in Coconut source)
            if _coconut_match_check_2:  #140 (line in Coconut source)
                m = _coconut_match_set_name_m  #140 (line in Coconut source)
                n = _coconut_match_set_name_n  #140 (line in Coconut source)

                return _coconut_tail_call_of(seqM)(m, n)  #140 (line in Coconut source)



        if _coconut_match_check_2 is False:  #136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _append:', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def asHtmlT(m: HtmlT[T.Any, _coconut_typevar_A_3]) -> HtmlT[T.Any, _coconut_typevar_A_3]:  #143 (line in Coconut source)
    """
    asHtmlT :: HtmlT m a -> HtmlT m a
    -- resolves placeholders like pure(x), lift(m), and mempty to HtmlT
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _html(T.cast(T.Any, None), _no_markup))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asHtmlT)  #143 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def runHtmlT(m: HtmlT[T.Any, T.Any]) -> T.Any:  #151 (line in Coconut source)
    """
    runHtmlT :: HtmlT m a -> m (a, Html)
    -- (the HTML is of an abstract type, not a function; execHtmlT renders it)
    """  #155 (line in Coconut source)
    if TYPE_CHECKING:  #156 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((x, _no_markup if (isinstance)(w, Mempty) else w)) for [x, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #156 (line in Coconut source)
    else:  #156 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #156 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
            _coconut_match_check_3 = False  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #156 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #156 (line in Coconut source)
                x = _coconut_sentinel  #156 (line in Coconut source)
                w = _coconut_sentinel  #156 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
            if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #156 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2):  #156 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25[0]  #156 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_25[1]  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_3 = True  #156 (line in Coconut source)
            if _coconut_match_check_3:  #156 (line in Coconut source)
                x = _coconut_match_set_name_x  #156 (line in Coconut source)
                w = _coconut_match_set_name_w  #156 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #156 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap((def ((x, w)) => (x, _no_markup if w `isinstance` Mempty else w)), runWriterT(asHtmlT(m).writer))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
            if _coconut_match_check_3 is False:  #156 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap((def ((x, w)) => (x, _no_markup if w `isinstance` Mempty else w)), runWriterT(asHtmlT(m).writer))', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
            return (x, _no_markup if (isinstance)(w, Mempty) else w)  #156 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((x, _no_markup if (isinstance)(w, Mempty) else w)) for [x, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), runWriterT(asHtmlT(m).writer))  #156 (line in Coconut source)


# Values as HTML:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runHtmlT)  #151 (line in Coconut source)


class ToHtml(T.Protocol):  #162 (line in Coconut source)
    """
    class ToHtml a where
        toHtml :: Monad m => a -> HtmlT m ()
        toHtmlRaw :: Monad m => a -> HtmlT m ()
    -- implemented by the __toHtml__() and __toHtmlRaw__() methods, for your
    --  own types; strings and ByteStrings (as UTF-8) are ToHtml too
    """  #169 (line in Coconut source)
    def __toHtml__(self) -> HtmlT[T.Any, T.Any]:  #170 (line in Coconut source)
        ...  #170 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #170 (line in Coconut source)

if TYPE_CHECKING:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def toHtml(x: T.Any) -> HtmlT[T.Any, T.Any]:  #173 (line in Coconut source)
        """
    toHtml :: (ToHtml a, Monad m) => a -> HtmlT m ()
    -- a string is escaped: toHtml("a < b") is a &lt; b
    """  #173 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #173 (line in Coconut source)
else:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'HtmlT[T.Any, T.Any]'})  #177 (line in Coconut source)
    def toHtml(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)
        """
    toHtml :: (ToHtml a, Monad m) => a -> HtmlT m ()
    -- a string is escaped: toHtml("a < b") is a &lt; b
    """  #173 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #173 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #173 (line in Coconut source)
        while True:  #173 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #173 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #173 (line in Coconut source)

            if TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #173 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #173 (line in Coconut source)
            if not _coconut_match_check_4:  #179 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
                if TYPE_CHECKING:  #179 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #179 (line in Coconut source)
                    s = _coconut_sentinel  #179 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #179 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_26, str):  #179 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_26  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_4 = True  #179 (line in Coconut source)
                if _coconut_match_check_4:  #179 (line in Coconut source)
                    s = _coconut_match_set_name_s  #179 (line in Coconut source)

                    return _coconut_tail_call_of(_html)((), _Markup(_Raw(s.translate(_escapes))))  #179 (line in Coconut source)

            if not _coconut_match_check_4:  #180 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
                if TYPE_CHECKING:  #180 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #180 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #180 (line in Coconut source)
                    s = _coconut_sentinel  #180 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #180 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_27, bytes):  #180 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_27  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_4 = True  #180 (line in Coconut source)
                if _coconut_match_check_4:  #180 (line in Coconut source)
                    s = _coconut_match_set_name_s  #180 (line in Coconut source)

                    try:  #180 (line in Coconut source)
                        _coconut_tre_check_0 = toHtml is _coconut_recursive_func_0  #180 (line in Coconut source)
                    except _coconut.NameError:  #180 (line in Coconut source)
                        _coconut_tre_check_0 = False  #180 (line in Coconut source)
                    if _coconut_tre_check_0:  #180 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(s.decode())  #180 (line in Coconut source)
                        continue  #180 (line in Coconut source)
                    else:  #180 (line in Coconut source)
                        return _coconut_tail_call_of(toHtml)(s.decode())  #180 (line in Coconut source)


            if not _coconut_match_check_4:  #181 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
                if TYPE_CHECKING:  #181 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #181 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #181 (line in Coconut source)
                    x = _coconut_sentinel  #181 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #181 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_4 = True  #181 (line in Coconut source)
                if _coconut_match_check_4:  #181 (line in Coconut source)
                    x = _coconut_match_set_name_x  #181 (line in Coconut source)
                    if (defines)(x, "__toHtml__"):  #181 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toHtml__"))()  #181 (line in Coconut source)
                    else:  #181 (line in Coconut source)
                        _coconut_match_check_4 = False  #181 (line in Coconut source)

            if not _coconut_match_check_4:  #182 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
                if TYPE_CHECKING:  #182 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #182 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #182 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_sentinel  #182 (line in Coconut source)
                    x = _coconut_sentinel  #182 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #182 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_4 = True  #182 (line in Coconut source)
                if _coconut_match_check_4:  #182 (line in Coconut source)
                    _coconut_match_check_4 = False  #182 (line in Coconut source)
                    if not _coconut_match_check_4:  #182 (line in Coconut source)
                        if _coconut_match_temp_29 is None:  #182 (line in Coconut source)
                            _coconut_match_check_4 = True  #182 (line in Coconut source)

                    if not _coconut_match_check_4:  #182 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_29, (int, float)):  #182 (line in Coconut source)
                            _coconut_match_check_4 = True  #182 (line in Coconut source)


                if _coconut_match_check_4:  #182 (line in Coconut source)
                    x = _coconut_match_set_name_x  #182 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("ToHtml", x)  # (rather than None in a page; use show or str)  #183 (line in Coconut source)

            if not _coconut_match_check_4:  #184 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #184 (line in Coconut source)
                if TYPE_CHECKING:  #184 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #184 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #184 (line in Coconut source)
                    m = _coconut_sentinel  #184 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #184 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_30  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_4 = True  #184 (line in Coconut source)
                if _coconut_match_check_4:  #184 (line in Coconut source)
                    m = _coconut_match_set_name_m  #184 (line in Coconut source)

                    return _coconut_tail_call_of(asHtmlT)(m)  #184 (line in Coconut source)



            if _coconut_match_check_4 is False:  #173 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toHtml:', _coconut_match_args, _coconut_match_kwargs)  #173 (line in Coconut source)
            return None  #173 (line in Coconut source)

    _coconut_recursive_func_0 = toHtml  #173 (line in Coconut source)



if TYPE_CHECKING:  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    def toHtmlRaw(x: T.Any) -> HtmlT[T.Any, T.Any]:  #187 (line in Coconut source)
        """
    toHtmlRaw :: (ToHtml a, Monad m) => a -> HtmlT m ()
    -- a string is taken to be HTML already: toHtmlRaw("<b>a</b>")
    """  #187 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #187 (line in Coconut source)
else:  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'HtmlT[T.Any, T.Any]'})  #191 (line in Coconut source)
    def toHtmlRaw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #187 (line in Coconut source)
        """
    toHtmlRaw :: (ToHtml a, Monad m) => a -> HtmlT m ()
    -- a string is taken to be HTML already: toHtmlRaw("<b>a</b>")
    """  #187 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #187 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #187 (line in Coconut source)
        while True:  #187 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #187 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #187 (line in Coconut source)

            if TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #187 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #187 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #187 (line in Coconut source)
            if not _coconut_match_check_5:  #193 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
                if TYPE_CHECKING:  #193 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #193 (line in Coconut source)
                    s = _coconut_sentinel  #193 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #193 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_31, str):  #193 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_31  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_5 = True  #193 (line in Coconut source)
                if _coconut_match_check_5:  #193 (line in Coconut source)
                    s = _coconut_match_set_name_s  #193 (line in Coconut source)

                    return _coconut_tail_call_of(_html)((), _Markup(_Raw(s)))  #193 (line in Coconut source)

            if not _coconut_match_check_5:  #194 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #194 (line in Coconut source)
                if TYPE_CHECKING:  #194 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #194 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #194 (line in Coconut source)
                    s = _coconut_sentinel  #194 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #194 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_32, bytes):  #194 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_32  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_5 = True  #194 (line in Coconut source)
                if _coconut_match_check_5:  #194 (line in Coconut source)
                    s = _coconut_match_set_name_s  #194 (line in Coconut source)

                    try:  #194 (line in Coconut source)
                        _coconut_tre_check_0 = toHtmlRaw is _coconut_recursive_func_1  #194 (line in Coconut source)
                    except _coconut.NameError:  #194 (line in Coconut source)
                        _coconut_tre_check_0 = False  #194 (line in Coconut source)
                    if _coconut_tre_check_0:  #194 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(s.decode())  #194 (line in Coconut source)
                        continue  #194 (line in Coconut source)
                    else:  #194 (line in Coconut source)
                        return _coconut_tail_call_of(toHtmlRaw)(s.decode())  #194 (line in Coconut source)


            if not _coconut_match_check_5:  #195 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #195 (line in Coconut source)
                if TYPE_CHECKING:  #195 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #195 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #195 (line in Coconut source)
                    x = _coconut_sentinel  #195 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #195 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_33  #195 (line in Coconut source)
                    if not _coconut_match_kwargs:  #195 (line in Coconut source)
                        _coconut_match_check_5 = True  #195 (line in Coconut source)
                if _coconut_match_check_5:  #195 (line in Coconut source)
                    x = _coconut_match_set_name_x  #195 (line in Coconut source)
                    if (defines)(x, "__toHtmlRaw__"):  #195 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toHtmlRaw__"))()  #195 (line in Coconut source)
                    else:  #195 (line in Coconut source)
                        _coconut_match_check_5 = False  #195 (line in Coconut source)

            if not _coconut_match_check_5:  #196 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #196 (line in Coconut source)
                if TYPE_CHECKING:  #196 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #196 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #196 (line in Coconut source)
                    x = _coconut_sentinel  #196 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #196 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_5 = True  #196 (line in Coconut source)
                if _coconut_match_check_5:  #196 (line in Coconut source)
                    x = _coconut_match_set_name_x  #196 (line in Coconut source)

                    return _coconut_tail_call_of(toHtml)(x)  #196 (line in Coconut source)


# Elements and attributes:



            if _coconut_match_check_5 is False:  #187 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toHtmlRaw:', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)
            return None  #187 (line in Coconut source)

    _coconut_recursive_func_1 = toHtmlRaw  #187 (line in Coconut source)



def makeAttribute(name: str, value: str) -> Attribute:  #202 (line in Coconut source)
    """
    makeAttribute :: Text -> Text -> Attribute
    -- an attribute with an empty value is written as just its name
    """  #206 (line in Coconut source)
    return Attribute(name, value)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAttribute)  #202 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def _asAttribute(x: T.Any) -> Attribute:  #210 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #210 (line in Coconut source)
else:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Attribute'})  #211 (line in Coconut source)
    def _asAttribute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        if TYPE_CHECKING:  #210 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #210 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #210 (line in Coconut source)
        if not _coconut_match_check_6:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #212 (line in Coconut source)
                x = _coconut_sentinel  #212 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #212 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_35, Attribute):  #212 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35  #212 (line in Coconut source)
                    if not _coconut_match_kwargs:  #212 (line in Coconut source)
                        _coconut_match_check_6 = True  #212 (line in Coconut source)
            if _coconut_match_check_6:  #212 (line in Coconut source)
                x = _coconut_match_set_name_x  #212 (line in Coconut source)

                return x  #212 (line in Coconut source)

        if not _coconut_match_check_6:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #213 (line in Coconut source)
                _coconut_match_set_name_attribute = _coconut_sentinel  #213 (line in Coconut source)
                attribute = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut_match_args_len == 1:  #213 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, HtmlT):  #213 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_36, HtmlT, 'HtmlT', 2)  #213 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_attribute = _coconut_match_temp_37[1]  #213 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_37[1]  #213 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_38, Attribute):  #213 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is Attribute and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, Attribute, 'Attribute', 2)  #213 (line in Coconut source)
                            if _coconut_match_temp_39 is not None:  #213 (line in Coconut source)
                                if not _coconut_match_kwargs:  #213 (line in Coconut source)
                                    _coconut_match_check_6 = True  #213 (line in Coconut source)
            if _coconut_match_check_6:  #213 (line in Coconut source)
                attribute = _coconut_match_set_name_attribute  #213 (line in Coconut source)

                return attribute  #213 (line in Coconut source)

        if not _coconut_match_check_6:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #214 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #214 (line in Coconut source)
                x = _coconut_sentinel  #214 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #214 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_40  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_6 = True  #214 (line in Coconut source)
            if _coconut_match_check_6:  #214 (line in Coconut source)
                x = _coconut_match_set_name_x  #214 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"Lucid: {x!r} isn't an attribute (what's inside an element isn't in a list; use *list for that)")  #214 (line in Coconut source)



        if _coconut_match_check_6 is False:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _asAttribute:', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def makeElement(name: str, children: HtmlT[T.Any, _coconut_typevar_A_4]) -> HtmlT[T.Any, _coconut_typevar_A_4]:  #217 (line in Coconut source)
    """
    makeElement :: Functor m => Text -> HtmlT m a -> HtmlT m a
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(_over_markup)(lambda markup: _Markup(_Tag(name, (), ">", (_then)(markup.build(), f"</{name}>"))), toHtml(children))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeElement)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _then(builder: Builder, s: str) -> Builder:  #224 (line in Coconut source)
    return _coconut_tail_call_of(builder.__mappend__)(fromText(s))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #224 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def makeElementNoEnd(name: str) -> HtmlT[T.Any, Unit]:  #227 (line in Coconut source)
    """
    makeElementNoEnd :: Applicative m => Text -> HtmlT m ()
    -- an element that has no end tag, and nothing inside, like br
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(_html)((), _Markup(_Tag(name, (), ">", fromText(""))))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeElementNoEnd)  #227 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def makeXmlElementNoEnd(name: str) -> HtmlT[T.Any, Unit]:  #235 (line in Coconut source)
    """
    makeXmlElementNoEnd :: Applicative m => Text -> HtmlT m ()
    -- the same, but ending in />
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(_html)((), _Markup(_Tag(name, (), "/>", fromText(""))))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeXmlElementNoEnd)  #235 (line in Coconut source)


if TYPE_CHECKING:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    def _over_markup(func: _coconut.typing.Callable[[_Markup], _Markup], m: HtmlT[T.Any, T.Any]) -> HtmlT[T.Any, T.Any]:  #243 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #243 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(func: _coconut.typing.Callable[[_Markup], _Markup], m: HtmlT[T.Any, T.Any]) -> None:  #243 (line in Coconut source)
        if _coconut.isinstance(m, HtmlT):  #243 (line in Coconut source)
            pass  #243 (line in Coconut source)
        else:  #243 (line in Coconut source)
            _coconut.match_must_be_total(m)  #243 (line in Coconut source)

else:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    @_coconut_match_params('2 func, m', {"func": '_coconut.typing.Callable[[_Markup], _Markup]', "m": 'HtmlT[T.Any, T.Any]', "return": 'HtmlT[T.Any, T.Any]'})  #244 (line in Coconut source)
    def _over_markup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #243 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #243 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #243 (line in Coconut source)

        if TYPE_CHECKING:  #243 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #243 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #243 (line in Coconut source)
        if not _coconut_match_check_7:  #245 (line in Coconut source)
            if TYPE_CHECKING:  #245 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #245 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #245 (line in Coconut source)
                _coconut_match_set_name_markup = _coconut_sentinel  #245 (line in Coconut source)
                func = _coconut_sentinel  #245 (line in Coconut source)
                x = _coconut_sentinel  #245 (line in Coconut source)
                markup = _coconut_sentinel  #245 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #245 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #245 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #245 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, HtmlT):  #245 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_match_temp_41, HtmlT, 'HtmlT', 2)  #245 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #245 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_42[0]  #245 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_43, WriterT):  #245 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, WriterT, 'WriterT', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                            if _coconut_match_temp_44 is not None:  #245 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_match_temp_44[0]  #245 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_45, Pure):  #245 (line in Coconut source)
                                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                                    if _coconut_match_temp_46 is not None:  #245 (line in Coconut source)
                                        _coconut_match_temp_47 = _coconut_match_temp_46[0]  #245 (line in Coconut source)
                                        if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_47) == 2):  #245 (line in Coconut source)
                                            _coconut_match_set_name_x = _coconut_match_temp_47[0]  #245 (line in Coconut source)
                                            _coconut_match_set_name_markup = _coconut_match_temp_47[1]  #245 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #245 (line in Coconut source)
                                                _coconut_match_check_7 = True  #245 (line in Coconut source)
            if _coconut_match_check_7:  #245 (line in Coconut source)
                func = _coconut_match_set_name_func  #245 (line in Coconut source)
                x = _coconut_match_set_name_x  #245 (line in Coconut source)
                markup = _coconut_match_set_name_markup  #245 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #245 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _over_markup:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #245 (line in Coconut source)

                return _coconut_tail_call_of(_html)(x, func(markup))  #245 (line in Coconut source)

        if not _coconut_match_check_7:  #246 (line in Coconut source)
            if TYPE_CHECKING:  #246 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #246 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #246 (line in Coconut source)
                _coconut_match_set_name_writer = _coconut_sentinel  #246 (line in Coconut source)
                func = _coconut_sentinel  #246 (line in Coconut source)
                writer = _coconut_sentinel  #246 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #246 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #246 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, HtmlT):  #246 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_match_temp_48, HtmlT, 'HtmlT', 2)  #246 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #246 (line in Coconut source)
                        _coconut_match_set_name_writer = _coconut_match_temp_49[0]  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_7 = True  #246 (line in Coconut source)
            if _coconut_match_check_7:  #246 (line in Coconut source)
                func = _coconut_match_set_name_func  #246 (line in Coconut source)
                writer = _coconut_match_set_name_writer  #246 (line in Coconut source)

                return HtmlT(censor(lambda w: func(_no_markup if (isinstance)(w, Mempty) else w), writer))  #246 (line in Coconut source)



        if _coconut_match_check_7 is False:  #243 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _over_markup:', _coconut_match_args, _coconut_match_kwargs)  #243 (line in Coconut source)




if TYPE_CHECKING:  #249 (line in Coconut source)
    @_coconut.typing.overload  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    def with_(m: HtmlT[T.Any, T.Any], attributes: _coconut.typing.Sequence[T.Any]) -> HtmlT[T.Any, T.Any]:  #249 (line in Coconut source)
        """
    with :: With a => a -> [Attribute] -> a
    -- some HTML, or a function that makes some, with more attributes on its
    --  outermost elements, e.g. with_(p_, [class_("note")]). A value for an
    --  attribute that's already there is added to the end of it
    """  #249 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #249 (line in Coconut source)
    @_coconut.typing.overload  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    def with_(func: _coconut.typing.Callable[..., HtmlT[T.Any, T.Any]], attributes: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Callable[..., HtmlT[T.Any, T.Any]]:  #249 (line in Coconut source)
        """
    with :: With a => a -> [Attribute] -> a
    -- some HTML, or a function that makes some, with more attributes on its
    --  outermost elements, e.g. with_(p_, [class_("note")]). A value for an
    --  attribute that's already there is added to the end of it
    """  #249 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    def with_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)
        """
    with :: With a => a -> [Attribute] -> a
    -- some HTML, or a function that makes some, with more attributes on its
    --  outermost elements, e.g. with_(p_, [class_("note")]). A value for an
    --  attribute that's already there is added to the end of it
    """  #249 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    @_coconut_match_params(('0 m, attributes', '0 func, attributes'))  #255 (line in Coconut source)
    def with_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)
        """
    with :: With a => a -> [Attribute] -> a
    -- some HTML, or a function that makes some, with more attributes on its
    --  outermost elements, e.g. with_(p_, [class_("note")]). A value for an
    --  attribute that's already there is added to the end of it
    """  #249 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #249 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

        if TYPE_CHECKING:  #249 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #249 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #249 (line in Coconut source)
        if not _coconut_match_check_8:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #258 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_sentinel  #258 (line in Coconut source)
                m = _coconut_sentinel  #258 (line in Coconut source)
                attributes = _coconut_sentinel  #258 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("attributes" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #258 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("attributes")  #258 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_50, HtmlT):  #258 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_50  #258 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_match_temp_51  #258 (line in Coconut source)
                    if not _coconut_match_kwargs:  #258 (line in Coconut source)
                        _coconut_match_check_8 = True  #258 (line in Coconut source)
            if _coconut_match_check_8:  #258 (line in Coconut source)
                m = _coconut_match_set_name_m  #258 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #258 (line in Coconut source)

                return _coconut_tail_call_of(_over_markup)(_coconut_partial(_add_attributes, tuple(map(_asAttribute, attributes))), m)  #258 (line in Coconut source)

        if not _coconut_match_check_8:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #259 (line in Coconut source)
            if TYPE_CHECKING:  #259 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #259 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #259 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_sentinel  #259 (line in Coconut source)
                func = _coconut_sentinel  #259 (line in Coconut source)
                attributes = _coconut_sentinel  #259 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("attributes" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #259 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("attributes")  #259 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_52  #259 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_match_temp_53  #259 (line in Coconut source)
                if not _coconut_match_kwargs:  #259 (line in Coconut source)
                    _coconut_match_check_8 = True  #259 (line in Coconut source)
            if _coconut_match_check_8:  #259 (line in Coconut source)
                func = _coconut_match_set_name_func  #259 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #259 (line in Coconut source)

                return _coconut_forward_compose(func, _coconut_complex_partial(with_, {1: attributes}, 2, ()))  #259 (line in Coconut source)



        if _coconut_match_check_8 is False:  #249 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def with_:', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)




@_coconut_tco  #262 (line in Coconut source)
def _add_attributes(attributes: T.Tuple[Attribute, ...], markup: _Markup) -> _Markup:  #262 (line in Coconut source)
    if TYPE_CHECKING:  #263 (line in Coconut source)
        def added(piece: _coconut.typing.Union[_Raw, _Tag]) -> _Markup:  #263 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #263 (line in Coconut source)
    else:  #263 (line in Coconut source)
        @_coconut_match_params('1 piece', {"piece": '_coconut.typing.Union[_Raw, _Tag]', "return": '_Markup'}, closure={"_coconut": lambda: _coconut, "_Raw": lambda: _Raw, "_Tag": lambda: _Tag, "_Markup": lambda: _Markup})  #263 (line in Coconut source)
        def added(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #263 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #263 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #263 (line in Coconut source)

            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #263 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #263 (line in Coconut source)
            if not _coconut_match_check_9:  #265 (line in Coconut source)
                if TYPE_CHECKING:  #265 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #265 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_sentinel  #265 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_sentinel  #265 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #265 (line in Coconut source)
                    name = _coconut_sentinel  #265 (line in Coconut source)
                    old = _coconut_sentinel  #265 (line in Coconut source)
                    end = _coconut_sentinel  #265 (line in Coconut source)
                    rest = _coconut_sentinel  #265 (line in Coconut source)
                if _coconut_match_args_len == 1:  #265 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0]  #265 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, _Tag):  #265 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is _Tag and _coconut.len(_coconut_match_temp_54) == 4 else _coconut_match_data_fields(_coconut_match_temp_54, _Tag, '_Tag', 4)  #265 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #265 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_55[0]  #265 (line in Coconut source)
                            _coconut_match_set_name_old = _coconut_match_temp_55[1]  #265 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_55[2]  #265 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_55[3]  #265 (line in Coconut source)
                            if not _coconut_match_kwargs:  #265 (line in Coconut source)
                                _coconut_match_check_9 = True  #265 (line in Coconut source)
                if _coconut_match_check_9:  #265 (line in Coconut source)
                    name = _coconut_match_set_name_name  #265 (line in Coconut source)
                    old = _coconut_match_set_name_old  #265 (line in Coconut source)
                    end = _coconut_match_set_name_end  #265 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #265 (line in Coconut source)

                    return _Markup(_Tag(name, old + attributes, end, rest))  #265 (line in Coconut source)

            if not _coconut_match_check_9:  #266 (line in Coconut source)
                if TYPE_CHECKING:  #266 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #266 (line in Coconut source)
                    _coconut_match_set_name_raw = _coconut_sentinel  #266 (line in Coconut source)
                    raw = _coconut_sentinel  #266 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("raw" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("raw")  #266 (line in Coconut source)
                    _coconut_match_set_name_raw = _coconut_match_temp_56  #266 (line in Coconut source)
                    if not _coconut_match_kwargs:  #266 (line in Coconut source)
                        _coconut_match_check_9 = True  #266 (line in Coconut source)
                if _coconut_match_check_9:  #266 (line in Coconut source)
                    raw = _coconut_match_set_name_raw  #266 (line in Coconut source)

                    return _Markup(raw)  #266 (line in Coconut source)


            if _coconut_match_check_9 is False:  #263 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def added:', _coconut_match_args, _coconut_match_kwargs)  #263 (line in Coconut source)




    _coconut_match_to_0 = [markup._piece,]  #268 (line in Coconut source)
    _coconut_match_check_10 = False  #268 (line in Coconut source)
    if TYPE_CHECKING:  #268 (line in Coconut source)
        _coconut_match_set_name_piece = _coconut_sentinel  #268 (line in Coconut source)
        piece = _coconut_sentinel  #268 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) == 1):  #268 (line in Coconut source)
        _coconut_match_set_name_piece = _coconut_match_to_0[0]  #268 (line in Coconut source)
        _coconut_match_check_10 = True  #268 (line in Coconut source)
    if _coconut_match_check_10:  #268 (line in Coconut source)
        piece = _coconut_match_set_name_piece  #268 (line in Coconut source)
    if _coconut_match_check_10 and not ((isinstance)(piece, (_Raw, _Tag))):  #268 (line in Coconut source)
        _coconut_match_check_10 = False  #268 (line in Coconut source)
    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)):  #268 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [piece] in [markup._piece] if piece `isinstance` (_Raw, _Tag):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #268 (line in Coconut source)
    if _coconut_match_check_10:  #268 (line in Coconut source)
        if TYPE_CHECKING:  #268 (line in Coconut source)
            assert (isinstance)(piece, (_Raw, _Tag))  #268 (line in Coconut source)
        return _coconut_tail_call_of(added)(piece)  #269 (line in Coconut source)
    return reduce(lambda above, below: above.__mappend__(below), map(added, markup.chunks()), _no_markup)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_attributes)  #262 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def term(name: str, *args: T.Any) -> HtmlT[T.Any, T.Any]:  #273 (line in Coconut source)
    """
    term :: Term arg result => Text -> arg -> result
    -- an element with some attributes, if the first argument is a list, and
    --  whatever is in the other arguments inside (Haskell's takes one); its
    --  result is that of the last. term("title", "Home") is also an attribute,
    --  if it's used as one
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(termWith)(name, [], *args)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(term)  #273 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def termWith(name: str, attributes: _coconut.typing.Sequence[T.Any], *args: T.Any) -> HtmlT[T.Any, T.Any]:  #284 (line in Coconut source)
    """
    termWith :: Term arg result => Text -> [Attribute] -> arg -> result
    -- term, with some attributes that come before the ones it's given
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(_term)(toHtml, name, attributes, args)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(termWith)  #284 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def termRaw(name: str, *args: T.Any) -> HtmlT[T.Any, T.Any]:  #292 (line in Coconut source)
    """
    termRaw :: TermRaw arg result => Text -> arg -> result
    -- term, for strings that shouldn't be escaped, as in script and style
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(termRawWith)(name, [], *args)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(termRaw)  #292 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def termRawWith(name: str, attributes: _coconut.typing.Sequence[T.Any], *args: T.Any) -> HtmlT[T.Any, T.Any]:  #300 (line in Coconut source)
    """
    termRawWith :: TermRaw arg result => Text -> [Attribute] -> arg -> result
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(_term)(toHtmlRaw, name, attributes, args)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(termRawWith)  #300 (line in Coconut source)


if TYPE_CHECKING:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    def _term(asHtml: _coconut.typing.Callable[[T.Any], HtmlT[T.Any, T.Any]], name: str, before: _coconut.typing.Sequence[T.Any], args: T.Tuple[T.Any, ...]) -> HtmlT[T.Any, T.Any]:  #307 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #307 (line in Coconut source)
else:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    @_coconut_match_params('4 asHtml, name, before, args', {"asHtml": '_coconut.typing.Callable[[T.Any], HtmlT[T.Any, T.Any]]', "name": 'str', "before": '_coconut.typing.Sequence[T.Any]', "args": 'T.Tuple[T.Any, ...]', "return": 'HtmlT[T.Any, T.Any]'})  #308 (line in Coconut source)
    def _term(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #307 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #307 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #307 (line in Coconut source)

        if TYPE_CHECKING:  #307 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #307 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #307 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #307 (line in Coconut source)
        if not _coconut_match_check_11:  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_match_set_name_asHtml = _coconut_sentinel  #311 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #311 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #311 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_sentinel  #311 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #311 (line in Coconut source)
                asHtml = _coconut_sentinel  #311 (line in Coconut source)
                name = _coconut_sentinel  #311 (line in Coconut source)
                before = _coconut_sentinel  #311 (line in Coconut source)
                attributes = _coconut_sentinel  #311 (line in Coconut source)
                children = _coconut_sentinel  #311 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("asHtml" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ("before" not in _coconut_match_kwargs):  #311 (line in Coconut source)
                _coconut_match_set_name_asHtml = _coconut_match_args[0]  #311 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #311 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[2]  #311 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[3]  #311 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_57) >= 1) and ((isinstance)(_coconut_match_temp_57[0], list)):  #311 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_match_temp_57[0]  #311 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut.tuple(_coconut_match_temp_57)[1:]  #311 (line in Coconut source)
                    _coconut_match_set_name_children = _coconut_match_temp_58  #311 (line in Coconut source)
                    if not _coconut_match_kwargs:  #311 (line in Coconut source)
                        _coconut_match_check_11 = True  #311 (line in Coconut source)
            if _coconut_match_check_11:  #311 (line in Coconut source)
                asHtml = _coconut_match_set_name_asHtml  #311 (line in Coconut source)
                name = _coconut_match_set_name_name  #311 (line in Coconut source)
                before = _coconut_match_set_name_before  #311 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #311 (line in Coconut source)
                children = _coconut_match_set_name_children  #311 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #311 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _term:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #311 (line in Coconut source)

                return _coconut_tail_call_of(with_)(_term(asHtml, name, [], children), [*before, *attributes])  #312 (line in Coconut source)

        if not _coconut_match_check_11:  #313 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #313 (line in Coconut source)
            if TYPE_CHECKING:  #313 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #313 (line in Coconut source)
                _coconut_match_set_name_asHtml = _coconut_sentinel  #313 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #313 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #313 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #313 (line in Coconut source)
                asHtml = _coconut_sentinel  #313 (line in Coconut source)
                name = _coconut_sentinel  #313 (line in Coconut source)
                before = _coconut_sentinel  #313 (line in Coconut source)
                children = _coconut_sentinel  #313 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("asHtml" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("children" in _coconut_match_kwargs)):  #313 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("asHtml")  #313 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #313 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("before")  #313 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("children")  #313 (line in Coconut source)
                _coconut_match_set_name_asHtml = _coconut_match_temp_59  #313 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_60  #313 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_61  #313 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_62  #313 (line in Coconut source)
                if not _coconut_match_kwargs:  #313 (line in Coconut source)
                    _coconut_match_check_11 = True  #313 (line in Coconut source)
            if _coconut_match_check_11:  #313 (line in Coconut source)
                asHtml = _coconut_match_set_name_asHtml  #313 (line in Coconut source)
                name = _coconut_match_set_name_name  #313 (line in Coconut source)
                before = _coconut_match_set_name_before  #313 (line in Coconut source)
                children = _coconut_match_set_name_children  #313 (line in Coconut source)
                if before:  #313 (line in Coconut source)

                    return _coconut_tail_call_of(with_)(_term(asHtml, name, [], children), before)  #313 (line in Coconut source)
                else:  #313 (line in Coconut source)
                    _coconut_match_check_11 = False  #313 (line in Coconut source)

        if not _coconut_match_check_11:  #314 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #314 (line in Coconut source)
            if TYPE_CHECKING:  #314 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #314 (line in Coconut source)
                _coconut_match_set_name_asHtml = _coconut_sentinel  #314 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #314 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #314 (line in Coconut source)
                asHtml = _coconut_sentinel  #314 (line in Coconut source)
                name = _coconut_sentinel  #314 (line in Coconut source)
                text = _coconut_sentinel  #314 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("asHtml" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #314 (line in Coconut source)
                _coconut_match_set_name_asHtml = _coconut_match_args[0]  #314 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #314 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[3]  #314 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list) or _coconut.isinstance(_coconut_match_temp_63, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_63) == 1) and ((isinstance)(_coconut_match_temp_63[0], str)):  #314 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_63[0]  #314 (line in Coconut source)
                    if not _coconut_match_kwargs:  #314 (line in Coconut source)
                        _coconut_match_check_11 = True  #314 (line in Coconut source)
            if _coconut_match_check_11:  #314 (line in Coconut source)
                asHtml = _coconut_match_set_name_asHtml  #314 (line in Coconut source)
                name = _coconut_match_set_name_name  #314 (line in Coconut source)
                text = _coconut_match_set_name_text  #314 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_63, _coconut.str_like_types)):  #314 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _term:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #314 (line in Coconut source)

                return (lambda m: HtmlT(m.writer, Attribute(name, text)))(makeElement(name, asHtml(text)))  #315 (line in Coconut source)

        if not _coconut_match_check_11:  #316 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #316 (line in Coconut source)
            if TYPE_CHECKING:  #316 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #316 (line in Coconut source)
                _coconut_match_set_name_asHtml = _coconut_sentinel  #316 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #316 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #316 (line in Coconut source)
                asHtml = _coconut_sentinel  #316 (line in Coconut source)
                name = _coconut_sentinel  #316 (line in Coconut source)
                children = _coconut_sentinel  #316 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("asHtml" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("children" in _coconut_match_kwargs)):  #316 (line in Coconut source)
                _coconut_match_set_name_asHtml = _coconut_match_args[0]  #316 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #316 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("children")  #316 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_64  #316 (line in Coconut source)
                if not _coconut_match_kwargs:  #316 (line in Coconut source)
                    _coconut_match_check_11 = True  #316 (line in Coconut source)
            if _coconut_match_check_11:  #316 (line in Coconut source)
                asHtml = _coconut_match_set_name_asHtml  #316 (line in Coconut source)
                name = _coconut_match_set_name_name  #316 (line in Coconut source)
                children = _coconut_match_set_name_children  #316 (line in Coconut source)

                return _coconut_tail_call_of(makeElement)(name, reduce(_append, map(asHtml, children), _html((), _no_markup)))  #316 (line in Coconut source)



        if _coconut_match_check_11 is False:  #307 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _term:', _coconut_match_args, _coconut_match_kwargs)  #307 (line in Coconut source)




@_coconut_tco  #319 (line in Coconut source)
def voidElement(name: str, attributes: _coconut.typing.Sequence[T.Any]=()) -> HtmlT[T.Any, Unit]:  #319 (line in Coconut source)
    """
    with (makeElementNoEnd name) :: Applicative m => [Attribute] -> HtmlT m ()
    -- (not in Haskell's module)
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(with_)(makeElementNoEnd(name), attributes)  #324 (line in Coconut source)


# Rendering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(voidElement)  #319 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def execHtmlT(m: HtmlT[T.Any, T.Any]) -> T.Any:  #330 (line in Coconut source)
    """
    execHtmlT :: Monad m => HtmlT m a -> m Builder
    -- a Data.Text.Lazy.Builder
    """  #334 (line in Coconut source)
    if TYPE_CHECKING:  #335 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(markup.build()) for [_coconut_wildcard, markup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #335 (line in Coconut source)
    else:  #335 (line in Coconut source)
        @_coconut_tco  #335 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #335 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #335 (line in Coconut source)
            _coconut_match_check_12 = False  #335 (line in Coconut source)
            if TYPE_CHECKING:  #335 (line in Coconut source)
                _coconut_match_set_name_markup = _coconut_sentinel  #335 (line in Coconut source)
                markup = _coconut_sentinel  #335 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #335 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #335 (line in Coconut source)
            if _coconut_match_args_len == 1:  #335 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #335 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_65) == 2):  #335 (line in Coconut source)
                    _coconut_match_set_name_markup = _coconut_match_temp_65[1]  #335 (line in Coconut source)
                    if not _coconut_match_kwargs:  #335 (line in Coconut source)
                        _coconut_match_check_12 = True  #335 (line in Coconut source)
            if _coconut_match_check_12:  #335 (line in Coconut source)
                markup = _coconut_match_set_name_markup  #335 (line in Coconut source)
            if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #335 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap((def ((_, markup)) => markup.build()), runHtmlT(m))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #335 (line in Coconut source)
            if _coconut_match_check_12 is False:  #335 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap((def ((_, markup)) => markup.build()), runHtmlT(m))', _coconut_match_args, _coconut_match_kwargs)  #335 (line in Coconut source)
            return _coconut_tail_call_of(markup.build)()  #335 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([(markup.build()) for [_coconut_wildcard, markup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), runHtmlT(m))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execHtmlT)  #330 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def evalHtmlT(m: HtmlT[T.Any, T.Any]) -> T.Any:  #338 (line in Coconut source)
    """
    evalHtmlT :: Monad m => HtmlT m a -> m a
    -- the result, without the HTML
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), runHtmlT(m))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalHtmlT)  #338 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def renderText(html: Html[T.Any]) -> str:  #346 (line in Coconut source)
    """
    renderText :: Html a -> Text
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(renderTextT(html))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderText)  #346 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def renderBS(html: Html[T.Any]) -> bytes:  #353 (line in Coconut source)
    """
    renderBS :: Html a -> ByteString
    -- in UTF-8
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(renderText(html).encode)()  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBS)  #353 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def renderTextT(m: HtmlT[T.Any, T.Any]) -> T.Any:  #361 (line in Coconut source)
    """
    renderTextT :: Monad m => HtmlT m a -> m Text
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(toLazyText, execHtmlT(toHtml(m)))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTextT)  #361 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def renderBST(m: HtmlT[T.Any, T.Any]) -> T.Any:  #368 (line in Coconut source)
    """
    renderBST :: Monad m => HtmlT m a -> m ByteString
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")), renderTextT(m))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBST)  #368 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def renderToFile(path: str, html: Html[T.Any]) -> IO[Unit]:  #375 (line in Coconut source)
    """
    renderToFile :: FilePath -> Html a -> IO ()
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, renderBS(html))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderToFile)  #375 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #382 (line in Coconut source)

@_coconut_tco  #382 (line in Coconut source)
def relaxHtmlT(html: Html[_coconut_typevar_A_5]) -> HtmlT[T.Any, _coconut_typevar_A_5]:  #382 (line in Coconut source)
    """
    relaxHtmlT :: Monad m => HtmlT Identity a -> HtmlT m a
    -- HTML with no effects, for use in any monad (HTML that was made without
    --  any needs no conversion here)
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(html.__hoist__)(_coconut_base_compose(runIdentity, (pure, 0, False)))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relaxHtmlT)  #382 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def commuteHtmlT(m: HtmlT[T.Any, T.Any]) -> T.Any:  #391 (line in Coconut source)
    """
    commuteHtmlT :: (Functor m, Monad n) => HtmlT m a -> m (HtmlT n a)
    -- does the effects, giving the HTML
    """  #395 (line in Coconut source)
    if TYPE_CHECKING:  #396 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_html(x, markup)) for [x, markup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #396 (line in Coconut source)
    else:  #396 (line in Coconut source)
        @_coconut_tco  #396 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #396 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #396 (line in Coconut source)
            _coconut_match_check_13 = False  #396 (line in Coconut source)
            if TYPE_CHECKING:  #396 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #396 (line in Coconut source)
                _coconut_match_set_name_markup = _coconut_sentinel  #396 (line in Coconut source)
                x = _coconut_sentinel  #396 (line in Coconut source)
                markup = _coconut_sentinel  #396 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #396 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #396 (line in Coconut source)
            if _coconut_match_args_len == 1:  #396 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #396 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list) or _coconut.isinstance(_coconut_match_temp_66, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_66) == 2):  #396 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_66[0]  #396 (line in Coconut source)
                    _coconut_match_set_name_markup = _coconut_match_temp_66[1]  #396 (line in Coconut source)
                    if not _coconut_match_kwargs:  #396 (line in Coconut source)
                        _coconut_match_check_13 = True  #396 (line in Coconut source)
            if _coconut_match_check_13:  #396 (line in Coconut source)
                x = _coconut_match_set_name_x  #396 (line in Coconut source)
                markup = _coconut_match_set_name_markup  #396 (line in Coconut source)
            if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_66, _coconut.str_like_types)):  #396 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap((def ((x, markup)) => _html(x, markup)), runHtmlT(m))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #396 (line in Coconut source)
            if _coconut_match_check_13 is False:  #396 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap((def ((x, markup)) => _html(x, markup)), runHtmlT(m))', _coconut_match_args, _coconut_match_kwargs)  #396 (line in Coconut source)
            return _coconut_tail_call_of(_html)(x, markup)  #396 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([(_html(x, markup)) for [x, markup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), runHtmlT(m))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commuteHtmlT)  #391 (line in Coconut source)


__all__ = [  #399 (line in Coconut source)
    "Html",  #400 (line in Coconut source)
    "Attribute",  #401 (line in Coconut source)
    "HtmlT",  #402 (line in Coconut source)
    "asHtmlT",  #403 (line in Coconut source)
    "runHtmlT",  #404 (line in Coconut source)
    "ToHtml",  #405 (line in Coconut source)
    "toHtml",  #406 (line in Coconut source)
    "toHtmlRaw",  #407 (line in Coconut source)
    "makeAttribute",  #408 (line in Coconut source)
    "makeElement",  #409 (line in Coconut source)
    "makeElementNoEnd",  #410 (line in Coconut source)
    "makeXmlElementNoEnd",  #411 (line in Coconut source)
    "with_",  #412 (line in Coconut source)
    "term",  #413 (line in Coconut source)
    "termWith",  #414 (line in Coconut source)
    "termRaw",  #415 (line in Coconut source)
    "termRawWith",  #416 (line in Coconut source)
    "voidElement",  #417 (line in Coconut source)
    "execHtmlT",  #418 (line in Coconut source)
    "evalHtmlT",  #419 (line in Coconut source)
    "renderText",  #420 (line in Coconut source)
    "renderBS",  #421 (line in Coconut source)
    "renderTextT",  #422 (line in Coconut source)
    "renderBST",  #423 (line in Coconut source)
    "renderToFile",  #424 (line in Coconut source)
    "relaxHtmlT",  #425 (line in Coconut source)
    "commuteHtmlT"]  #426 (line in Coconut source)
