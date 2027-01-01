#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdeb77f5f

# Compiled with Coconut version 3.4.0-post_dev142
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.builder import Rope  #18 (line in Coconut source)
from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import Mempty  #19 (line in Coconut source)
from prelude.base.classes import Monadic  #19 (line in Coconut source)
from prelude.base.classes import Pure  #19 (line in Coconut source)
from prelude.base.classes import asActionOf  #19 (line in Coconut source)
from prelude.base.classes import noInstance  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.classes import seqM  #19 (line in Coconut source)
from prelude.base.instances import defines  #29 (line in Coconut source)
from prelude.base.instances import method  #29 (line in Coconut source)
from prelude.base.io import IO  #30 (line in Coconut source)
from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import Just  #31 (line in Coconut source)
from prelude.base.types import Unit  #31 (line in Coconut source)
from prelude.base.types import error  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  #32 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import censor  #32 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import mapWriterT  #32 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #32 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #33 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #34 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #34 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import Builder  #35 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import fromText  #35 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import toLazyText  #35 (line in Coconut source)


# What HTML is made of:


class Attribute(_coconut.NamedTuple("Attribute", [("name", 'str'), ("value", 'str')])):  #41 (line in Coconut source)
    """
    data Attribute = Attribute !Text !Text
    """  #44 (line in Coconut source)


    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('name', 'value')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        name: str  #41 (line in Coconut source)
        value: str  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #41 (line in Coconut source)

class _Raw(_coconut.NamedTuple("_Raw", [("text", 'str')])):  #47 (line in Coconut source)
    """HTML that attributes can't be added to, like text."""  #48 (line in Coconut source)


    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('text',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        text: str  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #47 (line in Coconut source)

class _Tag(_coconut.NamedTuple("_Tag", [("name", 'str'), ("attributes", 'T.Tuple[Attribute, ...]'), ("end", 'str'), ("rest", 'Builder')])):  #51 (line in Coconut source)
    """An element: end is what ends its start tag, and rest is everything after that."""  #52 (line in Coconut source)


    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('name', 'attributes', 'end', 'rest')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        name: str  #51 (line in Coconut source)
        attributes: T.Tuple[Attribute, ...]  #51 (line in Coconut source)
        end: str  #51 (line in Coconut source)
        rest: Builder  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attributes, end, rest,) = _coconut.data_field_getters(4)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attributes', 'end', 'rest'))  #51 (line in Coconut source)

class _Markup(Rope):  #55 (line in Coconut source)
    """A Rope of _Raws and _Tags, whose outermost elements can still be given more attributes."""  #56 (line in Coconut source)
    _empty = _Raw("")  #57 (line in Coconut source)

    @_coconut_tco  #59 (line in Coconut source)
    def build(self) -> T.Any:  #59 (line in Coconut source)
        return _coconut_tail_call_of(_render)(self)  #59 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #59 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #59 (line in Coconut source)

_no_markup = _Markup(_Raw(""))  #62 (line in Coconut source)
_escapes = str.maketrans(  #63 (line in Coconut source)
    {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"})  #64 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _render(markup: _Markup) -> Builder:  #68 (line in Coconut source)
    return _coconut_tail_call_of(Builder)(  #68 (line in Coconut source)
        "".join(flatten(map(_render_piece, markup.chunks()))))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #68 (line in Coconut source)


if TYPE_CHECKING:  #73 (line in Coconut source)
    def _render_piece(piece: _coconut.typing.Union[_Raw, _Tag]) -> _coconut.typing.Iterable[str]:  #73 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #73 (line in Coconut source)
            if _coconut.isinstance(piece, _Raw) or _coconut.isinstance(piece, _Tag):  #73 (line in Coconut source)
                pass  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(piece)  #73 (line in Coconut source)
        if _coconut.isinstance(piece, _Raw):  #75 (line in Coconut source)
            text = piece.text  #75 (line in Coconut source)
            return [text,]  #75 (line in Coconut source)
        if _coconut.isinstance(piece, _Tag):  #76 (line in Coconut source)
            name = piece.name  #76 (line in Coconut source)
            attributes = piece.attributes  #76 (line in Coconut source)
            end = piece.end  #76 (line in Coconut source)
            rest = piece.rest  #76 (line in Coconut source)
            return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: ["<", name, *map(_render_attribute, _merged(attributes)), end], lambda: rest.chunks())))  #77 (line in Coconut source)


        raise _coconut.NotImplementedError  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    @_coconut_match_params('1 piece', {"piece": '_coconut.typing.Union[_Raw, _Tag]', "return": '_coconut.typing.Iterable[str]'})  #73 (line in Coconut source)
    def _render_piece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Raw):  #75 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Raw and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, _Raw, '_Raw', 1)  #75 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_1[0]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                text = _coconut_match_set_name_text  #75 (line in Coconut source)

                return [text,]  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _Tag):  #76 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Tag and _coconut.len(_coconut_match_temp_2) == 4 else _coconut_match_data_fields(_coconut_match_temp_2, _Tag, '_Tag', 4)  #76 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[0]  #76 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_3[1]  #76 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_3[2]  #76 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_3[3]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                name = _coconut_match_set_name_name  #76 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #76 (line in Coconut source)
                end = _coconut_match_set_name_end  #76 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #76 (line in Coconut source)

                return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: ["<", name, *map(_render_attribute, _merged(attributes)), end], lambda: rest.chunks())))  #77 (line in Coconut source)



        if _coconut_match_check_0 is False:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_piece', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




if TYPE_CHECKING:  #80 (line in Coconut source)
    def _render_attribute(attribute: Attribute) -> str:  #80 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #80 (line in Coconut source)
            if _coconut.isinstance(attribute, Attribute):  #80 (line in Coconut source)
                pass  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                _coconut.match_must_be_total(attribute)  #80 (line in Coconut source)
        if _coconut.isinstance(attribute, Attribute) and attribute.value == "":  #82 (line in Coconut source)
            _coconut_case_name_0 = attribute.name  #82 (line in Coconut source)
            return " " + _coconut_case_name_0  #82 (line in Coconut source)
        if _coconut.isinstance(attribute, Attribute):  #83 (line in Coconut source)
            _coconut_case_name_1 = attribute.name  #83 (line in Coconut source)
            value = attribute.value  #83 (line in Coconut source)
            return f' {_coconut_case_name_1}="{value.translate(_escapes)}"'  #83 (line in Coconut source)


        raise _coconut.NotImplementedError  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    @_coconut_match_params('1 attribute', {"attribute": 'Attribute', "return": 'str'})  #80 (line in Coconut source)
    def _render_attribute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        if not _coconut_match_check_1:  #82 (line in Coconut source)
            if not TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Attribute)) if _coconut_match_args_len == 1 else False  #82 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #82 (line in Coconut source)
                if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #82 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Attribute)):  #82 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Attribute and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, Attribute, 'Attribute', 2)  #82 (line in Coconut source)
                        if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[1] == ""):  #82 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_5[0]  #82 (line in Coconut source)
                            if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                _coconut_match_check_1 = True  #82 (line in Coconut source)
                if _coconut_match_check_1:  #82 (line in Coconut source)
                    name = _coconut_match_set_name_name  #82 (line in Coconut source)

                    return " " + name  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #83 (line in Coconut source)
                if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #83 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, Attribute)):  #83 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Attribute and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, Attribute, 'Attribute', 2)  #83 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #83 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_7[0]  #83 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_7[1]  #83 (line in Coconut source)
                            if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                _coconut_match_check_1 = True  #83 (line in Coconut source)
                if _coconut_match_check_1:  #83 (line in Coconut source)
                    name = _coconut_match_set_name_name  #83 (line in Coconut source)
                    value = _coconut_match_set_name_value  #83 (line in Coconut source)

                    return f' {name}="{value.translate(_escapes)}"'  #83 (line in Coconut source)



        if _coconut_match_check_1 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_attribute', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




def _merged(attributes: T.Tuple[Attribute, ...]) -> _coconut.typing.Sequence[Attribute]:  #86 (line in Coconut source)
    """Attributes, where the values of any with the same name are joined."""  #87 (line in Coconut source)
    return [  #88 (line in Coconut source)
        Attribute(name, "".join(values))  #89 (line in Coconut source)
        for name, values in collectby(((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name")), attributes, ((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value"))).items()]  #90 (line in Coconut source)


# HtmlT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #86 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #97 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #97 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #106 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #108 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #112 (line in Coconut source)
if TYPE_CHECKING:  #97 (line in Coconut source)
    class _coconut_data_fields_HtmlT(_coconut.typing.Tuple['WriterT', '_coconut.typing.Optional[Attribute]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #97 (line in Coconut source)
        __match_args__ = ('writer', 'attribute')  #97 (line in Coconut source)
        def __new__(cls, writer: 'WriterT', attribute: '_coconut.typing.Optional[Attribute]') -> 'HtmlT[_coconut.typing.Any, _coconut.typing.Any]':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def writer(self) -> 'WriterT':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def attribute(self) -> '_coconut.typing.Optional[Attribute]':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    class _coconut_data_fields_HtmlT(_coconut.NamedTuple("HtmlT", [("writer", 'WriterT'), ("attribute", '_coconut.typing.Optional[Attribute]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #97 (line in Coconut source)
        __slots__ = ()  #97 (line in Coconut source)
class HtmlT(_coconut_data_fields_HtmlT[_coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #97 (line in Coconut source)
    """
    newtype HtmlT m a = HtmlT {runHtmlT :: m (Seq Attribute -> Builder, a)}
    -- HTML from the monad m, with a result; a Monad, Monoid, MonadTrans, and
    --  MonadIO, and get, ask, catch, etc. work in it if they do in m.
    --  attribute is what this is as an attribute, for the elements that are
    --  attributes too, such as title_("Home")
    """  #104 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('writer', 'attribute')  #97 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #97 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #97 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        writer: WriterT  #97 (line in Coconut source)
        attribute: _coconut.typing.Optional[Attribute]  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (writer, attribute,) = _coconut.data_field_getters(2)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #97 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #97 (line in Coconut source)
        __iter_getitem__ = None  #97 (line in Coconut source)
    def __new__(cls, writer: WriterT, attribute: _coconut.typing.Optional[Attribute]=None) -> 'HtmlT[_coconut.typing.Any, _coconut.typing.Any]':  #97 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (writer, attribute))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #97 (line in Coconut source)
        _field_defaults = {"attribute": __new__.__defaults__[0]}  #97 (line in Coconut source)

    @staticmethod  #105 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> HtmlT[T.Any, _coconut_typevar_B_0]:  #106 (line in Coconut source)
        return _coconut_tail_call_of(_html)(x, _no_markup)  #106 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> HtmlT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #108 (line in Coconut source)
        return HtmlT(  #108 (line in Coconut source)
            self.writer.__fmap__(func))  #109 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], HtmlT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> HtmlT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #112 (line in Coconut source)
        return HtmlT(  #112 (line in Coconut source)
            self.writer.__bind__(lambda x: asHtmlT(func(x)).writer))  #113 (line in Coconut source)


    @_coconut_tco  #116 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> HtmlT[T.Any, T.Any]:  #116 (line in Coconut source)
        return _coconut_tail_call_of(_append)(  #116 (line in Coconut source)
            self, toHtml(other))  #117 (line in Coconut source)


    @staticmethod  #120 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def __mempty__() -> HtmlT[T.Any, Unit]:  #121 (line in Coconut source)
        return _coconut_tail_call_of(_html)((), _no_markup)  #121 (line in Coconut source)


    @staticmethod  #123 (line in Coconut source)
    def __fail__(msg: str) -> HtmlT[T.Any, T.Any]:  #124 (line in Coconut source)
        return HtmlT(WriterT.__fail__(msg))  #124 (line in Coconut source)


    @staticmethod  #126 (line in Coconut source)
    def __lift__(m: T.Any) -> HtmlT[T.Any, T.Any]:  #127 (line in Coconut source)
        return HtmlT(WriterT.__lift__(m))  #127 (line in Coconut source)


    @staticmethod  #129 (line in Coconut source)
    def __liftIO__(io: T.Any) -> HtmlT[T.Any, T.Any]:  #130 (line in Coconut source)
        return HtmlT(WriterT.__liftIO__(io))  #130 (line in Coconut source)


    @staticmethod  #132 (line in Coconut source)
    def __controlT__(func: T.Any) -> HtmlT[T.Any, T.Any]:  #133 (line in Coconut source)
        return HtmlT(WriterT(func(runHtmlT)))  #133 (line in Coconut source)


    @staticmethod  #135 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def __resultT__(state: (_coconut.typing.Tuple[T.Any, _Markup])) -> Maybe[T.Any]:  #136 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state[0])  #136 (line in Coconut source)


    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> HtmlT[_coconut_typevar_M_0, _coconut_typevar_A_0]:  #138 (line in Coconut source)
        return HtmlT(  #138 (line in Coconut source)
            mapWriterT(nat, self.writer))  #139 (line in Coconut source)


    @_coconut_tco  #142 (line in Coconut source)
    def __show__(self) -> str:  #142 (line in Coconut source)
        return _coconut_tail_call_of(renderText)(T.cast(T.Any, self))  #142 (line in Coconut source)


    @_coconut_tco  #144 (line in Coconut source)
    def __repr__(self) -> str:  #144 (line in Coconut source)
        """The HTML, if it doesn't need another monad's effects."""  #145 (line in Coconut source)
        _coconut_case_match_to_0 = self.writer.action  #146 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #147 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #147 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #147 (line in Coconut source)
                _coconut_case_match_check_0 = True  #147 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
            return _coconut_tail_call_of(renderText)(T.cast(T.Any, self))  #147 (line in Coconut source)
        return "<HtmlT>"  #148 (line in Coconut source)


    #: type Html = HtmlT Identity

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('writer', 'attribute'))  #148 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #152 (line in Coconut source)
if TYPE_CHECKING:  #152 (line in Coconut source)
    Html = _coconut.TypeAliasType("Html", 'HtmlT[Identity, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    Html = _coconut_type_alias('Html', 'HtmlT[Identity, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #152 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #155 (line in Coconut source)

def _html(x: _coconut_typevar_A_2, markup: _Markup) -> HtmlT[T.Any, _coconut_typevar_A_2]:  #155 (line in Coconut source)
    return HtmlT(  #155 (line in Coconut source)
        WriterT(Pure((x, markup))))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html)  #155 (line in Coconut source)


if TYPE_CHECKING:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def _append(m: HtmlT[T.Any, T.Any], n: HtmlT[T.Any, T.Any]) -> HtmlT[T.Any, T.Any]:  #160 (line in Coconut source)
        """(>>), in constant time for HTML with no effects."""  #160 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, WriterT, 'WriterT', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        _coconut_case_item_0 = m  #163 (line in Coconut source)
        _coconut_case_item_1 = n  #163 (line in Coconut source)
        if _coconut.bool():  #163 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, HtmlT)  #163 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0.writer, WriterT)  #163 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(WriterT)(_coconut_case_item_0.writer))[0]  #163 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Pure)  #163 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Pure)(_coconut_case_item_2))[0]  #163 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #163 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #163 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, HtmlT)  #163 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1.writer, WriterT)  #163 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(WriterT)(_coconut_case_item_1.writer))[0]  #163 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Pure)  #163 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(Pure)(_coconut_case_item_4))[0]  #163 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #163 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #163 (line in Coconut source)
            above = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #163 (line in Coconut source)
            x = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #163 (line in Coconut source)
            below = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #163 (line in Coconut source)
            return _html(x, above.__mappend__(below))  #166 (line in Coconut source)
        return seqM(m, n)  #167 (line in Coconut source)


else:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    @_coconut_match_params('0 m, n', {"m": 'HtmlT[T.Any, T.Any]', "n": 'HtmlT[T.Any, T.Any]', "return": 'HtmlT[T.Any, T.Any]'})  #160 (line in Coconut source)
    def _append(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)
        """(>>), in constant time for HTML with no effects."""  #160 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
        if not _coconut_match_check_2:  #163 (line in Coconut source)
            if _coconut_match_args_len == 2:  #163 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #163 (line in Coconut source)
                if (  #163 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_9, HtmlT)) and (_coconut.isinstance(_coconut_match_temp_10, HtmlT)):  #164 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_9, HtmlT, 'HtmlT', 2)  #163 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_10, HtmlT, 'HtmlT', 2)  #163 (line in Coconut source)
                    if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_12 is not None):  #163 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11[0]  #163 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12[0]  #163 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_13, WriterT if TYPE_CHECKING or _coconut_type(WriterT) is _coconut_type else _coconut_checkable(WriterT))) and (_coconut.isinstance(_coconut_match_temp_14, WriterT if TYPE_CHECKING or _coconut_type(WriterT) is _coconut_type else _coconut_checkable(WriterT))):  #163 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, WriterT, 'WriterT', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, WriterT, 'WriterT', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                            if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #163 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_temp_15[0]  #163 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_temp_16[0]  #163 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_17, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))) and (_coconut.isinstance(_coconut_match_temp_18, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure))):  #163 (line in Coconut source)
                                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                                    if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #163 (line in Coconut source)
                                        _coconut_match_temp_21 = _coconut_match_temp_19[0]  #163 (line in Coconut source)
                                        _coconut_match_temp_22 = _coconut_match_temp_20[0]  #163 (line in Coconut source)
                                        if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2) and ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 2):  #163 (line in Coconut source)
                                            _coconut_match_set_name_above = _coconut_match_temp_21[1]  #163 (line in Coconut source)
                                            _coconut_match_set_name_x = _coconut_match_temp_22[0]  #163 (line in Coconut source)
                                            _coconut_match_set_name_below = _coconut_match_temp_22[1]  #163 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #163 (line in Coconut source)
                                                _coconut_match_check_2 = True  #163 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #163 (line in Coconut source)
                                        _coconut_match_check_2 = None  #163 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_17, Pure, 'Pure', 1, ())  #163 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #163 (line in Coconut source)
                                _coconut_match_check_2 = None  #163 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_13, WriterT, 'WriterT', 1, ())  #163 (line in Coconut source)
            if _coconut_match_check_2:  #163 (line in Coconut source)
                above = _coconut_match_set_name_above  #163 (line in Coconut source)
                x = _coconut_match_set_name_x  #163 (line in Coconut source)
                below = _coconut_match_set_name_below  #163 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #163 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(HtmlT(WriterT(Pure((_, above))), _), HtmlT(WriterT(Pure((x, below))), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #163 (line in Coconut source)

                return _coconut_tail_call_of(_html)(x, above.__mappend__(below))  #166 (line in Coconut source)

        if not _coconut_match_check_2:  #167 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #167 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #167 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_23  #167 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_24  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_2 = True  #167 (line in Coconut source)
            if _coconut_match_check_2:  #167 (line in Coconut source)
                m = _coconut_match_set_name_m  #167 (line in Coconut source)
                n = _coconut_match_set_name_n  #167 (line in Coconut source)

                return _coconut_tail_call_of(seqM)(m, n)  #167 (line in Coconut source)



        if not _coconut_match_check_2:  #160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _append', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #160 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def asHtmlT(m: HtmlT[T.Any, _coconut_typevar_A_3]) -> HtmlT[T.Any, _coconut_typevar_A_3]:  #170 (line in Coconut source)
    """
    asHtmlT :: HtmlT m a -> HtmlT m a
    -- resolves placeholders like pure(x), lift(m), and mempty to HtmlT
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _html(T.cast(T.Any, None), _no_markup))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asHtmlT)  #170 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def runHtmlT(m: HtmlT[T.Any, T.Any]) -> T.Any:  #178 (line in Coconut source)
    """
    runHtmlT :: HtmlT m a -> m (a, Html)
    -- (the HTML is of an abstract type, not a function; execHtmlT renders it)
    """  #182 (line in Coconut source)
    if TYPE_CHECKING:  #183 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((x, _no_markup if (isinstance)(w, Mempty) else w)) for [x, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #184 (line in Coconut source)
    else:  #183 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #183 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #183 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #183 (line in Coconut source)
                x = _coconut.unmatched  #184 (line in Coconut source)
                w = _coconut.unmatched  #184 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, w))', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_args[0]  #183 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_25) == 2)):  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, w))', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_25[0]  #183 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_25[1]  #183 (line in Coconut source)
            if _coconut_match_kwargs:  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, w))', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)
            x = _coconut_match_set_name_x  #183 (line in Coconut source)
            w = _coconut_match_set_name_w  #183 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #183 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #183 (line in Coconut source)
            return (x, _no_markup if (isinstance)(w, Mempty) else w)  #184 (line in Coconut source)

    return _coconut_tail_call_of(fmap)(  #183 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((x, _no_markup if (isinstance)(w, Mempty) else w)) for [x, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #184 (line in Coconut source)
        runWriterT(asHtmlT(m).writer))  #185 (line in Coconut source)


# Values as HTML:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runHtmlT)  #178 (line in Coconut source)


class ToHtml(T.Protocol):  #192 (line in Coconut source)
    """
    class ToHtml a where
        toHtml :: Monad m => a -> HtmlT m ()
        toHtmlRaw :: Monad m => a -> HtmlT m ()
    -- implemented by the __toHtml__() and __toHtmlRaw__() methods, for your
    --  own types; strings and ByteStrings (as UTF-8) are ToHtml too
    """  #199 (line in Coconut source)
    def __toHtml__(self) -> HtmlT[T.Any, T.Any]:  #200 (line in Coconut source)
        ...  #200 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #200 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #200 (line in Coconut source)

if TYPE_CHECKING:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def toHtml(x: T.Any) -> HtmlT[T.Any, T.Any]:  #203 (line in Coconut source)
        """
    toHtml :: (ToHtml a, Monad m) => a -> HtmlT m ()
    -- a string is escaped: toHtml("a < b") is a &lt; b
    """  #203 (line in Coconut source)

        if _coconut.isinstance(x, str):  #209 (line in Coconut source)
            _coconut_case_s_0 = x  #209 (line in Coconut source)
            return _html((), _Markup(_Raw(_coconut_case_s_0.translate(_escapes))))  #209 (line in Coconut source)
        if _coconut.isinstance(x, bytes):  #210 (line in Coconut source)
            _coconut_case_s_1 = x  #210 (line in Coconut source)
            return toHtml(_coconut_case_s_1.decode())  #210 (line in Coconut source)
        _coconut_case_x_0 = x  #211 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toHtml__"):  #211 (line in Coconut source)
            return method(_coconut_case_x_0, "__toHtml__")()  #211 (line in Coconut source)
        _coconut_case_item_6 = x  #212 (line in Coconut source)
        if _coconut.bool():  #212 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #212 (line in Coconut source)
            return noInstance("ToHtml", _coconut_case_x_1)  # (rather than None in a page; use show or str)  #213 (line in Coconut source)
        m = _coconut_sentinel  #214 (line in Coconut source)
        return asHtmlT(m)  #214 (line in Coconut source)


else:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'HtmlT[T.Any, T.Any]'})  #203 (line in Coconut source)
    def toHtml(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)
        """
    toHtml :: (ToHtml a, Monad m) => a -> HtmlT m ()
    -- a string is escaped: toHtml("a < b") is a &lt; b
    """  #203 (line in Coconut source)
        while True:  #203 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #203 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #203 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #203 (line in Coconut source)
            if not _coconut_match_check_3:  #209 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #209 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_26, str):  #209 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_26  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_3 = True  #209 (line in Coconut source)
                if _coconut_match_check_3:  #209 (line in Coconut source)
                    s = _coconut_match_set_name_s  #209 (line in Coconut source)

                    return _coconut_tail_call_of(_html)((), _Markup(_Raw(s.translate(_escapes))))  #209 (line in Coconut source)

            if not _coconut_match_check_3:  #210 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #210 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #210 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_27, bytes):  #210 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_27  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_3 = True  #210 (line in Coconut source)
                if _coconut_match_check_3:  #210 (line in Coconut source)
                    s = _coconut_match_set_name_s  #210 (line in Coconut source)

                    try:  #210 (line in Coconut source)
                        _coconut_tre_check_0 = toHtml is _coconut_recursive_func_0  #210 (line in Coconut source)
                    except _coconut.NameError:  #210 (line in Coconut source)
                        _coconut_tre_check_0 = False  #210 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #210 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (s.decode(),), {}  #210 (line in Coconut source)
                        continue  #210 (line in Coconut source)
                    else:  #210 (line in Coconut source)
                        return _coconut_tail_call_of(toHtml)(s.decode())  #210 (line in Coconut source)


            if not _coconut_match_check_3:  #211 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #211 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                        _coconut_match_check_3 = True  #211 (line in Coconut source)
                if _coconut_match_check_3:  #211 (line in Coconut source)
                    x = _coconut_match_set_name_x  #211 (line in Coconut source)
                    if (defines)(x, "__toHtml__"):  #211 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toHtml__"))()  #211 (line in Coconut source)
                    else:  #211 (line in Coconut source)
                        _coconut_match_check_3 = False  #211 (line in Coconut source)

            if not _coconut_match_check_3:  #212 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #212 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #212 (line in Coconut source)
                    if not _coconut_match_kwargs:  #212 (line in Coconut source)
                        _coconut_match_check_3 = True  #212 (line in Coconut source)
                if _coconut_match_check_3:  #212 (line in Coconut source)
                    _coconut_match_check_3 = False  #212 (line in Coconut source)
                    if not _coconut_match_check_3:  #212 (line in Coconut source)
                        if _coconut_match_temp_29 is None:  #212 (line in Coconut source)
                            _coconut_match_check_3 = True  #212 (line in Coconut source)

                    if not _coconut_match_check_3:  #212 (line in Coconut source)
                        if (_coconut.isinstance)(_coconut_match_temp_29, (int, float)):  #212 (line in Coconut source)
                            _coconut_match_check_3 = True  #212 (line in Coconut source)

                if _coconut_match_check_3:  #212 (line in Coconut source)
                    x = _coconut_match_set_name_x  #212 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("ToHtml", x)  # (rather than None in a page; use show or str)  #213 (line in Coconut source)

            if not _coconut_match_check_3:  #214 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #214 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #214 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_30  #214 (line in Coconut source)
                    if not _coconut_match_kwargs:  #214 (line in Coconut source)
                        _coconut_match_check_3 = True  #214 (line in Coconut source)
                if _coconut_match_check_3:  #214 (line in Coconut source)
                    m = _coconut_match_set_name_m  #214 (line in Coconut source)

                    return _coconut_tail_call_of(asHtmlT)(m)  #214 (line in Coconut source)



            if _coconut_match_check_3 is False:  #203 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toHtml', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)
            return None  #203 (line in Coconut source)

    _coconut_recursive_func_0 = toHtml  #203 (line in Coconut source)



if TYPE_CHECKING:  #217 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    def toHtmlRaw(x: T.Any) -> HtmlT[T.Any, T.Any]:  #217 (line in Coconut source)
        """
    toHtmlRaw :: (ToHtml a, Monad m) => a -> HtmlT m ()
    -- a string is taken to be HTML already: toHtmlRaw("<b>a</b>")
    """  #217 (line in Coconut source)

        if _coconut.isinstance(x, str):  #223 (line in Coconut source)
            _coconut_case_s_2 = x  #223 (line in Coconut source)
            return _html((), _Markup(_Raw(_coconut_case_s_2)))  #223 (line in Coconut source)
        if _coconut.isinstance(x, bytes):  #224 (line in Coconut source)
            _coconut_case_s_3 = x  #224 (line in Coconut source)
            return toHtmlRaw(_coconut_case_s_3.decode())  #224 (line in Coconut source)
        _coconut_case_x_2 = x  #225 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__toHtmlRaw__"):  #225 (line in Coconut source)
            return method(_coconut_case_x_2, "__toHtmlRaw__")()  #225 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #226 (line in Coconut source)
        return toHtml(_coconut_case_x_3)  #226 (line in Coconut source)


# Elements and attributes:


else:  #217 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'HtmlT[T.Any, T.Any]'})  #217 (line in Coconut source)
    def toHtmlRaw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)
        """
    toHtmlRaw :: (ToHtml a, Monad m) => a -> HtmlT m ()
    -- a string is taken to be HTML already: toHtmlRaw("<b>a</b>")
    """  #217 (line in Coconut source)
        while True:  #217 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #217 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #217 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #217 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #217 (line in Coconut source)
            if not _coconut_match_check_4:  #223 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #223 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #223 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_31, str):  #223 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_31  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_4 = True  #223 (line in Coconut source)
                if _coconut_match_check_4:  #223 (line in Coconut source)
                    s = _coconut_match_set_name_s  #223 (line in Coconut source)

                    return _coconut_tail_call_of(_html)((), _Markup(_Raw(s)))  #223 (line in Coconut source)

            if not _coconut_match_check_4:  #224 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #224 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #224 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_32, bytes):  #224 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_32  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_4 = True  #224 (line in Coconut source)
                if _coconut_match_check_4:  #224 (line in Coconut source)
                    s = _coconut_match_set_name_s  #224 (line in Coconut source)

                    try:  #224 (line in Coconut source)
                        _coconut_tre_check_0 = toHtmlRaw is _coconut_recursive_func_1  #224 (line in Coconut source)
                    except _coconut.NameError:  #224 (line in Coconut source)
                        _coconut_tre_check_0 = False  #224 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #224 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (s.decode(),), {}  #224 (line in Coconut source)
                        continue  #224 (line in Coconut source)
                    else:  #224 (line in Coconut source)
                        return _coconut_tail_call_of(toHtmlRaw)(s.decode())  #224 (line in Coconut source)


            if not _coconut_match_check_4:  #225 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #225 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_33  #225 (line in Coconut source)
                    if not _coconut_match_kwargs:  #225 (line in Coconut source)
                        _coconut_match_check_4 = True  #225 (line in Coconut source)
                if _coconut_match_check_4:  #225 (line in Coconut source)
                    x = _coconut_match_set_name_x  #225 (line in Coconut source)
                    if (defines)(x, "__toHtmlRaw__"):  #225 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toHtmlRaw__"))()  #225 (line in Coconut source)
                    else:  #225 (line in Coconut source)
                        _coconut_match_check_4 = False  #225 (line in Coconut source)

            if not _coconut_match_check_4:  #226 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #226 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #226 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #226 (line in Coconut source)
                    if not _coconut_match_kwargs:  #226 (line in Coconut source)
                        _coconut_match_check_4 = True  #226 (line in Coconut source)
                if _coconut_match_check_4:  #226 (line in Coconut source)
                    x = _coconut_match_set_name_x  #226 (line in Coconut source)

                    return _coconut_tail_call_of(toHtml)(x)  #226 (line in Coconut source)






            if _coconut_match_check_4 is False:  #217 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toHtmlRaw', _coconut_match_args, _coconut_match_kwargs)  #217 (line in Coconut source)
            return None  #217 (line in Coconut source)

    _coconut_recursive_func_1 = toHtmlRaw  #217 (line in Coconut source)



def makeAttribute(name: str, value: str) -> Attribute:  #232 (line in Coconut source)
    """
    makeAttribute :: Text -> Text -> Attribute
    -- an attribute with an empty value is written as just its name
    """  #236 (line in Coconut source)
    return Attribute(name, value)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAttribute)  #232 (line in Coconut source)


if TYPE_CHECKING:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    def _asAttribute(x: T.Any) -> Attribute:  #240 (line in Coconut source)

        if _coconut.isinstance(x, Attribute):  #242 (line in Coconut source)
            _coconut_case_x_4 = x  #242 (line in Coconut source)
            return _coconut_case_x_4  #242 (line in Coconut source)
        if _coconut.isinstance(x, HtmlT) and _coconut.isinstance(x.attribute, Attribute) and _coconut.bool():  #243 (line in Coconut source)
            attribute = x.attribute  #243 (line in Coconut source)
            return attribute  #243 (line in Coconut source)
        return error(  #244 (line in Coconut source)
            f"Lucid: {x!r} isn't an attribute (what's inside an element isn't in a list; use *list for that)")  #245 (line in Coconut source)


else:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Attribute'})  #240 (line in Coconut source)
    def _asAttribute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #240 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #240 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #240 (line in Coconut source)
        if not _coconut_match_check_5:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #242 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_35, Attribute):  #242 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35  #242 (line in Coconut source)
                    if not _coconut_match_kwargs:  #242 (line in Coconut source)
                        _coconut_match_check_5 = True  #242 (line in Coconut source)
            if _coconut_match_check_5:  #242 (line in Coconut source)
                x = _coconut_match_set_name_x  #242 (line in Coconut source)

                return x  #242 (line in Coconut source)

        if not _coconut_match_check_5:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #243 (line in Coconut source)
            if _coconut_match_args_len == 1:  #243 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #243 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, HtmlT):  #243 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_36, HtmlT, 'HtmlT', 2)  #243 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #243 (line in Coconut source)
                        _coconut_match_set_name_attribute = _coconut_match_temp_37[1]  #243 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_37[1]  #243 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_38, Attribute):  #243 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is Attribute and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, Attribute, 'Attribute', 2)  #243 (line in Coconut source)
                            if _coconut_match_temp_39 is not None:  #243 (line in Coconut source)
                                if not _coconut_match_kwargs:  #243 (line in Coconut source)
                                    _coconut_match_check_5 = True  #243 (line in Coconut source)
            if _coconut_match_check_5:  #243 (line in Coconut source)
                attribute = _coconut_match_set_name_attribute  #243 (line in Coconut source)

                return attribute  #243 (line in Coconut source)

        if not _coconut_match_check_5:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #244 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #244 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_40  #244 (line in Coconut source)
                if not _coconut_match_kwargs:  #244 (line in Coconut source)
                    _coconut_match_check_5 = True  #244 (line in Coconut source)
            if _coconut_match_check_5:  #244 (line in Coconut source)
                x = _coconut_match_set_name_x  #244 (line in Coconut source)

                return _coconut_tail_call_of(error)(  #244 (line in Coconut source)
                    f"Lucid: {x!r} isn't an attribute (what's inside an element isn't in a list; use *list for that)")  #245 (line in Coconut source)



        if _coconut_match_check_5 is False:  #240 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _asAttribute', _coconut_match_args, _coconut_match_kwargs)  #240 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #249 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def makeElement(name: str, children: HtmlT[T.Any, _coconut_typevar_A_4]) -> HtmlT[T.Any, _coconut_typevar_A_4]:  #249 (line in Coconut source)
    """
    makeElement :: Functor m => Text -> HtmlT m a -> HtmlT m a
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(_over_markup)(  #253 (line in Coconut source)
        lambda markup: _Markup(_Tag(name, (), ">", (_then)(markup.build(), f"</{name}>"))),  #254 (line in Coconut source)
        toHtml(children))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeElement)  #249 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def _then(builder: Builder, s: str) -> Builder:  #259 (line in Coconut source)
    return _coconut_tail_call_of(builder.__mappend__)(fromText(s))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #259 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def makeElementNoEnd(name: str) -> HtmlT[T.Any, Unit]:  #262 (line in Coconut source)
    """
    makeElementNoEnd :: Applicative m => Text -> HtmlT m ()
    -- an element that has no end tag, and nothing inside, like br
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(_html)((), _Markup(_Tag(name, (), ">", fromText(""))))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeElementNoEnd)  #262 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def makeXmlElementNoEnd(name: str) -> HtmlT[T.Any, Unit]:  #270 (line in Coconut source)
    """
    makeXmlElementNoEnd :: Applicative m => Text -> HtmlT m ()
    -- the same, but ending in />
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(_html)((), _Markup(_Tag(name, (), "/>", fromText(""))))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeXmlElementNoEnd)  #270 (line in Coconut source)


if TYPE_CHECKING:  #278 (line in Coconut source)
    @_coconut_tco  #278 (line in Coconut source)
    def _over_markup(func: _coconut.typing.Callable[[_Markup], _Markup], m: HtmlT[T.Any, T.Any]) -> HtmlT[T.Any, T.Any]:  #278 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #278 (line in Coconut source)
            if _coconut.isinstance(m, HtmlT):  #278 (line in Coconut source)
                pass  #278 (line in Coconut source)
            else:  #278 (line in Coconut source)
                _coconut.match_must_be_total(m)  #278 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, WriterT, 'WriterT', 1)  # type: _coconut_matched_fields  #280 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #280 (line in Coconut source)
        if _coconut.isinstance(m, HtmlT) and _coconut.isinstance(m.writer, WriterT) and _coconut.bool():  #280 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(WriterT)(m.writer))[0]  #280 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Pure)  #280 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(Pure)(_coconut_case_item_7))[0]  #280 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #280 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #280 (line in Coconut source)
            x = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #280 (line in Coconut source)
            markup = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #280 (line in Coconut source)
            return _html(x, func(markup))  #280 (line in Coconut source)
        if _coconut.isinstance(m, HtmlT):  #281 (line in Coconut source)
            writer = m.writer  #281 (line in Coconut source)
            return HtmlT(  #281 (line in Coconut source)
                censor(lambda w: func(_no_markup if (isinstance)(w, Mempty) else w), writer))  #282 (line in Coconut source)


        raise _coconut.NotImplementedError  #278 (line in Coconut source)
else:  #278 (line in Coconut source)
    @_coconut_tco  #278 (line in Coconut source)
    @_coconut_match_params('2 func, m', {"func": '_coconut.typing.Callable[[_Markup], _Markup]', "m": 'HtmlT[T.Any, T.Any]', "return": 'HtmlT[T.Any, T.Any]'})  #278 (line in Coconut source)
    def _over_markup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #278 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #278 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #278 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #278 (line in Coconut source)
        if not _coconut_match_check_6:  #280 (line in Coconut source)
            if not TYPE_CHECKING:  #280 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], HtmlT)) if _coconut_match_args_len == 2 else False  #280 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #280 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #280 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #280 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[1]  #280 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_41, HtmlT)):  #280 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_match_temp_41, HtmlT, 'HtmlT', 2)  #280 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #280 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_match_temp_42[0]  #280 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_43, WriterT if TYPE_CHECKING or _coconut_type(WriterT) is _coconut_type else _coconut_checkable(WriterT)):  #280 (line in Coconut source)
                                _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, WriterT, 'WriterT', 1)  # type: _coconut_matched_fields  #280 (line in Coconut source)
                                if _coconut_match_temp_44 is not None:  #280 (line in Coconut source)
                                    _coconut_match_temp_45 = _coconut_match_temp_44[0]  #280 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_45, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #280 (line in Coconut source)
                                        _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #280 (line in Coconut source)
                                        if _coconut_match_temp_46 is not None:  #280 (line in Coconut source)
                                            _coconut_match_temp_47 = _coconut_match_temp_46[0]  #280 (line in Coconut source)
                                            if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_47, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_47) == 2):  #280 (line in Coconut source)
                                                _coconut_match_set_name_x = _coconut_match_temp_47[0]  #280 (line in Coconut source)
                                                _coconut_match_set_name_markup = _coconut_match_temp_47[1]  #280 (line in Coconut source)
                                                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                                                    _coconut_match_check_6 = True  #280 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #280 (line in Coconut source)
                                            _coconut_match_check_6 = None  #280 (line in Coconut source)
                                            _coconut_match_left_out_1 = (_coconut_match_temp_45, Pure, 'Pure', 1, ())  #280 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #280 (line in Coconut source)
                                    _coconut_match_check_6 = None  #280 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_43, WriterT, 'WriterT', 1, ())  #280 (line in Coconut source)
                if _coconut_match_check_6:  #280 (line in Coconut source)
                    func = _coconut_match_set_name_func  #280 (line in Coconut source)
                    x = _coconut_match_set_name_x  #280 (line in Coconut source)
                    markup = _coconut_match_set_name_markup  #280 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #280 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, HtmlT(WriterT(Pure((x, markup))), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #280 (line in Coconut source)

                    return _coconut_tail_call_of(_html)(x, func(markup))  #280 (line in Coconut source)

        if not _coconut_match_check_6:  #281 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #281 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #281 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #281 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1]  #281 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_48, HtmlT)):  #281 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_match_temp_48, HtmlT, 'HtmlT', 2)  #281 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #281 (line in Coconut source)
                            _coconut_match_set_name_writer = _coconut_match_temp_49[0]  #281 (line in Coconut source)
                            if not _coconut_match_kwargs:  #281 (line in Coconut source)
                                _coconut_match_check_6 = True  #281 (line in Coconut source)
                if _coconut_match_check_6:  #281 (line in Coconut source)
                    func = _coconut_match_set_name_func  #281 (line in Coconut source)
                    writer = _coconut_match_set_name_writer  #281 (line in Coconut source)

                    return HtmlT(  #281 (line in Coconut source)
                        censor(lambda w: func(_no_markup if (isinstance)(w, Mempty) else w), writer))  #282 (line in Coconut source)



        if not _coconut_match_check_6:  #278 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _over_markup', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_1)  #278 (line in Coconut source)




if TYPE_CHECKING:  #286 (line in Coconut source)
    @_coconut.typing.overload  #286 (line in Coconut source)
    @_coconut_tco  #286 (line in Coconut source)
    def with_(m: HtmlT[T.Any, T.Any], attributes: _coconut.typing.Sequence[T.Any]) -> HtmlT[T.Any, T.Any]:  #286 (line in Coconut source)
        """
    with :: With a => a -> [Attribute] -> a
    -- some HTML, or a function that makes some, with more attributes on its
    --  outermost elements, e.g. with_(p_, [class_("note")]). A value for an
    --  attribute that's already there is added to the end of it
    """  #286 (line in Coconut source)

        if _coconut.isinstance(m, HtmlT):  #298 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(HtmlT[T.Any, T.Any], None)), HtmlT) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(HtmlT, None)), _coconut.typing.cast(HtmlT[T.Any, T.Any], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #298 (line in Coconut source)
            _coconut_case_m_0 = m  #298 (line in Coconut source)
            return _over_markup(  #298 (line in Coconut source)
                _coconut_partial(_add_attributes, tuple(map(_asAttribute, attributes))), _coconut_case_m_0)  #299 (line in Coconut source)
        raise _coconut.NotImplementedError  #301 (line in Coconut source)
    @_coconut.typing.overload  #286 (line in Coconut source)
    @_coconut_tco  #286 (line in Coconut source)
    def with_(func: _coconut.typing.Callable[..., HtmlT[T.Any, T.Any]], attributes: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Callable[..., HtmlT[T.Any, T.Any]]:  #286 (line in Coconut source)
        """
    with :: With a => a -> [Attribute] -> a
    -- some HTML, or a function that makes some, with more attributes on its
    --  outermost elements, e.g. with_(p_, [class_("note")]). A value for an
    --  attribute that's already there is added to the end of it
    """  #286 (line in Coconut source)

        if _coconut.isinstance(func, HtmlT):  #298 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., HtmlT[T.Any, T.Any]], None)), HtmlT) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(HtmlT, None)), _coconut.typing.cast(_coconut.typing.Callable[..., HtmlT[T.Any, T.Any]], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #298 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(HtmlT[T.Any, T.Any], None)), HtmlT) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(HtmlT[T.Any, T.Any], None)), _coconut.typing.cast(HtmlT, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #298 (line in Coconut source)
            _coconut_case_m_0 = func  #298 (line in Coconut source)
            return _over_markup(  #298 (line in Coconut source)
                _coconut_partial(_add_attributes, tuple(map(_asAttribute, attributes))), _coconut_case_m_0)  #299 (line in Coconut source)
        _coconut_case_func_0 = func  #301 (line in Coconut source)
        return _coconut_forward_compose(_coconut_case_func_0, _coconut_complex_partial(with_, {1: attributes}, 2, ()))  #301 (line in Coconut source)


    @_coconut_tco  #286 (line in Coconut source)
    def with_(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #286 (line in Coconut source)
        """
    with :: With a => a -> [Attribute] -> a
    -- some HTML, or a function that makes some, with more attributes on its
    --  outermost elements, e.g. with_(p_, [class_("note")]). A value for an
    --  attribute that's already there is added to the end of it
    """  #286 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #286 (line in Coconut source)
else:  #286 (line in Coconut source)
    @_coconut_tco  #286 (line in Coconut source)
    @_coconut_match_params(('0 m, attributes', '0 func, attributes'))  #286 (line in Coconut source)
    def with_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #286 (line in Coconut source)
        """
    with :: With a => a -> [Attribute] -> a
    -- some HTML, or a function that makes some, with more attributes on its
    --  outermost elements, e.g. with_(p_, [class_("note")]). A value for an
    --  attribute that's already there is added to the end of it
    """  #286 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #286 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #286 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #286 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #286 (line in Coconut source)
        if not _coconut_match_check_7:  #298 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #298 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("attributes" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #298 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("attributes")  #298 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_50, HtmlT):  #298 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_50  #298 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_match_temp_51  #298 (line in Coconut source)
                    if not _coconut_match_kwargs:  #298 (line in Coconut source)
                        _coconut_match_check_7 = True  #298 (line in Coconut source)
            if _coconut_match_check_7:  #298 (line in Coconut source)
                m = _coconut_match_set_name_m  #298 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #298 (line in Coconut source)

                return _coconut_tail_call_of(_over_markup)(_coconut_partial(  #298 (line in Coconut source)
                    _add_attributes, tuple(map(_asAttribute, attributes))), m)  #299 (line in Coconut source)

        if not _coconut_match_check_7:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #301 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("attributes" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #301 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("attributes")  #301 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_52  #301 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_match_temp_53  #301 (line in Coconut source)
                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                    _coconut_match_check_7 = True  #301 (line in Coconut source)
            if _coconut_match_check_7:  #301 (line in Coconut source)
                func = _coconut_match_set_name_func  #301 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #301 (line in Coconut source)

                return _coconut_forward_compose(func, _coconut_complex_partial(with_, {1: attributes}, 2, ()))  #301 (line in Coconut source)



        if _coconut_match_check_7 is False:  #286 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def with_', _coconut_match_args, _coconut_match_kwargs)  #286 (line in Coconut source)




@_coconut_tco  #304 (line in Coconut source)
def _add_attributes(attributes: T.Tuple[Attribute, ...], markup: _Markup) -> _Markup:  #304 (line in Coconut source)
    if TYPE_CHECKING:  #305 (line in Coconut source)
        def added(piece: _coconut.typing.Union[_Raw, _Tag]) -> _Markup:  #305 (line in Coconut source)

            if _coconut.isinstance(piece, _Tag):  #307 (line in Coconut source)
                name = piece.name  #307 (line in Coconut source)
                old = piece.attributes  #308 (line in Coconut source)
                end = piece.end  #307 (line in Coconut source)
                rest = piece.rest  #307 (line in Coconut source)
                return _Markup(  #307 (line in Coconut source)
                    _Tag(name, old + attributes, end, rest))  #308 (line in Coconut source)
            raw = piece  #310 (line in Coconut source)
            return _Markup(raw)  #310 (line in Coconut source)

    else:  #305 (line in Coconut source)
        @_coconut_match_params('1 piece', {"piece": '_coconut.typing.Union[_Raw, _Tag]', "return": '_Markup'}, closure={"_coconut": lambda: _coconut, "_Raw": lambda: _Raw, "_Tag": lambda: _Tag, "_Markup": lambda: _Markup})  #305 (line in Coconut source)
        def added(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #305 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #305 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #305 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #305 (line in Coconut source)
            if not _coconut_match_check_8:  #307 (line in Coconut source)
                if _coconut_match_args_len == 1:  #307 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0]  #307 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, _Tag):  #307 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is _Tag and _coconut.len(_coconut_match_temp_54) == 4 else _coconut_match_data_fields(_coconut_match_temp_54, _Tag, '_Tag', 4)  #307 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #307 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_55[0]  #307 (line in Coconut source)
                            _coconut_match_set_name_old = _coconut_match_temp_55[1]  #307 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_55[2]  #307 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_55[3]  #307 (line in Coconut source)
                            if not _coconut_match_kwargs:  #307 (line in Coconut source)
                                _coconut_match_check_8 = True  #307 (line in Coconut source)
                if _coconut_match_check_8:  #307 (line in Coconut source)
                    name = _coconut_match_set_name_name  #307 (line in Coconut source)
                    old = _coconut_match_set_name_old  #307 (line in Coconut source)
                    end = _coconut_match_set_name_end  #307 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #307 (line in Coconut source)

                    return _Markup(  #307 (line in Coconut source)
                        _Tag(name, old + attributes, end, rest))  #308 (line in Coconut source)

            if not _coconut_match_check_8:  #310 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("raw" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("raw")  #310 (line in Coconut source)
                    _coconut_match_set_name_raw = _coconut_match_temp_56  #310 (line in Coconut source)
                    if not _coconut_match_kwargs:  #310 (line in Coconut source)
                        _coconut_match_check_8 = True  #310 (line in Coconut source)
                if _coconut_match_check_8:  #310 (line in Coconut source)
                    raw = _coconut_match_set_name_raw  #310 (line in Coconut source)

                    return _Markup(raw)  #310 (line in Coconut source)


            if _coconut_match_check_8 is False:  #305 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def added', _coconut_match_args, _coconut_match_kwargs)  #305 (line in Coconut source)




    _coconut_match_to_0 = [markup._piece,]  #312 (line in Coconut source)
    _coconut_match_check_9 = False  #312 (line in Coconut source)
    if TYPE_CHECKING:  #312 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_0,)))  #312 (line in Coconut source)
        _coconut_match_set_name_piece = _coconut.unmatched  #312 (line in Coconut source)
        piece = _coconut.unmatched  #312 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_to_0) == 1):  #312 (line in Coconut source)
        _coconut_match_set_name_piece = _coconut_match_to_0[0]  #312 (line in Coconut source)
        _coconut_match_check_9 = True  #312 (line in Coconut source)
    if _coconut_match_check_9:  #312 (line in Coconut source)
        piece = _coconut_match_set_name_piece  #312 (line in Coconut source)
    if _coconut_match_check_9 and not ((_coconut.isinstance)(piece, (_Raw, _Tag))):  #312 (line in Coconut source)
        _coconut_match_check_9 = False  #312 (line in Coconut source)

    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)):  #312 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [piece] in [markup._piece] if piece `isinstance` (_Raw, _Tag):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #312 (line in Coconut source)
    if _coconut_match_check_9:  #312 (line in Coconut source)
        if TYPE_CHECKING:  #312 (line in Coconut source)
            assert (_coconut.isinstance)(piece, (_Raw, _Tag))  #312 (line in Coconut source)
        return _coconut_tail_call_of(added)(piece)  #313 (line in Coconut source)
    return reduce(  #314 (line in Coconut source)
        lambda above, below: above.__mappend__(below),  #315 (line in Coconut source)
        map(added, markup.chunks()),  #316 (line in Coconut source)
        _no_markup)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_attributes)  #304 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def term(name: str, *args: T.Any) -> HtmlT[T.Any, T.Any]:  #321 (line in Coconut source)
    """
    term :: Term arg result => Text -> arg -> result
    -- an element with some attributes, if the first argument is a list, and
    --  whatever is in the other arguments inside (Haskell's takes one); its
    --  result is that of the last. term("title", "Home") is also an attribute,
    --  if it's used as one
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(termWith)(name, [], *args)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(term)  #321 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def termWith(name: str, attributes: _coconut.typing.Sequence[T.Any], *args: T.Any) -> HtmlT[T.Any, T.Any]:  #332 (line in Coconut source)
    """
    termWith :: Term arg result => Text -> [Attribute] -> arg -> result
    -- term, with some attributes that come before the ones it's given
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(_term)(toHtml, name, attributes, args)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(termWith)  #332 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def termRaw(name: str, *args: T.Any) -> HtmlT[T.Any, T.Any]:  #340 (line in Coconut source)
    """
    termRaw :: TermRaw arg result => Text -> arg -> result
    -- term, for strings that shouldn't be escaped, as in script and style
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(termRawWith)(name, [], *args)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(termRaw)  #340 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def termRawWith(name: str, attributes: _coconut.typing.Sequence[T.Any], *args: T.Any) -> HtmlT[T.Any, T.Any]:  #348 (line in Coconut source)
    """
    termRawWith :: TermRaw arg result => Text -> [Attribute] -> arg -> result
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(_term)(toHtmlRaw, name, attributes, args)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(termRawWith)  #348 (line in Coconut source)


if TYPE_CHECKING:  #355 (line in Coconut source)
    @_coconut_tco  #355 (line in Coconut source)
    def _term(asHtml: _coconut.typing.Callable[[T.Any], HtmlT[T.Any, T.Any]], name: str, before: _coconut.typing.Sequence[T.Any], args: T.Tuple[T.Any, ...]) -> HtmlT[T.Any, T.Any]:  #355 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #364 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) >= 1 and _coconut.bool():  #364 (line in Coconut source)
            _coconut_case_item_9 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #364 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, list)  #364 (line in Coconut source)
            attributes = _coconut_case_item_9  #364 (line in Coconut source)
            _coconut_case_children_0 = _coconut.tuple(args)[1:]  #364 (line in Coconut source)
            return with_(_term(asHtml, name, [], _coconut_case_children_0), [*before, *attributes])  #365 (line in Coconut source)
        _coconut_case_children_1 = _coconut_sentinel  #366 (line in Coconut source)
        if before:  #366 (line in Coconut source)
            return with_(  #366 (line in Coconut source)
                _term(asHtml, name, [], _coconut_case_children_1), before)  #367 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #369 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) == 1 and _coconut.bool():  #369 (line in Coconut source)
            _coconut_case_item_10 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #369 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, str)  #369 (line in Coconut source)
            text = _coconut_case_item_10  #369 (line in Coconut source)
            return (lambda m: HtmlT(m.writer, Attribute(name, text)))(makeElement(name, asHtml(text)))  #370 (line in Coconut source)
        _coconut_case_children_2 = _coconut_sentinel  #371 (line in Coconut source)
        return makeElement(  #371 (line in Coconut source)
            name, reduce(_append, map(asHtml, _coconut_case_children_2), _html((), _no_markup)))  #372 (line in Coconut source)


else:  #355 (line in Coconut source)
    @_coconut_tco  #355 (line in Coconut source)
    @_coconut_match_params('4 asHtml, name, before, args', {"asHtml": '_coconut.typing.Callable[[T.Any], HtmlT[T.Any, T.Any]]', "name": 'str', "before": '_coconut.typing.Sequence[T.Any]', "args": 'T.Tuple[T.Any, ...]', "return": 'HtmlT[T.Any, T.Any]'})  #355 (line in Coconut source)
    def _term(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #355 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #355 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #355 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #355 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #355 (line in Coconut source)
        if not _coconut_match_check_10:  #364 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("asHtml" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ("before" not in _coconut_match_kwargs):  #364 (line in Coconut source)
                _coconut_match_set_name_asHtml = _coconut_match_args[0]  #364 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #364 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[2]  #364 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[3]  #364 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_57, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_57) >= 1) and ((_coconut.isinstance)(_coconut_match_temp_57[0], list)):  #364 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_match_temp_57[0]  #364 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut.tuple(_coconut_match_temp_57)[1:]  #364 (line in Coconut source)
                    _coconut_match_set_name_children = _coconut_match_temp_58  #364 (line in Coconut source)
                    if not _coconut_match_kwargs:  #364 (line in Coconut source)
                        _coconut_match_check_10 = True  #364 (line in Coconut source)
            if _coconut_match_check_10:  #364 (line in Coconut source)
                asHtml = _coconut_match_set_name_asHtml  #364 (line in Coconut source)
                name = _coconut_match_set_name_name  #364 (line in Coconut source)
                before = _coconut_match_set_name_before  #364 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #364 (line in Coconut source)
                children = _coconut_match_set_name_children  #364 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #364 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(asHtml, name, before, (attributes `isinstance` list,) + children)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #364 (line in Coconut source)

                return _coconut_tail_call_of(with_)(_term(asHtml, name, [], children), [*before, *attributes])  #365 (line in Coconut source)

        if not _coconut_match_check_10:  #366 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #366 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("asHtml" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("children" in _coconut_match_kwargs)):  #366 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("asHtml")  #366 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #366 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("before")  #366 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("children")  #366 (line in Coconut source)
                _coconut_match_set_name_asHtml = _coconut_match_temp_59  #366 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_60  #366 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_61  #366 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_62  #366 (line in Coconut source)
                if not _coconut_match_kwargs:  #366 (line in Coconut source)
                    _coconut_match_check_10 = True  #366 (line in Coconut source)
            if _coconut_match_check_10:  #366 (line in Coconut source)
                asHtml = _coconut_match_set_name_asHtml  #366 (line in Coconut source)
                name = _coconut_match_set_name_name  #366 (line in Coconut source)
                before = _coconut_match_set_name_before  #366 (line in Coconut source)
                children = _coconut_match_set_name_children  #366 (line in Coconut source)
                if before:  #366 (line in Coconut source)

                    return _coconut_tail_call_of(with_)(  #366 (line in Coconut source)
                        _term(asHtml, name, [], children), before)  #367 (line in Coconut source)
                else:  #366 (line in Coconut source)
                    _coconut_match_check_10 = False  #366 (line in Coconut source)

        if not _coconut_match_check_10:  #369 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #369 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("asHtml" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #369 (line in Coconut source)
                _coconut_match_set_name_asHtml = _coconut_match_args[0]  #369 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #369 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[3]  #369 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list) or _coconut.isinstance(_coconut_match_temp_63, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_63, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_63) == 1) and ((_coconut.isinstance)(_coconut_match_temp_63[0], str)):  #369 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_63[0]  #369 (line in Coconut source)
                    if not _coconut_match_kwargs:  #369 (line in Coconut source)
                        _coconut_match_check_10 = True  #369 (line in Coconut source)
            if _coconut_match_check_10:  #369 (line in Coconut source)
                asHtml = _coconut_match_set_name_asHtml  #369 (line in Coconut source)
                name = _coconut_match_set_name_name  #369 (line in Coconut source)
                text = _coconut_match_set_name_text  #369 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_63, _coconut.str_like_types)):  #369 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(asHtml, name, _, (text `isinstance` str,))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #369 (line in Coconut source)

                return (lambda m: HtmlT(m.writer, Attribute(name, text)))(makeElement(name, asHtml(text)))  #370 (line in Coconut source)

        if not _coconut_match_check_10:  #371 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #371 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("asHtml" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("children" in _coconut_match_kwargs)):  #371 (line in Coconut source)
                _coconut_match_set_name_asHtml = _coconut_match_args[0]  #371 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #371 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("children")  #371 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_64  #371 (line in Coconut source)
                if not _coconut_match_kwargs:  #371 (line in Coconut source)
                    _coconut_match_check_10 = True  #371 (line in Coconut source)
            if _coconut_match_check_10:  #371 (line in Coconut source)
                asHtml = _coconut_match_set_name_asHtml  #371 (line in Coconut source)
                name = _coconut_match_set_name_name  #371 (line in Coconut source)
                children = _coconut_match_set_name_children  #371 (line in Coconut source)

                return _coconut_tail_call_of(makeElement)(  #371 (line in Coconut source)
                    name, reduce(_append, map(asHtml, children), _html((), _no_markup)))  #372 (line in Coconut source)



        if _coconut_match_check_10 is False:  #355 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _term', _coconut_match_args, _coconut_match_kwargs)  #355 (line in Coconut source)




@_coconut_tco  #376 (line in Coconut source)
def voidElement(name: str, attributes: _coconut.typing.Sequence[T.Any]=()) -> HtmlT[T.Any, Unit]:  #376 (line in Coconut source)
    """
    with (makeElementNoEnd name) :: Applicative m => [Attribute] -> HtmlT m ()
    -- (not in Haskell's module)
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(with_)(makeElementNoEnd(name), attributes)  #381 (line in Coconut source)


# Rendering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(voidElement)  #376 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def execHtmlT(m: HtmlT[T.Any, T.Any]) -> T.Any:  #387 (line in Coconut source)
    """
    execHtmlT :: Monad m => HtmlT m a -> m Builder
    -- a Data.Text.Lazy.Builder
    """  #391 (line in Coconut source)
    if TYPE_CHECKING:  #392 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(markup.build()) for [_coconut_wildcard, markup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #392 (line in Coconut source)
    else:  #392 (line in Coconut source)
        @_coconut_tco  #392 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #392 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #392 (line in Coconut source)
            if TYPE_CHECKING:  #392 (line in Coconut source)
                _coconut_match_set_name_markup = _coconut.unmatched  #392 (line in Coconut source)
                markup = _coconut.unmatched  #392 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #392 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #392 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #392 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, markup))', _coconut_match_args, _coconut_match_kwargs)  #392 (line in Coconut source)
            _coconut_match_temp_65 = _coconut_match_args[0]  #392 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_65, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_65) == 2)):  #392 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, markup))', _coconut_match_args, _coconut_match_kwargs)  #392 (line in Coconut source)
            _coconut_match_set_name_markup = _coconut_match_temp_65[1]  #392 (line in Coconut source)
            if _coconut_match_kwargs:  #392 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, markup))', _coconut_match_args, _coconut_match_kwargs)  #392 (line in Coconut source)
            markup = _coconut_match_set_name_markup  #392 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #392 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, markup))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #392 (line in Coconut source)
            return _coconut_tail_call_of(markup.build)()  #392 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([(markup.build()) for [_coconut_wildcard, markup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), runHtmlT(m))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execHtmlT)  #387 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def evalHtmlT(m: HtmlT[T.Any, T.Any]) -> T.Any:  #395 (line in Coconut source)
    """
    evalHtmlT :: Monad m => HtmlT m a -> m a
    -- the result, without the HTML
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), runHtmlT(m))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalHtmlT)  #395 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def renderText(html: Html[T.Any]) -> str:  #403 (line in Coconut source)
    """
    renderText :: Html a -> Text
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(renderTextT(html))  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderText)  #403 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def renderBS(html: Html[T.Any]) -> bytes:  #410 (line in Coconut source)
    """
    renderBS :: Html a -> ByteString
    -- in UTF-8
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of(renderText(html).encode)()  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBS)  #410 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def renderTextT(m: HtmlT[T.Any, T.Any]) -> T.Any:  #418 (line in Coconut source)
    """
    renderTextT :: Monad m => HtmlT m a -> m Text
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(toLazyText, execHtmlT(toHtml(m)))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTextT)  #418 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def renderBST(m: HtmlT[T.Any, T.Any]) -> T.Any:  #425 (line in Coconut source)
    """
    renderBST :: Monad m => HtmlT m a -> m ByteString
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")), renderTextT(m))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBST)  #425 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def renderToFile(path: str, html: Html[T.Any]) -> IO[Unit]:  #432 (line in Coconut source)
    """
    renderToFile :: FilePath -> Html a -> IO ()
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, renderBS(html))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderToFile)  #432 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #439 (line in Coconut source)

@_coconut_tco  #444 (line in Coconut source)
def relaxHtmlT(html: Html[_coconut_typevar_A_5]) -> HtmlT[T.Any, _coconut_typevar_A_5]:  #439 (line in Coconut source)
    """
    relaxHtmlT :: Monad m => HtmlT Identity a -> HtmlT m a
    -- HTML with no effects, for use in any monad (HTML that was made without
    --  any needs no conversion here)
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(html.__hoist__)(_coconut_base_compose(runIdentity, (pure, 0, False)))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relaxHtmlT)  #439 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def commuteHtmlT(m: HtmlT[T.Any, T.Any]) -> T.Any:  #448 (line in Coconut source)
    """
    commuteHtmlT :: (Functor m, Monad n) => HtmlT m a -> m (HtmlT n a)
    -- does the effects, giving the HTML
    """  #452 (line in Coconut source)
    if TYPE_CHECKING:  #453 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_html(x, markup)) for [x, markup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #453 (line in Coconut source)
    else:  #453 (line in Coconut source)
        @_coconut_tco  #453 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #453 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #453 (line in Coconut source)
            if TYPE_CHECKING:  #453 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #453 (line in Coconut source)
                _coconut_match_set_name_markup = _coconut.unmatched  #453 (line in Coconut source)
                x = _coconut.unmatched  #453 (line in Coconut source)
                markup = _coconut.unmatched  #453 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #453 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #453 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #453 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, markup))', _coconut_match_args, _coconut_match_kwargs)  #453 (line in Coconut source)
            _coconut_match_temp_66 = _coconut_match_args[0]  #453 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list) or _coconut.isinstance(_coconut_match_temp_66, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_66, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_66) == 2)):  #453 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, markup))', _coconut_match_args, _coconut_match_kwargs)  #453 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_66[0]  #453 (line in Coconut source)
            _coconut_match_set_name_markup = _coconut_match_temp_66[1]  #453 (line in Coconut source)
            if _coconut_match_kwargs:  #453 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, markup))', _coconut_match_args, _coconut_match_kwargs)  #453 (line in Coconut source)
            x = _coconut_match_set_name_x  #453 (line in Coconut source)
            markup = _coconut_match_set_name_markup  #453 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_66, _coconut.str_like_types)):  #453 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, markup))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #453 (line in Coconut source)
            return _coconut_tail_call_of(_html)(x, markup)  #453 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([(_html(x, markup)) for [x, markup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), runHtmlT(m))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commuteHtmlT)  #448 (line in Coconut source)


__all__ = [  #456 (line in Coconut source)
    "Html",  #457 (line in Coconut source)
    "Attribute",  #458 (line in Coconut source)
    "HtmlT",  #459 (line in Coconut source)
    "asHtmlT",  #460 (line in Coconut source)
    "runHtmlT",  #461 (line in Coconut source)
    "ToHtml",  #462 (line in Coconut source)
    "toHtml",  #463 (line in Coconut source)
    "toHtmlRaw",  #464 (line in Coconut source)
    "makeAttribute",  #465 (line in Coconut source)
    "makeElement",  #466 (line in Coconut source)
    "makeElementNoEnd",  #467 (line in Coconut source)
    "makeXmlElementNoEnd",  #468 (line in Coconut source)
    "with_",  #469 (line in Coconut source)
    "term",  #470 (line in Coconut source)
    "termWith",  #471 (line in Coconut source)
    "termRaw",  #472 (line in Coconut source)
    "termRawWith",  #473 (line in Coconut source)
    "voidElement",  #474 (line in Coconut source)
    "execHtmlT",  #475 (line in Coconut source)
    "evalHtmlT",  #476 (line in Coconut source)
    "renderText",  #477 (line in Coconut source)
    "renderBS",  #478 (line in Coconut source)
    "renderTextT",  #479 (line in Coconut source)
    "renderBST",  #480 (line in Coconut source)
    "renderToFile",  #481 (line in Coconut source)
    "relaxHtmlT",  #482 (line in Coconut source)
    "commuteHtmlT"]  #483 (line in Coconut source)
