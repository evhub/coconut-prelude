#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xff548e6d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Pandoc/Builder.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Pandoc.Builder: functions that make documents, from text that can be added
up, and that lists and headers can be made of:
    from prelude.Text.Pandoc.Builder import *
    page = setTitle("My title", doc(
        header(1, "Hello")
        + para("This is " + emph("quite") + " easy")
        + bulletList(["one", para("two")])
    ))
Any str is text, whose spaces are Spaces, and newlines SoftBreaks; and text can
be wherever blocks are needed, as plain text.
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #15 (line in Coconut source)
from itertools import groupby as _groupby  #16 (line in Coconut source)

from prelude.base.classes import Mempty  #18 (line in Coconut source)
from prelude.base.deriving import deriving  #19 (line in Coconut source)
from prelude.base.deriving import Ord  #19 (line in Coconut source)
from prelude.base.deriving import Read  #19 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Pandoc.Definition")  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Text.Pandoc.Definition import *  # NOQA (re-exported)  #21 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Text.Pandoc import Definition as _Definition  #22 (line in Coconut source)


if TYPE_CHECKING:  #25 (line in Coconut source)
    AnyInlines = _coconut.TypeAliasType("AnyInlines", '_coconut.typing.Union[Inlines, str]')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    AnyInlines = _coconut_type_alias('AnyInlines', '_coconut.typing.Union[Inlines, str]', _coconut.globals())  #25 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    AnyBlocks = _coconut.TypeAliasType("AnyBlocks", '_coconut.typing.Union[Blocks, Inlines, str]')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    AnyBlocks = _coconut_type_alias('AnyBlocks', '_coconut.typing.Union[Blocks, Inlines, str]', _coconut.globals())  #27 (line in Coconut source)



if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_Inlines(_coconut.data_ops, _coconut.NamedTuple("Inlines", [("unMany", '_coconut.typing.Sequence[Inline]')])):  #31 (line in Coconut source)
        pass  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_data_fields_Inlines = _coconut.NamedTuple("Inlines", [("unMany", '_coconut.typing.Sequence[Inline]')])  #31 (line in Coconut source)
@deriving(Ord, Read)  #30 (line in Coconut source)
class Inlines(_coconut_data_fields_Inlines):  #31 (line in Coconut source)
    """
    type Inlines = Many Inline
    -- text, that (<>) or + joins to more of it: two Spaces in a row become one,
    --  and two Strs, or two of Emph, Strong, …, are joined. A str can be added
    --  to one too
    """  #37 (line in Coconut source)

    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('unMany',)  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        unMany: _coconut.typing.Sequence[Inline]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unMany,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    def __new__(cls, unMany: _coconut.typing.Sequence[Inline]=[]):  #31 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (unMany,))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #31 (line in Coconut source)
        _field_defaults = {"unMany": __new__.__defaults__[0]}  #31 (line in Coconut source)

    @_coconut_tco  #39 (line in Coconut source)
    def __mappend__(self, other: AnyInlines) -> Inlines:  #39 (line in Coconut source)
        _coconut_where_xs_0 = self.unMany  #41 (line in Coconut source)
        _coconut_where_ys_0 = _inlines(other)  #42 (line in Coconut source)

        return _coconut_tail_call_of(Inlines)([*_coconut_where_xs_0[:-1], *_meld(_coconut_where_xs_0[-1:], _coconut_where_ys_0[:1]), *_coconut_where_ys_0[1:]])  #40 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def __mempty__() -> Inlines:  #45 (line in Coconut source)
        return _coconut_tail_call_of(Inlines)([])  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __add__(self, other: AnyInlines) -> Inlines:  #47 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __radd__(self, other: AnyInlines) -> Inlines:  #49 (line in Coconut source)
        return _coconut_tail_call_of(text(other).__mappend__)(self)  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unMany',))  #49 (line in Coconut source)

if TYPE_CHECKING:  #53 (line in Coconut source)
    class _coconut_data_fields_Blocks(_coconut.data_ops, _coconut.NamedTuple("Blocks", [("unMany", '_coconut.typing.Sequence[Block]')])):  #53 (line in Coconut source)
        pass  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _coconut_data_fields_Blocks = _coconut.NamedTuple("Blocks", [("unMany", '_coconut.typing.Sequence[Block]')])  #53 (line in Coconut source)
@deriving(Ord, Read)  #52 (line in Coconut source)
class Blocks(_coconut_data_fields_Blocks):  #53 (line in Coconut source)
    """
    type Blocks = Many Block
    -- blocks, that (<>) or + puts before others
    """  #57 (line in Coconut source)

    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('unMany',)  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        unMany: _coconut.typing.Sequence[Block]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unMany,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    def __new__(cls, unMany: _coconut.typing.Sequence[Block]=[]):  #53 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (unMany,))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #53 (line in Coconut source)
        _field_defaults = {"unMany": __new__.__defaults__[0]}  #53 (line in Coconut source)

    @_coconut_tco  #59 (line in Coconut source)
    def __mappend__(self, other: AnyBlocks) -> Blocks:  #59 (line in Coconut source)
        return _coconut_tail_call_of(Blocks)([*self.unMany, *_blocks(other)])  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def __mempty__() -> Blocks:  #63 (line in Coconut source)
        return _coconut_tail_call_of(Blocks)([])  #63 (line in Coconut source)


    @_coconut_tco  #65 (line in Coconut source)
    def __add__(self, other: AnyBlocks) -> Blocks:  #65 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __radd__(self, other: AnyBlocks) -> Blocks:  #67 (line in Coconut source)
        return _coconut_tail_call_of(Blocks(_blocks(other)).__mappend__)(  #67 (line in Coconut source)
            self)  #68 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unMany',))  #67 (line in Coconut source)

_joined: T.Any = (Emph, Underline, Strong, Subscript, Superscript, Strikeout)  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    def _meld(xs: _coconut.typing.Sequence[Inline], ys: _coconut.typing.Sequence[Inline]) -> _coconut.typing.Sequence[Inline]:  #75 (line in Coconut source)
        """What the end of some text and the beginning of more become."""  #75 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Str, 'Str', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Space, 'Space', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SoftBreak, 'SoftBreak', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, LineBreak, 'LineBreak', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, SoftBreak, 'SoftBreak', 0)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, LineBreak, 'LineBreak', 0)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, SoftBreak, 'SoftBreak', 0)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, LineBreak, 'LineBreak', 0)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Space, 'Space', 0)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, LineBreak, 'LineBreak', 0)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, SoftBreak, 'SoftBreak', 0)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #78 (line in Coconut source)
        _coconut_case_item_0 = xs  #78 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ys,)))  #78 (line in Coconut source)
        _coconut_case_item_1 = ys  #78 (line in Coconut source)
        if _coconut.bool():  #78 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #78 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 1  #78 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Str)  #78 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #78 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #78 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Str)  #78 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(Str)(_coconut_case_item_2))[0]  #78 (line in Coconut source)
            t = _coconut.data_fields_tuple(_coconut.fields_of(Str)(_coconut_case_item_3))[0]  #78 (line in Coconut source)
            return [Str(s + t),]  #78 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #79 (line in Coconut source)
        _coconut_case_item_4 = xs  #79 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Space, _coconut.typing.cast(Space, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #79 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ys,)))  #79 (line in Coconut source)
        _coconut_case_item_5 = ys  #79 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Space, _coconut.typing.cast(Space, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #79 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(SoftBreak, _coconut.typing.cast(SoftBreak, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #79 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(LineBreak, _coconut.typing.cast(LineBreak, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #79 (line in Coconut source)
        if _coconut.bool():  #79 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #79 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 1  #79 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_6, _coconut_case_instance_0)  #79 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #79 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #79 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)
            assert (_coconut.is_instance(_coconut_case_item_7, _coconut_case_instance_1) or _coconut.is_instance(_coconut_case_item_7, _coconut_case_instance_2) or _coconut.is_instance(_coconut_case_item_7, _coconut_case_instance_3))  #79 (line in Coconut source)
            _coconut_case_ys_0 = _coconut_case_item_5  #79 (line in Coconut source)
            return _coconut_case_ys_0  #79 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #80 (line in Coconut source)
        _coconut_case_item_8 = xs  #80 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(SoftBreak, _coconut.typing.cast(SoftBreak, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #80 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ys,)))  #80 (line in Coconut source)
        _coconut_case_item_9 = ys  #80 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(SoftBreak, _coconut.typing.cast(SoftBreak, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #80 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(LineBreak, _coconut.typing.cast(LineBreak, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #80 (line in Coconut source)
        if _coconut.bool():  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #80 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 1  #80 (line in Coconut source)
            _coconut_case_item_10 = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_10, _coconut_case_instance_4)  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #80 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 1  #80 (line in Coconut source)
            _coconut_case_item_11 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
            assert (_coconut.is_instance(_coconut_case_item_11, _coconut_case_instance_5) or _coconut.is_instance(_coconut_case_item_11, _coconut_case_instance_6))  #80 (line in Coconut source)
            _coconut_case_ys_1 = _coconut_case_item_9  #80 (line in Coconut source)
            return _coconut_case_ys_1  #80 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #81 (line in Coconut source)
        _coconut_case_item_12 = xs  #81 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(SoftBreak, _coconut.typing.cast(SoftBreak, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #81 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(LineBreak, _coconut.typing.cast(LineBreak, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #81 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ys,)))  #81 (line in Coconut source)
        _coconut_case_item_13 = ys  #81 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Space, _coconut.typing.cast(Space, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #81 (line in Coconut source)
        if _coconut.bool():  #81 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #81 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 1  #81 (line in Coconut source)
            _coconut_case_item_14 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)
            assert (_coconut.is_instance(_coconut_case_item_14, _coconut_case_instance_7) or _coconut.is_instance(_coconut_case_item_14, _coconut_case_instance_8))  #81 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #81 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 1  #81 (line in Coconut source)
            _coconut_case_item_15 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_15, _coconut_case_instance_9)  #81 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_case_item_12  #81 (line in Coconut source)
            return _coconut_case_xs_0  #81 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #82 (line in Coconut source)
        _coconut_case_item_16 = xs  #82 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(LineBreak, _coconut.typing.cast(LineBreak, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #82 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ys,)))  #82 (line in Coconut source)
        _coconut_case_item_17 = ys  #82 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(SoftBreak, _coconut.typing.cast(SoftBreak, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #82 (line in Coconut source)
        if _coconut.bool():  #82 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_16, (_coconut.str, _coconut.bytes))  #82 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 1  #82 (line in Coconut source)
            _coconut_case_item_18 = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #82 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_18, _coconut_case_instance_10)  #82 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_17, (_coconut.str, _coconut.bytes))  #82 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) == 1  #82 (line in Coconut source)
            _coconut_case_item_19 = _coconut_case_item_17[0]  # pyright: ignore[reportGeneralTypeIssues]  #82 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_19, _coconut_case_instance_11)  #82 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_case_item_16  #82 (line in Coconut source)
            return _coconut_case_xs_1  #82 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #83 (line in Coconut source)
        _coconut_case_item_20 = xs  #83 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ys,)))  #83 (line in Coconut source)
        _coconut_case_item_21 = ys  #83 (line in Coconut source)
        if _coconut.bool():  #83 (line in Coconut source)
            x = y = _coconut_sentinel  #83 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_20, (_coconut.str, _coconut.bytes))  #83 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_20) == 1  #83 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_21, (_coconut.str, _coconut.bytes))  #83 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 1  #83 (line in Coconut source)
            if (isinstance)(x, _joined) and type(x) is type(y):  #83 (line in Coconut source)
                return [  #84 (line in Coconut source)
                    T.cast(T.Any, type(x))(  #85 (line in Coconut source)
                        Inlines(x.inlines).__mappend__(Inlines(y.inlines)).unMany),]  #86 (line in Coconut source)
        return [*xs, *ys]  #89 (line in Coconut source)


else:  #75 (line in Coconut source)
    @_coconut_match_params('0 xs, ys', {"xs": '_coconut.typing.Sequence[Inline]', "ys": '_coconut.typing.Sequence[Inline]', "return": '_coconut.typing.Sequence[Inline]'})  #75 (line in Coconut source)
    def _meld(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
        """What the end of some text and the beginning of more become."""  #75 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #75 (line in Coconut source)
        if not TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #75 (line in Coconut source)
        if not _coconut_match_check_0:  #78 (line in Coconut source)
            if not TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #78 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_case_fact_0 == 1 else -1  #78 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #78 (line in Coconut source)
                if _coconut_match_args_len == 2:  #78 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #78 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #78 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 1) and ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 1):  #78 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2[0]  #78 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3[0]  #78 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_4, Str if TYPE_CHECKING or _coconut_type(Str) is _coconut_type else _coconut_checkable(Str))) and (_coconut.isinstance(_coconut_match_temp_5, Str if TYPE_CHECKING or _coconut_type(Str) is _coconut_type else _coconut_checkable(Str))):  #78 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Str, 'Str', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Str, 'Str', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                            if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #78 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_6[0]  #78 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_7[0]  #78 (line in Coconut source)
                                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                    _coconut_match_check_0 = True  #78 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #78 (line in Coconut source)
                                _coconut_match_check_0 = None  #78 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_4, Str, 'Str', 1, ())  #78 (line in Coconut source)
                if _coconut_match_check_0:  #78 (line in Coconut source)
                    s = _coconut_match_set_name_s  #78 (line in Coconut source)
                    t = _coconut_match_set_name_t  #78 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #78 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([Str(s)], [Str(t)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)

                    return [Str(s + t),]  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if not TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if 1 <= _coconut_match_args_len <= 2 else -1  #79 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 1:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #79 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #79 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 1) and ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 1):  #79 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_8[0]  #79 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_9  #79 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_9[0]  #79 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, Space if TYPE_CHECKING or _coconut_type(Space) is _coconut_type else _coconut_checkable(Space)):  #79 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Space, 'Space', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #79 (line in Coconut source)
                                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                    _coconut_match_check_0 = True  #79 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #79 (line in Coconut source)
                                _coconut_match_check_0 = None  #79 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_10, Space, 'Space', 0, ())  #79 (line in Coconut source)
                if _coconut_match_check_0:  #79 (line in Coconut source)
                    _coconut_match_check_0 = False  #79 (line in Coconut source)
                    if not _coconut_match_check_0:  #79 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_11, Space if TYPE_CHECKING or _coconut_type(Space) is _coconut_type else _coconut_checkable(Space)):  #79 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Space, 'Space', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #79 (line in Coconut source)
                                _coconut_match_check_0 = True  #79 (line in Coconut source)

                    if not _coconut_match_check_0:  #79 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_11  #79 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, SoftBreak if TYPE_CHECKING or _coconut_type(SoftBreak) is _coconut_type else _coconut_checkable(SoftBreak)):  #79 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, SoftBreak, 'SoftBreak', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #79 (line in Coconut source)
                                _coconut_match_check_0 = True  #79 (line in Coconut source)

                    if not _coconut_match_check_0:  #79 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_11  #79 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, LineBreak if TYPE_CHECKING or _coconut_type(LineBreak) is _coconut_type else _coconut_checkable(LineBreak)):  #79 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, LineBreak, 'LineBreak', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #79 (line in Coconut source)
                                _coconut_match_check_0 = True  #79 (line in Coconut source)

                if _coconut_match_check_0:  #79 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #79 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #79 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([Space()], [Space() | SoftBreak() | LineBreak()] as ys)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #79 (line in Coconut source)

                    return ys  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 1:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #80 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #80 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 1) and ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 1):  #80 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_18[0]  #80 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_19  #80 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_19[0]  #80 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_20, SoftBreak if TYPE_CHECKING or _coconut_type(SoftBreak) is _coconut_type else _coconut_checkable(SoftBreak)):  #80 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_20, SoftBreak, 'SoftBreak', 0)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                            if _coconut_match_temp_0 is not None:  #80 (line in Coconut source)
                                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                    _coconut_match_check_0 = True  #80 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #80 (line in Coconut source)
                                _coconut_match_check_0 = None  #80 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_20, SoftBreak, 'SoftBreak', 0, ())  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    _coconut_match_check_0 = False  #80 (line in Coconut source)
                    if not _coconut_match_check_0:  #80 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_21, SoftBreak if TYPE_CHECKING or _coconut_type(SoftBreak) is _coconut_type else _coconut_checkable(SoftBreak)):  #80 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, SoftBreak, 'SoftBreak', 0)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                            if _coconut_match_temp_22 is not None:  #80 (line in Coconut source)
                                _coconut_match_check_0 = True  #80 (line in Coconut source)

                    if not _coconut_match_check_0:  #80 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_21  #80 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_23, LineBreak if TYPE_CHECKING or _coconut_type(LineBreak) is _coconut_type else _coconut_checkable(LineBreak)):  #80 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, LineBreak, 'LineBreak', 0)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                            if _coconut_match_temp_24 is not None:  #80 (line in Coconut source)
                                _coconut_match_check_0 = True  #80 (line in Coconut source)

                if _coconut_match_check_0:  #80 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #80 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #80 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([SoftBreak()], [SoftBreak() | LineBreak()] as ys)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)

                    return ys  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_args[0]  #81 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #81 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #81 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_25) == 1) and ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) == 1):  #81 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_25[0]  #81 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_26[0]  #81 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_28, Space if TYPE_CHECKING or _coconut_type(Space) is _coconut_type else _coconut_checkable(Space)):  #81 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Space, 'Space', 0)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                            if _coconut_match_temp_29 is not None:  #81 (line in Coconut source)
                                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                    _coconut_match_check_0 = True  #81 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #81 (line in Coconut source)
                                _coconut_match_check_0 = None  #81 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_28, Space, 'Space', 0, ())  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    _coconut_match_check_0 = False  #81 (line in Coconut source)
                    if not _coconut_match_check_0:  #81 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_27 or _coconut.isinstance(_coconut_match_temp_27, SoftBreak if TYPE_CHECKING or _coconut_type(SoftBreak) is _coconut_type else _coconut_checkable(SoftBreak))):  #81 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_27, SoftBreak, 'SoftBreak', 0) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_27 else _coconut_match_temp_27  # type: _coconut_matched_fields  #81 (line in Coconut source)
                            if _coconut_match_temp_30 is not None:  #81 (line in Coconut source)
                                _coconut_match_check_0 = True  #81 (line in Coconut source)

                    if not _coconut_match_check_0:  #81 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_27  #81 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_31, LineBreak if TYPE_CHECKING or _coconut_type(LineBreak) is _coconut_type else _coconut_checkable(LineBreak)):  #81 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_31, LineBreak, 'LineBreak', 0)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #81 (line in Coconut source)
                                _coconut_match_check_0 = True  #81 (line in Coconut source)

                if _coconut_match_check_0:  #81 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #81 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #81 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([SoftBreak() | LineBreak()] as xs, [Space()])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #81 (line in Coconut source)

                    return xs  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #82 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #82 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_args[0]  #82 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #82 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #82 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) == 1) and ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) == 1):  #82 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_32[0]  #82 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_33[0]  #82 (line in Coconut source)
                        if ((not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_34 or _coconut.isinstance(_coconut_match_temp_34, LineBreak if TYPE_CHECKING or _coconut_type(LineBreak) is _coconut_type else _coconut_checkable(LineBreak)))) and (_coconut.isinstance(_coconut_match_temp_35, SoftBreak if TYPE_CHECKING or _coconut_type(SoftBreak) is _coconut_type else _coconut_checkable(SoftBreak))):  #82 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, LineBreak, 'LineBreak', 0) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_34 else _coconut_match_temp_34  # type: _coconut_matched_fields  #82 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, SoftBreak, 'SoftBreak', 0)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                            if (_coconut_match_temp_36 is not None) and (_coconut_match_temp_37 is not None):  #82 (line in Coconut source)
                                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                    _coconut_match_check_0 = True  #82 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #82 (line in Coconut source)
                                _coconut_match_check_0 = None  #82 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_34, LineBreak, 'LineBreak', 0, ())  #82 (line in Coconut source)
                if _coconut_match_check_0:  #82 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #82 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #82 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([LineBreak()] as xs, [SoftBreak()])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #82 (line in Coconut source)

                    return xs  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #83 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
                if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #83 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1]  #83 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 1) and ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_39, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_39) == 1):  #83 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_38[0]  #83 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_39[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                if _coconut_match_check_0:  #83 (line in Coconut source)
                    x = _coconut_match_set_name_x  #83 (line in Coconut source)
                    y = _coconut_match_set_name_y  #83 (line in Coconut source)
                    if (isinstance)(x, _joined) and type(x) is type(y):  #83 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #83 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x], [y] if x `isinstance` _joined and type(x) is type(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)

                        return [T.cast(T.Any, type(x))(  #85 (line in Coconut source)
                                Inlines(x.inlines).__mappend__(Inlines(y.inlines)).unMany),]  #86 (line in Coconut source)
                    else:  #83 (line in Coconut source)
                        _coconut_match_check_0 = False  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #89 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #89 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_40  #89 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_41  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #89 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #89 (line in Coconut source)

                return [*xs, *ys]  #89 (line in Coconut source)



        if not _coconut_match_check_0:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _meld', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #75 (line in Coconut source)




if TYPE_CHECKING:  #92 (line in Coconut source)
    def _inlines(x: T.Any) -> _coconut.typing.Sequence[Inline]:  #92 (line in Coconut source)

        if _coconut.isinstance(x, str):  #94 (line in Coconut source)
            _coconut_case_x_0 = x  #94 (line in Coconut source)
            return text(_coconut_case_x_0).unMany  #94 (line in Coconut source)
        if _coconut.isinstance(x, Inlines):  #95 (line in Coconut source)
            xs = x.unMany  #95 (line in Coconut source)
            return xs  #95 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #96 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_12):  #96 (line in Coconut source)
            return []  #96 (line in Coconut source)


        raise _coconut.NotImplementedError  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Sequence[Inline]'})  #92 (line in Coconut source)
    def _inlines(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
        if not _coconut_match_check_1:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_42, str):  #94 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_42  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                x = _coconut_match_set_name_x  #94 (line in Coconut source)

                return text(x).unMany  #94 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Inlines if TYPE_CHECKING or _coconut_type(Inlines) is _coconut_type else _coconut_checkable(Inlines)):  #95 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_match_temp_43, Inlines, 'Inlines', 1)  #95 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_44[0]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #95 (line in Coconut source)

                return xs  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Mempty):  #96 (line in Coconut source)
                    if not _coconut_match_kwargs:  #96 (line in Coconut source)
                        _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)

                return []  #96 (line in Coconut source)



        if _coconut_match_check_1 is False:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inlines', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




if TYPE_CHECKING:  #99 (line in Coconut source)
    def _blocks(x: T.Any) -> _coconut.typing.Sequence[Block]:  #99 (line in Coconut source)

        if _coconut.isinstance(x, Blocks):  #101 (line in Coconut source)
            xs = x.unMany  #101 (line in Coconut source)
            return xs  #101 (line in Coconut source)
        return plain(x).unMany  #102 (line in Coconut source)


else:  #99 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Sequence[Block]'})  #99 (line in Coconut source)
    def _blocks(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        if not _coconut_match_check_2:  #101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Blocks if TYPE_CHECKING or _coconut_type(Blocks) is _coconut_type else _coconut_checkable(Blocks)):  #101 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_match_temp_45, Blocks, 'Blocks', 1)  #101 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_46[0]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_2 = True  #101 (line in Coconut source)
            if _coconut_match_check_2:  #101 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #101 (line in Coconut source)

                return xs  #101 (line in Coconut source)

        if not _coconut_match_check_2:  #102 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #102 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_47  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_2 = True  #102 (line in Coconut source)
            if _coconut_match_check_2:  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)

                return plain(x).unMany  #102 (line in Coconut source)



        if _coconut_match_check_2 is False:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _blocks', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)




if TYPE_CHECKING:  #105 (line in Coconut source)
    @_coconut.typing.overload  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def singleton(x: Inline) -> Inlines:  #105 (line in Coconut source)
        """singleton :: a -> Many a"""  #105 (line in Coconut source)

        _coconut_case_instance_13 = _coconut.instance_of(Inline, _coconut.typing.cast(Inline, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #109 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_13):  #109 (line in Coconut source)
            _coconut_case_x_1 = x  #109 (line in Coconut source)
            return Inlines([_coconut_case_x_1,])  #109 (line in Coconut source)
        raise _coconut.NotImplementedError  #110 (line in Coconut source)
    @_coconut.typing.overload  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def singleton(x: Block) -> Blocks:  #105 (line in Coconut source)
        """singleton :: a -> Many a"""  #105 (line in Coconut source)

        _coconut_case_instance_14 = _coconut.instance_of(Inline, _coconut.typing.cast(Inline, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #109 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_14):  #109 (line in Coconut source)
            raise _coconut.NotImplementedError  #109 (line in Coconut source)
        return Blocks([x,])  #110 (line in Coconut source)


    @_coconut_tco  #105 (line in Coconut source)
    def singleton(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """singleton :: a -> Many a"""  #105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('0 x')  #105 (line in Coconut source)
    def singleton(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """singleton :: a -> Many a"""  #105 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #105 (line in Coconut source)
        if not _coconut_match_check_3:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_48, Inline):  #109 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_48  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_3 = True  #109 (line in Coconut source)
            if _coconut_match_check_3:  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)

                return _coconut_tail_call_of(Inlines)([x,])  #109 (line in Coconut source)

        if not _coconut_match_check_3:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #110 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_49  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_3 = True  #110 (line in Coconut source)
            if _coconut_match_check_3:  #110 (line in Coconut source)
                x = _coconut_match_set_name_x  #110 (line in Coconut source)

                return _coconut_tail_call_of(Blocks)([x,])  #110 (line in Coconut source)



        if _coconut_match_check_3 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def singleton', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




if TYPE_CHECKING:  #113 (line in Coconut source)
    @_coconut.typing.overload  #113 (line in Coconut source)
    def fromList(xs: _coconut.typing.Sequence[Inline]) -> Inlines:  #113 (line in Coconut source)
        """
    fromList :: [a] -> Many a
    -- of Inlines or Blocks (or Inlines if there's nothing in the list; Blocks([])
    --  is an empty Blocks)
    """  #113 (line in Coconut source)

        if all(((isinstance)(x, Inline) for x in xs)):  #121 (line in Coconut source)
            return T.cast(T.Any, Inlines)(list(xs))  #121 (line in Coconut source)
        return T.cast(T.Any, Blocks)(list(xs))  #122 (line in Coconut source)


    @_coconut.typing.overload  #113 (line in Coconut source)
    def fromList(xs: _coconut.typing.Sequence[Block]) -> Blocks:  #113 (line in Coconut source)
        """
    fromList :: [a] -> Many a
    -- of Inlines or Blocks (or Inlines if there's nothing in the list; Blocks([])
    --  is an empty Blocks)
    """  #113 (line in Coconut source)

        _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[Block], None)), _coconut.typing.cast(_coconut.typing.Sequence[Inline], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        if all(((isinstance)(x, Inline) for x in xs)):  #121 (line in Coconut source)
            return T.cast(T.Any, Inlines)(list(xs))  #121 (line in Coconut source)
        return T.cast(T.Any, Blocks)(list(xs))  #122 (line in Coconut source)


    def fromList(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
        """
    fromList :: [a] -> Many a
    -- of Inlines or Blocks (or Inlines if there's nothing in the list; Blocks([])
    --  is an empty Blocks)
    """  #113 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    @_coconut_match_params('0 xs')  #113 (line in Coconut source)
    def fromList(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
        """
    fromList :: [a] -> Many a
    -- of Inlines or Blocks (or Inlines if there's nothing in the list; Blocks([])
    --  is an empty Blocks)
    """  #113 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #113 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #113 (line in Coconut source)
        if not _coconut_match_check_4:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #121 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_50  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_4 = True  #121 (line in Coconut source)
            if _coconut_match_check_4:  #121 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #121 (line in Coconut source)
                if all(((isinstance)(x, Inline) for x in xs)):  #121 (line in Coconut source)

                    return T.cast(T.Any, Inlines)(list(xs))  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_4 = False  #121 (line in Coconut source)

        if not _coconut_match_check_4:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #122 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_51  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_4 = True  #122 (line in Coconut source)
            if _coconut_match_check_4:  #122 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #122 (line in Coconut source)

                return T.cast(T.Any, Blocks)(list(xs))  #122 (line in Coconut source)



        if _coconut_match_check_4 is False:  #113 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromList', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)




if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut.typing.overload  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def toList(x: AnyInlines) -> _coconut.typing.Sequence[Inline]:  #125 (line in Coconut source)
        """toList :: Many a -> [a]"""  #125 (line in Coconut source)

        if _coconut.isinstance(x, Blocks):  #129 (line in Coconut source)
            raise _coconut.NotImplementedError  #129 (line in Coconut source)
        return _inlines(x)  #130 (line in Coconut source)


    @_coconut.typing.overload  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def toList(x: Blocks) -> _coconut.typing.Sequence[Block]:  #125 (line in Coconut source)
        """toList :: Many a -> [a]"""  #125 (line in Coconut source)

        if _coconut.isinstance(x, Blocks):  #129 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(AnyInlines, None)), Blocks) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(AnyInlines, None)), _coconut.typing.cast(Blocks, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #129 (line in Coconut source)
            xs = x.unMany  #129 (line in Coconut source)
            return xs  #129 (line in Coconut source)
        raise _coconut.NotImplementedError  #130 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def toList(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """toList :: Many a -> [a]"""  #125 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params(('1 _coconut_match_arg_0', '0 x'))  #125 (line in Coconut source)
    def toList(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """toList :: Many a -> [a]"""  #125 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not _coconut_match_check_5:  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Blocks if TYPE_CHECKING or _coconut_type(Blocks) is _coconut_type else _coconut_checkable(Blocks)):  #129 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_52, Blocks, 'Blocks', 1)  #129 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_53[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_5 = True  #129 (line in Coconut source)
            if _coconut_match_check_5:  #129 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #129 (line in Coconut source)

                return xs  #129 (line in Coconut source)

        if not _coconut_match_check_5:  #130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_54  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_5 = True  #130 (line in Coconut source)
            if _coconut_match_check_5:  #130 (line in Coconut source)
                x = _coconut_match_set_name_x  #130 (line in Coconut source)

                return _coconut_tail_call_of(_inlines)(x)  #130 (line in Coconut source)



        if _coconut_match_check_5 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toList', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




def isNull(x: _coconut.typing.Union[AnyInlines, Blocks]) -> bool:  #133 (line in Coconut source)
    """isNull :: Many a -> Bool"""  #134 (line in Coconut source)
    return not toList(x)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNull)  #133 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def trimInlines(x: AnyInlines) -> Inlines:  #138 (line in Coconut source)
    """
    trimInlines :: Inlines -> Inlines
    -- without any Spaces and SoftBreaks around it
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of((Inlines))(  #143 (line in Coconut source)
        (list)(  #151 (line in Coconut source)
        (reversed)(  #150 (line in Coconut source)
        (list)(  #149 (line in Coconut source)
        (dropwhile)(_is_space,  #148 (line in Coconut source)
        (reversed)(  #147 (line in Coconut source)
        (list)(  #146 (line in Coconut source)
        (dropwhile)(_is_space,  #145 (line in Coconut source)
        _inlines(x)))))))))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trimInlines)  #138 (line in Coconut source)


def _is_space(x: Inline) -> bool:  #156 (line in Coconut source)
    return x in (Space(), SoftBreak())  #156 (line in Coconut source)


# Documents:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_space)  #156 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def doc(x: AnyBlocks) -> Pandoc:  #162 (line in Coconut source)
    """
    doc :: Blocks -> Pandoc
    -- a document with nothing but its blocks
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(Pandoc)(nullMeta, _blocks(x))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doc)  #162 (line in Coconut source)


if TYPE_CHECKING:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def toMetaValue(x: T.Any) -> MetaValue:  #170 (line in Coconut source)
        """
    toMetaValue :: ToMetaValue a => a -> MetaValue
    -- of a bool, a str (as it is), Inlines, Blocks, a list, or a mapping
    """  #170 (line in Coconut source)

        _coconut_case_instance_15 = _coconut.instance_of(MetaValue, _coconut.typing.cast(MetaValue, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #176 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_15):  #176 (line in Coconut source)
            _coconut_case_x_2 = x  #176 (line in Coconut source)
            return _coconut_case_x_2  #176 (line in Coconut source)
        if _coconut.isinstance(x, Inlines):  #177 (line in Coconut source)
            _coconut_case_xs_2 = x.unMany  #177 (line in Coconut source)
            return MetaInlines(_coconut_case_xs_2)  #177 (line in Coconut source)
        if _coconut.isinstance(x, Blocks):  #178 (line in Coconut source)
            _coconut_case_xs_3 = x.unMany  #178 (line in Coconut source)
            return MetaBlocks(_coconut_case_xs_3)  #178 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #179 (line in Coconut source)
            _coconut_case_x_3 = x  #179 (line in Coconut source)
            return MetaBool(_coconut_case_x_3)  #179 (line in Coconut source)
        if _coconut.isinstance(x, str):  #180 (line in Coconut source)
            _coconut_case_x_4 = x  #180 (line in Coconut source)
            return MetaString(_coconut_case_x_4)  #180 (line in Coconut source)
        _coconut_case_instance_16 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #181 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_16):  #181 (line in Coconut source)
            _coconut_case_x_5 = x  #181 (line in Coconut source)
            return MetaMap(frozendict({  #181 (line in Coconut source)
                k: toMetaValue(v) for k, v in _coconut_case_x_5.items()}))  #182 (line in Coconut source)
        _coconut_case_item_22 = x  #184 (line in Coconut source)
        if _coconut.bool():  #184 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #184 (line in Coconut source)
            return MetaList(list(map(toMetaValue, _coconut_case_x_6)))  #184 (line in Coconut source)


        raise _coconut.NotImplementedError  #170 (line in Coconut source)
else:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'MetaValue'})  #170 (line in Coconut source)
    def toMetaValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)
        """
    toMetaValue :: ToMetaValue a => a -> MetaValue
    -- of a bool, a str (as it is), Inlines, Blocks, a list, or a mapping
    """  #170 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #170 (line in Coconut source)
        if not _coconut_match_check_6:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #176 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_55, MetaValue):  #176 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_55  #176 (line in Coconut source)
                    if not _coconut_match_kwargs:  #176 (line in Coconut source)
                        _coconut_match_check_6 = True  #176 (line in Coconut source)
            if _coconut_match_check_6:  #176 (line in Coconut source)
                x = _coconut_match_set_name_x  #176 (line in Coconut source)

                return x  #176 (line in Coconut source)

        if not _coconut_match_check_6:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 1:  #177 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, Inlines if TYPE_CHECKING or _coconut_type(Inlines) is _coconut_type else _coconut_checkable(Inlines)):  #177 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_data_fields(_coconut_match_temp_56, Inlines, 'Inlines', 1)  #177 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #177 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_57[0]  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_6 = True  #177 (line in Coconut source)
            if _coconut_match_check_6:  #177 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #177 (line in Coconut source)

                return _coconut_tail_call_of(MetaInlines)(xs)  #177 (line in Coconut source)

        if not _coconut_match_check_6:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 1:  #178 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, Blocks if TYPE_CHECKING or _coconut_type(Blocks) is _coconut_type else _coconut_checkable(Blocks)):  #178 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_58, Blocks, 'Blocks', 1)  #178 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #178 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_59[0]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_6 = True  #178 (line in Coconut source)
            if _coconut_match_check_6:  #178 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #178 (line in Coconut source)

                return _coconut_tail_call_of(MetaBlocks)(xs)  #178 (line in Coconut source)

        if not _coconut_match_check_6:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #179 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_60, bool):  #179 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_60  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_6 = True  #179 (line in Coconut source)
            if _coconut_match_check_6:  #179 (line in Coconut source)
                x = _coconut_match_set_name_x  #179 (line in Coconut source)

                return _coconut_tail_call_of(MetaBool)(x)  #179 (line in Coconut source)

        if not _coconut_match_check_6:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #180 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_61, str):  #180 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_61  #180 (line in Coconut source)
                    if not _coconut_match_kwargs:  #180 (line in Coconut source)
                        _coconut_match_check_6 = True  #180 (line in Coconut source)
            if _coconut_match_check_6:  #180 (line in Coconut source)
                x = _coconut_match_set_name_x  #180 (line in Coconut source)

                return _coconut_tail_call_of(MetaString)(x)  #180 (line in Coconut source)

        if not _coconut_match_check_6:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #181 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_62, _Mapping):  #181 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_62  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_6 = True  #181 (line in Coconut source)
            if _coconut_match_check_6:  #181 (line in Coconut source)
                x = _coconut_match_set_name_x  #181 (line in Coconut source)

                return _coconut_tail_call_of(MetaMap)(frozendict({  #181 (line in Coconut source)
                    k: toMetaValue(v) for k, v in x.items()}))  #182 (line in Coconut source)

        if not _coconut_match_check_6:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #184 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_63, (list, tuple)):  #184 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_63  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_6 = True  #184 (line in Coconut source)
            if _coconut_match_check_6:  #184 (line in Coconut source)
                x = _coconut_match_set_name_x  #184 (line in Coconut source)

                return _coconut_tail_call_of(MetaList)(list(map(toMetaValue, x)))  #184 (line in Coconut source)



        if _coconut_match_check_6 is False:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toMetaValue', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)




if TYPE_CHECKING:  #187 (line in Coconut source)
    @_coconut.typing.overload  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    def setMeta(key: str, val: T.Any, x: Meta) -> Meta:  #187 (line in Coconut source)
        """setMeta :: (HasMeta a, ToMetaValue b) => Text -> b -> a -> a"""  #187 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #187 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Meta, 1)[0] or Meta) or _coconut.isinstance(x, _coconut.unhandled_data_type(Pandoc, 2)[0] or Pandoc):  #187 (line in Coconut source)
                pass  #187 (line in Coconut source)
            else:  #187 (line in Coconut source)
                _coconut.match_must_be_total(x)  #187 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Meta, 'Meta', 1)  # type: _coconut_matched_fields  #191 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Pandoc, 'Pandoc', 2)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        if _coconut.isinstance(x, Meta):  #191 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(Meta)(x))[0]  #191 (line in Coconut source)
            return Meta(frozendict({**fields, key: toMetaValue(val)}))  #191 (line in Coconut source)
        if _coconut.isinstance(x, Pandoc):  #192 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Meta, None)), Pandoc) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Pandoc, _coconut.typing.cast(Pandoc, None))), _coconut.typing.cast(Meta, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
            meta = _coconut.data_fields_tuple(_coconut.fields_of(Pandoc)(x))[0]  #192 (line in Coconut source)
            blocks = _coconut.data_fields_tuple(_coconut.fields_of(Pandoc)(x))[1]  #192 (line in Coconut source)
            return Pandoc(setMeta(key, val, meta), blocks)  #192 (line in Coconut source)


        raise _coconut.NotImplementedError  #187 (line in Coconut source)
    @_coconut.typing.overload  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    def setMeta(key: str, val: T.Any, x: Pandoc) -> Pandoc:  #187 (line in Coconut source)
        """setMeta :: (HasMeta a, ToMetaValue b) => Text -> b -> a -> a"""  #187 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_1_0() -> None:  #187 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Meta, 1)[0] or Meta) or _coconut.isinstance(x, _coconut.unhandled_data_type(Pandoc, 2)[0] or Pandoc):  #187 (line in Coconut source)
                pass  #187 (line in Coconut source)
            else:  #187 (line in Coconut source)
                _coconut.match_must_be_total(x)  #187 (line in Coconut source)
        return _coconut.typing.cast(_coconut.typing.Any, ...)  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    def setMeta(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #187 (line in Coconut source)
        """setMeta :: (HasMeta a, ToMetaValue b) => Text -> b -> a -> a"""  #187 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #187 (line in Coconut source)
else:  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    @_coconut_match_params('3 key, val, _coconut_match_arg_2')  #187 (line in Coconut source)
    def setMeta(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #187 (line in Coconut source)
        """setMeta :: (HasMeta a, ToMetaValue b) => Text -> b -> a -> a"""  #187 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #187 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #187 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #187 (line in Coconut source)
        if not _coconut_match_check_7:  #191 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("val" not in _coconut_match_kwargs):  #191 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #191 (line in Coconut source)
                _coconut_match_set_name_val = _coconut_match_args[1]  #191 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, Meta if TYPE_CHECKING or _coconut_type(Meta) is _coconut_type else _coconut_checkable(Meta)):  #191 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, Meta, 'Meta', 1)  # type: _coconut_matched_fields  #191 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #191 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_65[0]  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_7 = True  #191 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_65 is None:  #191 (line in Coconut source)
                        _coconut_match_check_7 = None  #191 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_64, Meta, 'Meta', 1, ())  #191 (line in Coconut source)
            if _coconut_match_check_7:  #191 (line in Coconut source)
                key = _coconut_match_set_name_key  #191 (line in Coconut source)
                val = _coconut_match_set_name_val  #191 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #191 (line in Coconut source)

                return _coconut_tail_call_of(Meta)(frozendict({**fields, key: toMetaValue(val)}))  #191 (line in Coconut source)

        if not _coconut_match_check_7:  #192 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("val" not in _coconut_match_kwargs):  #192 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #192 (line in Coconut source)
                _coconut_match_set_name_val = _coconut_match_args[1]  #192 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2]  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, Pandoc if TYPE_CHECKING or _coconut_type(Pandoc) is _coconut_type else _coconut_checkable(Pandoc)):  #192 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, Pandoc, 'Pandoc', 2)  # type: _coconut_matched_fields  #192 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #192 (line in Coconut source)
                        _coconut_match_set_name_meta = _coconut_match_temp_67[0]  #192 (line in Coconut source)
                        _coconut_match_set_name_blocks = _coconut_match_temp_67[1]  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_7 = True  #192 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #192 (line in Coconut source)
                        _coconut_match_check_7 = None  #192 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_66, Pandoc, 'Pandoc', 2, ())  #192 (line in Coconut source)
            if _coconut_match_check_7:  #192 (line in Coconut source)
                key = _coconut_match_set_name_key  #192 (line in Coconut source)
                val = _coconut_match_set_name_val  #192 (line in Coconut source)
                meta = _coconut_match_set_name_meta  #192 (line in Coconut source)
                blocks = _coconut_match_set_name_blocks  #192 (line in Coconut source)

                return _coconut_tail_call_of(Pandoc)(setMeta(key, val, meta), blocks)  #192 (line in Coconut source)



        if not _coconut_match_check_7:  #187 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def setMeta', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_1)  #187 (line in Coconut source)




if TYPE_CHECKING:  #195 (line in Coconut source)
    @_coconut.typing.overload  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def deleteMeta(key: str, x: Meta) -> Meta:  #195 (line in Coconut source)
        """deleteMeta :: HasMeta a => Text -> a -> a"""  #195 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #195 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Meta, 1)[0] or Meta) or _coconut.isinstance(x, _coconut.unhandled_data_type(Pandoc, 2)[0] or Pandoc):  #195 (line in Coconut source)
                pass  #195 (line in Coconut source)
            else:  #195 (line in Coconut source)
                _coconut.match_must_be_total(x)  #195 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Meta, 'Meta', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Pandoc, 'Pandoc', 2)  # type: _coconut_matched_fields  #202 (line in Coconut source)
        if _coconut.isinstance(x, Meta):  #199 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(Meta)(x))[0]  #199 (line in Coconut source)
            return Meta(frozendict({  #199 (line in Coconut source)
                k: v for k, v in fields.items() if k != key}))  #200 (line in Coconut source)
        if _coconut.isinstance(x, Pandoc):  #202 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Meta, None)), Pandoc) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Pandoc, _coconut.typing.cast(Pandoc, None))), _coconut.typing.cast(Meta, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #202 (line in Coconut source)
            meta = _coconut.data_fields_tuple(_coconut.fields_of(Pandoc)(x))[0]  #202 (line in Coconut source)
            blocks = _coconut.data_fields_tuple(_coconut.fields_of(Pandoc)(x))[1]  #202 (line in Coconut source)
            return Pandoc(deleteMeta(key, meta), blocks)  #202 (line in Coconut source)


        raise _coconut.NotImplementedError  #195 (line in Coconut source)
    @_coconut.typing.overload  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def deleteMeta(key: str, x: Pandoc) -> Pandoc:  #195 (line in Coconut source)
        """deleteMeta :: HasMeta a => Text -> a -> a"""  #195 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_1_1() -> None:  #195 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Meta, 1)[0] or Meta) or _coconut.isinstance(x, _coconut.unhandled_data_type(Pandoc, 2)[0] or Pandoc):  #195 (line in Coconut source)
                pass  #195 (line in Coconut source)
            else:  #195 (line in Coconut source)
                _coconut.match_must_be_total(x)  #195 (line in Coconut source)
        return _coconut.typing.cast(_coconut.typing.Any, ...)  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def deleteMeta(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
        """deleteMeta :: HasMeta a => Text -> a -> a"""  #195 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    @_coconut_match_params('2 key, _coconut_match_arg_1')  #195 (line in Coconut source)
    def deleteMeta(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
        """deleteMeta :: HasMeta a => Text -> a -> a"""  #195 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #195 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
        if not _coconut_match_check_8:  #199 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #199 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #199 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1]  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, Meta if TYPE_CHECKING or _coconut_type(Meta) is _coconut_type else _coconut_checkable(Meta)):  #199 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, Meta, 'Meta', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #199 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_69[0]  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_8 = True  #199 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_69 is None:  #199 (line in Coconut source)
                        _coconut_match_check_8 = None  #199 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_68, Meta, 'Meta', 1, ())  #199 (line in Coconut source)
            if _coconut_match_check_8:  #199 (line in Coconut source)
                key = _coconut_match_set_name_key  #199 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #199 (line in Coconut source)

                return _coconut_tail_call_of(Meta)(frozendict({  #199 (line in Coconut source)
                    k: v for k, v in fields.items() if k != key}))  #200 (line in Coconut source)

        if not _coconut_match_check_8:  #202 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #202 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #202 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1]  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, Pandoc if TYPE_CHECKING or _coconut_type(Pandoc) is _coconut_type else _coconut_checkable(Pandoc)):  #202 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, Pandoc, 'Pandoc', 2)  # type: _coconut_matched_fields  #202 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #202 (line in Coconut source)
                        _coconut_match_set_name_meta = _coconut_match_temp_71[0]  #202 (line in Coconut source)
                        _coconut_match_set_name_blocks = _coconut_match_temp_71[1]  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_8 = True  #202 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_71 is None:  #202 (line in Coconut source)
                        _coconut_match_check_8 = None  #202 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_70, Pandoc, 'Pandoc', 2, ())  #202 (line in Coconut source)
            if _coconut_match_check_8:  #202 (line in Coconut source)
                key = _coconut_match_set_name_key  #202 (line in Coconut source)
                meta = _coconut_match_set_name_meta  #202 (line in Coconut source)
                blocks = _coconut_match_set_name_blocks  #202 (line in Coconut source)

                return _coconut_tail_call_of(Pandoc)(deleteMeta(key, meta), blocks)  #202 (line in Coconut source)



        if not _coconut_match_check_8:  #195 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def deleteMeta', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_2)  #195 (line in Coconut source)




@_coconut_tco  #205 (line in Coconut source)
def setTitle(title: AnyInlines, page: Pandoc) -> Pandoc:  #205 (line in Coconut source)
    """setTitle :: Inlines -> Pandoc -> Pandoc"""  #206 (line in Coconut source)
    return _coconut_tail_call_of(setMeta)("title", MetaInlines(_inlines(title)), page)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTitle)  #205 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def setAuthors(authors: _coconut.typing.Iterable[AnyInlines], page: Pandoc) -> Pandoc:  #210 (line in Coconut source)
    """setAuthors :: [Inlines] -> Pandoc -> Pandoc"""  #211 (line in Coconut source)
    return _coconut_tail_call_of(setMeta)("author", [MetaInlines(_inlines(author)) for author in authors], page)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setAuthors)  #210 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def setDate(date: AnyInlines, page: Pandoc) -> Pandoc:  #215 (line in Coconut source)
    """setDate :: Inlines -> Pandoc -> Pandoc"""  #216 (line in Coconut source)
    return _coconut_tail_call_of(setMeta)("date", MetaInlines(_inlines(date)), page)  #217 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDate)  #215 (line in Coconut source)


if TYPE_CHECKING:  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    def _word(s: str) -> Inline:  #223 (line in Coconut source)

        if s.strip(" \r\n\t"):  #225 (line in Coconut source)
            return Str(s)  #225 (line in Coconut source)
        if "\n" in s or "\r" in s:  #226 (line in Coconut source)
            return SoftBreak()  #226 (line in Coconut source)
        return Space()  #227 (line in Coconut source)


else:  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": 'Inline'})  #223 (line in Coconut source)
    def _word(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #223 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #223 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #223 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #223 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #223 (line in Coconut source)
        if not _coconut_match_check_9:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #225 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_72  #225 (line in Coconut source)
                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                    _coconut_match_check_9 = True  #225 (line in Coconut source)
            if _coconut_match_check_9:  #225 (line in Coconut source)
                s = _coconut_match_set_name_s  #225 (line in Coconut source)
                if s.strip(" \r\n\t"):  #225 (line in Coconut source)

                    return _coconut_tail_call_of(Str)(s)  #225 (line in Coconut source)
                else:  #225 (line in Coconut source)
                    _coconut_match_check_9 = False  #225 (line in Coconut source)

        if not _coconut_match_check_9:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #226 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_73  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_9 = True  #226 (line in Coconut source)
            if _coconut_match_check_9:  #226 (line in Coconut source)
                s = _coconut_match_set_name_s  #226 (line in Coconut source)
                if "\n" in s or "\r" in s:  #226 (line in Coconut source)

                    return _coconut_tail_call_of(SoftBreak)()  #226 (line in Coconut source)
                else:  #226 (line in Coconut source)
                    _coconut_match_check_9 = False  #226 (line in Coconut source)

        if not _coconut_match_check_9:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #227 (line in Coconut source)
            if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                if not _coconut_match_kwargs:  #227 (line in Coconut source)
                    _coconut_match_check_9 = True  #227 (line in Coconut source)
            if _coconut_match_check_9:  #227 (line in Coconut source)

                return _coconut_tail_call_of(Space)()  #227 (line in Coconut source)



        if _coconut_match_check_9 is False:  #223 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _word', _coconut_match_args, _coconut_match_kwargs)  #223 (line in Coconut source)




if TYPE_CHECKING:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    def text(s: AnyInlines) -> Inlines:  #230 (line in Coconut source)
        """
    text :: Text -> Inlines
    -- words, with Spaces between them, or SoftBreaks for spaces with a newline
    """  #230 (line in Coconut source)

        if _coconut.isinstance(s, str):  #236 (line in Coconut source)
            _coconut_case_s_0 = s  #236 (line in Coconut source)
            return Inlines([  #236 (line in Coconut source)
                _word("".join(chars)) for _, chars in _groupby(_coconut_case_s_0, (_coconut_complex_partial(_coconut_in, {1: " \r\n\t"}, 2, ())))])  #237 (line in Coconut source)
        return s  #239 (line in Coconut source)


else:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'AnyInlines', "return": 'Inlines'})  #230 (line in Coconut source)
    def text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)
        """
    text :: Text -> Inlines
    -- words, with Spaces between them, or SoftBreaks for spaces with a newline
    """  #230 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #230 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #230 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #230 (line in Coconut source)
        if not _coconut_match_check_10:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #236 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_74, str):  #236 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_74  #236 (line in Coconut source)
                    if not _coconut_match_kwargs:  #236 (line in Coconut source)
                        _coconut_match_check_10 = True  #236 (line in Coconut source)
            if _coconut_match_check_10:  #236 (line in Coconut source)
                s = _coconut_match_set_name_s  #236 (line in Coconut source)

                return _coconut_tail_call_of(Inlines)([  #236 (line in Coconut source)
                    _word("".join(chars)) for _, chars in _groupby(s, (_coconut_complex_partial(_coconut_in, {1: " \r\n\t"}, 2, ())))])  #237 (line in Coconut source)

        if not _coconut_match_check_10:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #239 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_75  #239 (line in Coconut source)
                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                    _coconut_match_check_10 = True  #239 (line in Coconut source)
            if _coconut_match_check_10:  #239 (line in Coconut source)
                s = _coconut_match_set_name_s  #239 (line in Coconut source)

                return s  #239 (line in Coconut source)



        if _coconut_match_check_10 is False:  #230 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def text', _coconut_match_args, _coconut_match_kwargs)  #230 (line in Coconut source)




@_coconut_tco  #242 (line in Coconut source)
def str_(s: str) -> Inlines:  #242 (line in Coconut source)
    """
    str :: Text -> Inlines
    -- this text, in one piece
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Str(s),])  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(str_)  #242 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def emph(x: AnyInlines) -> Inlines:  #250 (line in Coconut source)
    """emph :: Inlines -> Inlines"""  #251 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Emph(_inlines(x)),])  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emph)  #250 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def underline(x: AnyInlines) -> Inlines:  #255 (line in Coconut source)
    """underline :: Inlines -> Inlines"""  #256 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Underline(_inlines(x)),])  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(underline)  #255 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def strong(x: AnyInlines) -> Inlines:  #260 (line in Coconut source)
    """strong :: Inlines -> Inlines"""  #261 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Strong(_inlines(x)),])  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strong)  #260 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def strikeout(x: AnyInlines) -> Inlines:  #265 (line in Coconut source)
    """strikeout :: Inlines -> Inlines"""  #266 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Strikeout(_inlines(x)),])  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strikeout)  #265 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def superscript(x: AnyInlines) -> Inlines:  #270 (line in Coconut source)
    """superscript :: Inlines -> Inlines"""  #271 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Superscript(_inlines(x)),])  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(superscript)  #270 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def subscript(x: AnyInlines) -> Inlines:  #275 (line in Coconut source)
    """subscript :: Inlines -> Inlines"""  #276 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Subscript(_inlines(x)),])  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subscript)  #275 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def smallcaps(x: AnyInlines) -> Inlines:  #280 (line in Coconut source)
    """smallcaps :: Inlines -> Inlines"""  #281 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([SmallCaps(_inlines(x)),])  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smallcaps)  #280 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def singleQuoted(x: AnyInlines) -> Inlines:  #285 (line in Coconut source)
    """singleQuoted :: Inlines -> Inlines"""  #286 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Quoted(SingleQuote(), _inlines(x)),])  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleQuoted)  #285 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def doubleQuoted(x: AnyInlines) -> Inlines:  #290 (line in Coconut source)
    """doubleQuoted :: Inlines -> Inlines"""  #291 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Quoted(DoubleQuote(), _inlines(x)),])  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubleQuoted)  #290 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def cite(citations: _coconut.typing.Sequence[Citation], x: AnyInlines) -> Inlines:  #295 (line in Coconut source)
    """cite :: [Citation] -> Inlines -> Inlines"""  #296 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Cite(citations, _inlines(x)),])  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cite)  #295 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def codeWith(attr: Attr, s: str) -> Inlines:  #300 (line in Coconut source)
    """codeWith :: Attr -> Text -> Inlines"""  #301 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Code(attr, s),])  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(codeWith)  #300 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def code(s: str) -> Inlines:  #305 (line in Coconut source)
    """code :: Text -> Inlines"""  #306 (line in Coconut source)
    return _coconut_tail_call_of(codeWith)(nullAttr, s)  #307 (line in Coconut source)


#: space :: Inlines
if not TYPE_CHECKING: _coconut_lazy_annotate_def(code)  #305 (line in Coconut source)


space: Inlines = Inlines([Space(),])  #311 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #311 (line in Coconut source)

#: softbreak :: Inlines
softbreak: Inlines = Inlines([SoftBreak(),])  #314 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #314 (line in Coconut source)

#: linebreak :: Inlines
linebreak: Inlines = Inlines([LineBreak(),])  #317 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #317 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def math(s: str) -> Inlines:  #320 (line in Coconut source)
    """math :: Text -> Inlines -- TeX, in a line of text"""  #321 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Math(InlineMath(), s),])  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(math)  #320 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def displayMath(s: str) -> Inlines:  #325 (line in Coconut source)
    """displayMath :: Text -> Inlines"""  #326 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Math(DisplayMath(), s),])  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayMath)  #325 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def rawInline(form: str, s: str) -> Inlines:  #330 (line in Coconut source)
    """rawInline :: Text -> Text -> Inlines"""  #331 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([RawInline(Format(form), s),])  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawInline)  #330 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def link(url: str, title: str, x: AnyInlines) -> Inlines:  #335 (line in Coconut source)
    """link :: Text -> Text -> Inlines -> Inlines"""  #336 (line in Coconut source)
    return _coconut_tail_call_of(linkWith)(nullAttr, url, title, x)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link)  #335 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def linkWith(attr: Attr, url: str, title: str, x: AnyInlines) -> Inlines:  #340 (line in Coconut source)
    """linkWith :: Attr -> Text -> Text -> Inlines -> Inlines"""  #341 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Link(attr, _inlines(x), (url, title)),])  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linkWith)  #340 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def image(url: str, title: str, x: AnyInlines) -> Inlines:  #345 (line in Coconut source)
    """image :: Text -> Text -> Inlines -> Inlines -- x is what to say in its place"""  #346 (line in Coconut source)
    return _coconut_tail_call_of(imageWith)(nullAttr, url, title, x)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(image)  #345 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def imageWith(attr: Attr, url: str, title: str, x: AnyInlines) -> Inlines:  #350 (line in Coconut source)
    """imageWith :: Attr -> Text -> Text -> Inlines -> Inlines"""  #351 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Image(attr, _inlines(x), (url, title)),])  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imageWith)  #350 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def note(x: AnyBlocks) -> Inlines:  #355 (line in Coconut source)
    """note :: Blocks -> Inlines -- a footnote"""  #356 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Note(_blocks(x)),])  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(note)  #355 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def spanWith(attr: Attr, x: AnyInlines) -> Inlines:  #360 (line in Coconut source)
    """spanWith :: Attr -> Inlines -> Inlines"""  #361 (line in Coconut source)
    return _coconut_tail_call_of(Inlines)([Span(attr, _inlines(x)),])  #362 (line in Coconut source)


# Blocks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanWith)  #360 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def para(x: AnyInlines) -> Blocks:  #368 (line in Coconut source)
    """para :: Inlines -> Blocks"""  #369 (line in Coconut source)
    return _coconut_tail_call_of(Blocks)([Para(_inlines(x)),])  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(para)  #368 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def plain(x: AnyInlines) -> Blocks:  #373 (line in Coconut source)
    """plain :: Inlines -> Blocks -- text that isn't a paragraph"""  #374 (line in Coconut source)
    _coconut_where_xs_1 = _inlines(x)  #376 (line in Coconut source)


    return _coconut_tail_call_of(Blocks)([Plain(_coconut_where_xs_1),] if _coconut_where_xs_1 else [])  #375 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain)  #373 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def lineBlock(rows: _coconut.typing.Iterable[AnyInlines]) -> Blocks:  #379 (line in Coconut source)
    """lineBlock :: [Inlines] -> Blocks -- lines that stay lines"""  #380 (line in Coconut source)
    return _coconut_tail_call_of(Blocks)([LineBlock(list(map(_inlines, rows))),])  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineBlock)  #379 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def codeBlockWith(attr: Attr, s: str) -> Blocks:  #384 (line in Coconut source)
    """codeBlockWith :: Attr -> Text -> Blocks"""  #385 (line in Coconut source)
    return _coconut_tail_call_of(Blocks)([CodeBlock(attr, s),])  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(codeBlockWith)  #384 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def codeBlock(s: str) -> Blocks:  #389 (line in Coconut source)
    """codeBlock :: Text -> Blocks"""  #390 (line in Coconut source)
    return _coconut_tail_call_of(codeBlockWith)(nullAttr, s)  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(codeBlock)  #389 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def rawBlock(form: str, s: str) -> Blocks:  #394 (line in Coconut source)
    """rawBlock :: Text -> Text -> Blocks"""  #395 (line in Coconut source)
    return _coconut_tail_call_of(Blocks)([RawBlock(Format(form), s),])  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawBlock)  #394 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def blockQuote(x: AnyBlocks) -> Blocks:  #399 (line in Coconut source)
    """blockQuote :: Blocks -> Blocks"""  #400 (line in Coconut source)
    return _coconut_tail_call_of(Blocks)([BlockQuote(_blocks(x)),])  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blockQuote)  #399 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def orderedListWith(attributes: ListAttributes, items: _coconut.typing.Iterable[AnyBlocks]) -> Blocks:  #404 (line in Coconut source)
    """orderedListWith :: ListAttributes -> [Blocks] -> Blocks"""  #405 (line in Coconut source)
    return _coconut_tail_call_of(Blocks)([OrderedList(attributes, list(map(_blocks, items))),])  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderedListWith)  #404 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def orderedList(items: _coconut.typing.Iterable[AnyBlocks]) -> Blocks:  #409 (line in Coconut source)
    """orderedList :: [Blocks] -> Blocks"""  #410 (line in Coconut source)
    return _coconut_tail_call_of(orderedListWith)((1, DefaultStyle(), DefaultDelim()), items)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderedList)  #409 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def bulletList(items: _coconut.typing.Iterable[AnyBlocks]) -> Blocks:  #414 (line in Coconut source)
    """bulletList :: [Blocks] -> Blocks"""  #415 (line in Coconut source)
    return _coconut_tail_call_of(Blocks)([BulletList(list(map(_blocks, items))),])  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bulletList)  #414 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def definitionList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[AnyInlines, _coconut.typing.Iterable[AnyBlocks]])]) -> Blocks:  #419 (line in Coconut source)
    """definitionList :: [(Inlines, [Blocks])] -> Blocks"""  #420 (line in Coconut source)
    return _coconut_tail_call_of(Blocks)([DefinitionList([  #421 (line in Coconut source)
        (_inlines(term), list(map(_blocks, meanings))) for term, meanings in items]),])  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(definitionList)  #419 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def header(level: int, x: AnyInlines) -> Blocks:  #426 (line in Coconut source)
    """header :: Int -> Inlines -> Blocks"""  #427 (line in Coconut source)
    return _coconut_tail_call_of(headerWith)(nullAttr, level, x)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #426 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def headerWith(attr: Attr, level: int, x: AnyInlines) -> Blocks:  #431 (line in Coconut source)
    """headerWith :: Attr -> Int -> Inlines -> Blocks"""  #432 (line in Coconut source)
    return _coconut_tail_call_of(Blocks)([Header(level, attr, _inlines(x)),])  #433 (line in Coconut source)


#: horizontalRule :: Blocks
if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerWith)  #431 (line in Coconut source)


horizontalRule: Blocks = Blocks([HorizontalRule(),])  #437 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #437 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def divWith(attr: Attr, x: AnyBlocks) -> Blocks:  #440 (line in Coconut source)
    """divWith :: Attr -> Blocks -> Blocks"""  #441 (line in Coconut source)
    return _coconut_tail_call_of(Blocks)([Div(attr, _blocks(x)),])  #442 (line in Coconut source)


# Figures and tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divWith)  #440 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def caption(short: Maybe[ShortCaption], x: AnyBlocks) -> Caption:  #448 (line in Coconut source)
    """caption :: Maybe ShortCaption -> Blocks -> Caption"""  #449 (line in Coconut source)
    return _coconut_tail_call_of(Caption)(short, _blocks(x))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(caption)  #448 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def simpleCaption(x: AnyBlocks) -> Caption:  #453 (line in Coconut source)
    """simpleCaption :: Blocks -> Caption"""  #454 (line in Coconut source)
    return _coconut_tail_call_of(caption)(nothing, x)  #455 (line in Coconut source)


#: emptyCaption :: Caption
if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleCaption)  #453 (line in Coconut source)


emptyCaption: Caption = Caption(nothing, [])  #459 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #459 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def figure(capt: Caption, x: AnyBlocks) -> Blocks:  #462 (line in Coconut source)
    """figure :: Caption -> Blocks -> Blocks"""  #463 (line in Coconut source)
    return _coconut_tail_call_of(figureWith)(nullAttr, capt, x)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(figure)  #462 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def figureWith(attr: Attr, capt: Caption, x: AnyBlocks) -> Blocks:  #467 (line in Coconut source)
    """figureWith :: Attr -> Caption -> Blocks -> Blocks"""  #468 (line in Coconut source)
    return _coconut_tail_call_of(Blocks)([Figure(attr, capt, _blocks(x)),])  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(figureWith)  #467 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def simpleFigure(title: AnyInlines, url: str, hover: str) -> Blocks:  #472 (line in Coconut source)
    """simpleFigure :: Inlines -> Text -> Text -> Blocks -- an image with a caption"""  #473 (line in Coconut source)
    return _coconut_tail_call_of(simpleFigureWith)(nullAttr, title, url, hover)  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleFigure)  #472 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def simpleFigureWith(attr: Attr, title: AnyInlines, url: str, hover: str) -> Blocks:  #477 (line in Coconut source)
    """simpleFigureWith :: Attr -> Inlines -> Text -> Text -> Blocks"""  #478 (line in Coconut source)
    return _coconut_tail_call_of(figure)(simpleCaption(plain(title)), plain(imageWith(attr, url, hover, "")))  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleFigureWith)  #477 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def cellWith(  #482 (line in Coconut source)
    attr: Attr,  #483 (line in Coconut source)
    alignment: Alignment,  #484 (line in Coconut source)
    height: int,  #485 (line in Coconut source)
    width: int,  #486 (line in Coconut source)
    x: AnyBlocks  #487 (line in Coconut source)
    ) -> Cell:  #488 (line in Coconut source)
    """cellWith :: Attr -> Alignment -> RowSpan -> ColSpan -> Blocks -> Cell"""  #489 (line in Coconut source)
    return _coconut_tail_call_of(Cell)(attr, alignment, RowSpan(height), ColSpan(width), _blocks(x))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cellWith)  #482 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def cell(alignment: Alignment, height: int, width: int, x: AnyBlocks) -> Cell:  #493 (line in Coconut source)
    """cell :: Alignment -> RowSpan -> ColSpan -> Blocks -> Cell"""  #494 (line in Coconut source)
    return _coconut_tail_call_of(cellWith)(nullAttr, alignment, height, width, x)  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cell)  #493 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def simpleCell(x: AnyBlocks) -> Cell:  #498 (line in Coconut source)
    """simpleCell :: Blocks -> Cell"""  #499 (line in Coconut source)
    return _coconut_tail_call_of(cell)(AlignDefault(), 1, 1, x)  #500 (line in Coconut source)


#: emptyCell :: Cell
if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleCell)  #498 (line in Coconut source)


emptyCell: Cell = simpleCell(Blocks([]))  #504 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #504 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def table(  #507 (line in Coconut source)
    capt: Caption,  #508 (line in Coconut source)
    columns: _coconut.typing.Sequence[ColSpec],  #509 (line in Coconut source)
    tableHead: TableHead,  #510 (line in Coconut source)
    bodies: _coconut.typing.Sequence[TableBody],  #511 (line in Coconut source)
    tableFoot: TableFoot  #512 (line in Coconut source)
    ) -> Blocks:  #513 (line in Coconut source)
    """table :: Caption -> [ColSpec] -> TableHead -> [TableBody] -> TableFoot -> Blocks"""  #514 (line in Coconut source)
    return _coconut_tail_call_of(tableWith)(nullAttr, capt, columns, tableHead, bodies, tableFoot)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #507 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def tableWith(  #518 (line in Coconut source)
    attr: Attr,  #519 (line in Coconut source)
    capt: Caption,  #520 (line in Coconut source)
    columns: _coconut.typing.Sequence[ColSpec],  #521 (line in Coconut source)
    tableHead: TableHead,  #522 (line in Coconut source)
    bodies: _coconut.typing.Sequence[TableBody],  #523 (line in Coconut source)
    tableFoot: TableFoot  #524 (line in Coconut source)
    ) -> Blocks:  #525 (line in Coconut source)
    """
    tableWith :: Attr -> Caption -> [ColSpec] -> TableHead -> [TableBody] -> TableFoot -> Blocks
    -- with its rows all made as wide as its columns
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(Blocks)([Table(  #530 (line in Coconut source)
        attr,  #531 (line in Coconut source)
        capt,  #532 (line in Coconut source)
        columns,  #533 (line in Coconut source)
        normalizeTableHead(len(columns), tableHead),  #534 (line in Coconut source)
        list(map(_coconut_partial(normalizeTableBody, len(columns)), bodies)),  #535 (line in Coconut source)
        normalizeTableFoot(len(columns), tableFoot)),])  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableWith)  #518 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def simpleTable(headers: _coconut.typing.Sequence[AnyBlocks], rows: _coconut.typing.Sequence[_coconut.typing.Sequence[AnyBlocks]]) -> Blocks:  #540 (line in Coconut source)
    """
    simpleTable :: [Blocks] -> [[Blocks]] -> Blocks
    -- a table of rows, without a head if there are no headers
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(table)(  #545 (line in Coconut source)
        emptyCaption,  #546 (line in Coconut source)
        [(AlignDefault(), ColWidthDefault()),] * max(map(len, [headers, *rows])),  #547 (line in Coconut source)
        TableHead(nullAttr, [_simple_row(headers),] if headers else []),  #548 (line in Coconut source)
        [TableBody(nullAttr, RowHeadColumns(0), [], list(map(_simple_row, rows))),],  #549 (line in Coconut source)
        TableFoot(nullAttr, []))  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleTable)  #540 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def _simple_row(cells: _coconut.typing.Sequence[AnyBlocks]) -> Row:  #554 (line in Coconut source)
    return _coconut_tail_call_of(Row)(nullAttr, list(map(simpleCell, cells)))  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple_row)  #554 (line in Coconut source)


if TYPE_CHECKING:  #557 (line in Coconut source)
    @_coconut_tco  #557 (line in Coconut source)
    def normalizeTableHead(width: int, tableHead: TableHead) -> TableHead:  #557 (line in Coconut source)
        """
    normalizeTableHead :: Int -> TableHead -> TableHead
    -- for a table with this many columns, as the next two are: cells that don't
    --  fit are cut, and missing ones added
    """  #557 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #557 (line in Coconut source)
            if _coconut.isinstance(tableHead, _coconut.unhandled_data_type(TableHead, 2)[0] or TableHead):  #557 (line in Coconut source)
                pass  #557 (line in Coconut source)
            else:  #557 (line in Coconut source)
                _coconut.match_must_be_total(tableHead)  #557 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, TableHead, 'TableHead', 2)  # type: _coconut_matched_fields  #564 (line in Coconut source)
        if _coconut.isinstance(tableHead, TableHead):  #564 (line in Coconut source)
            attr = _coconut.data_fields_tuple(_coconut.fields_of(TableHead)(tableHead))[0]  #564 (line in Coconut source)
            rows = _coconut.data_fields_tuple(_coconut.fields_of(TableHead)(tableHead))[1]  #564 (line in Coconut source)
            return TableHead(attr, _normal_rows(width, 0, rows))  #564 (line in Coconut source)


        raise _coconut.NotImplementedError  #557 (line in Coconut source)
else:  #557 (line in Coconut source)
    @_coconut_tco  #557 (line in Coconut source)
    @_coconut_match_params('2 width, tableHead', {"width": 'int', "tableHead": 'TableHead', "return": 'TableHead'})  #557 (line in Coconut source)
    def normalizeTableHead(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #557 (line in Coconut source)
        """
    normalizeTableHead :: Int -> TableHead -> TableHead
    -- for a table with this many columns, as the next two are: cells that don't
    --  fit are cut, and missing ones added
    """  #557 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #557 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #557 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #557 (line in Coconut source)
        if not _coconut_match_check_11:  #564 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("width" not in _coconut_match_kwargs):  #564 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[0]  #564 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1]  #564 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, TableHead if TYPE_CHECKING or _coconut_type(TableHead) is _coconut_type else _coconut_checkable(TableHead)):  #564 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, TableHead, 'TableHead', 2)  # type: _coconut_matched_fields  #564 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #564 (line in Coconut source)
                        _coconut_match_set_name_attr = _coconut_match_temp_77[0]  #564 (line in Coconut source)
                        _coconut_match_set_name_rows = _coconut_match_temp_77[1]  #564 (line in Coconut source)
                        if not _coconut_match_kwargs:  #564 (line in Coconut source)
                            _coconut_match_check_11 = True  #564 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_77 is None:  #564 (line in Coconut source)
                        _coconut_match_check_11 = None  #564 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_76, TableHead, 'TableHead', 2, ())  #564 (line in Coconut source)
            if _coconut_match_check_11:  #564 (line in Coconut source)
                width = _coconut_match_set_name_width  #564 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #564 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #564 (line in Coconut source)

                return _coconut_tail_call_of(TableHead)(attr, _normal_rows(width, 0, rows))  #564 (line in Coconut source)



        if not _coconut_match_check_11:  #557 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def normalizeTableHead', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_11 is None and _coconut_match_left_out_3)  #557 (line in Coconut source)




if TYPE_CHECKING:  #567 (line in Coconut source)
    @_coconut_tco  #567 (line in Coconut source)
    def normalizeTableBody(width: int, body: TableBody) -> TableBody:  #567 (line in Coconut source)
        """normalizeTableBody :: Int -> TableBody -> TableBody"""  #567 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #567 (line in Coconut source)
            if _coconut.isinstance(body, _coconut.unhandled_data_type(TableBody, 4)[0] or TableBody):  #567 (line in Coconut source)
                pass  #567 (line in Coconut source)
            else:  #567 (line in Coconut source)
                _coconut.match_must_be_total(body)  #567 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, TableBody, 'TableBody', 4)  # type: _coconut_matched_fields  #570 (line in Coconut source)
        if _coconut.isinstance(body, TableBody):  #570 (line in Coconut source)
            attr = _coconut.data_fields_tuple(_coconut.fields_of(TableBody)(body))[0]  #570 (line in Coconut source)
            heads = _coconut.data_fields_tuple(_coconut.fields_of(TableBody)(body))[1]  #570 (line in Coconut source)
            headRows = _coconut.data_fields_tuple(_coconut.fields_of(TableBody)(body))[2]  #570 (line in Coconut source)
            rows = _coconut.data_fields_tuple(_coconut.fields_of(TableBody)(body))[3]  #570 (line in Coconut source)
            _coconut_where_heads_wide_0 = max(0, min(width, heads))  #577 (line in Coconut source)


            return TableBody(  #571 (line in Coconut source)
                attr,  #572 (line in Coconut source)
                RowHeadColumns(_coconut_where_heads_wide_0),  #573 (line in Coconut source)
                _normal_rows(width, 0, headRows),  #574 (line in Coconut source)
                _normal_rows(width, _coconut_where_heads_wide_0, rows))  #575 (line in Coconut source)

        raise _coconut.NotImplementedError  #567 (line in Coconut source)
else:  #567 (line in Coconut source)
    @_coconut_tco  #567 (line in Coconut source)
    @_coconut_match_params('2 width, body', {"width": 'int', "body": 'TableBody', "return": 'TableBody'})  #567 (line in Coconut source)
    def normalizeTableBody(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #567 (line in Coconut source)
        """normalizeTableBody :: Int -> TableBody -> TableBody"""  #567 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #567 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #567 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #567 (line in Coconut source)
        if not _coconut_match_check_12:  #570 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("width" not in _coconut_match_kwargs):  #570 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[0]  #570 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1]  #570 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, TableBody if TYPE_CHECKING or _coconut_type(TableBody) is _coconut_type else _coconut_checkable(TableBody)):  #570 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_78, TableBody, 'TableBody', 4)  # type: _coconut_matched_fields  #570 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #570 (line in Coconut source)
                        _coconut_match_set_name_attr = _coconut_match_temp_79[0]  #570 (line in Coconut source)
                        _coconut_match_set_name_heads = _coconut_match_temp_79[1]  #570 (line in Coconut source)
                        _coconut_match_set_name_headRows = _coconut_match_temp_79[2]  #570 (line in Coconut source)
                        _coconut_match_set_name_rows = _coconut_match_temp_79[3]  #570 (line in Coconut source)
                        if not _coconut_match_kwargs:  #570 (line in Coconut source)
                            _coconut_match_check_12 = True  #570 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_79 is None:  #570 (line in Coconut source)
                        _coconut_match_check_12 = None  #570 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_78, TableBody, 'TableBody', 4, ())  #570 (line in Coconut source)
            if _coconut_match_check_12:  #570 (line in Coconut source)
                width = _coconut_match_set_name_width  #570 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #570 (line in Coconut source)
                heads = _coconut_match_set_name_heads  #570 (line in Coconut source)
                headRows = _coconut_match_set_name_headRows  #570 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #570 (line in Coconut source)

                _coconut_where_heads_wide_0 = max(0, min(width, heads))  #577 (line in Coconut source)


                return _coconut_tail_call_of(TableBody)(  #571 (line in Coconut source)
                    attr,  #572 (line in Coconut source)
                    RowHeadColumns(_coconut_where_heads_wide_0),  #573 (line in Coconut source)
                    _normal_rows(width, 0, headRows),  #574 (line in Coconut source)
                    _normal_rows(width, _coconut_where_heads_wide_0, rows))  #575 (line in Coconut source)


        if not _coconut_match_check_12:  #567 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def normalizeTableBody', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_12 is None and _coconut_match_left_out_4)  #567 (line in Coconut source)




if TYPE_CHECKING:  #580 (line in Coconut source)
    @_coconut_tco  #580 (line in Coconut source)
    def normalizeTableFoot(width: int, tableFoot: TableFoot) -> TableFoot:  #580 (line in Coconut source)
        """normalizeTableFoot :: Int -> TableFoot -> TableFoot"""  #580 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #580 (line in Coconut source)
            if _coconut.isinstance(tableFoot, _coconut.unhandled_data_type(TableFoot, 2)[0] or TableFoot):  #580 (line in Coconut source)
                pass  #580 (line in Coconut source)
            else:  #580 (line in Coconut source)
                _coconut.match_must_be_total(tableFoot)  #580 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, TableFoot, 'TableFoot', 2)  # type: _coconut_matched_fields  #583 (line in Coconut source)
        if _coconut.isinstance(tableFoot, TableFoot):  #583 (line in Coconut source)
            attr = _coconut.data_fields_tuple(_coconut.fields_of(TableFoot)(tableFoot))[0]  #583 (line in Coconut source)
            rows = _coconut.data_fields_tuple(_coconut.fields_of(TableFoot)(tableFoot))[1]  #583 (line in Coconut source)
            return TableFoot(attr, _normal_rows(width, 0, rows))  #583 (line in Coconut source)


        raise _coconut.NotImplementedError  #580 (line in Coconut source)
else:  #580 (line in Coconut source)
    @_coconut_tco  #580 (line in Coconut source)
    @_coconut_match_params('2 width, tableFoot', {"width": 'int', "tableFoot": 'TableFoot', "return": 'TableFoot'})  #580 (line in Coconut source)
    def normalizeTableFoot(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #580 (line in Coconut source)
        """normalizeTableFoot :: Int -> TableFoot -> TableFoot"""  #580 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #580 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #580 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #580 (line in Coconut source)
        if not _coconut_match_check_13:  #583 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("width" not in _coconut_match_kwargs):  #583 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[0]  #583 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1]  #583 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_80, TableFoot if TYPE_CHECKING or _coconut_type(TableFoot) is _coconut_type else _coconut_checkable(TableFoot)):  #583 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_80, TableFoot, 'TableFoot', 2)  # type: _coconut_matched_fields  #583 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #583 (line in Coconut source)
                        _coconut_match_set_name_attr = _coconut_match_temp_81[0]  #583 (line in Coconut source)
                        _coconut_match_set_name_rows = _coconut_match_temp_81[1]  #583 (line in Coconut source)
                        if not _coconut_match_kwargs:  #583 (line in Coconut source)
                            _coconut_match_check_13 = True  #583 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_81 is None:  #583 (line in Coconut source)
                        _coconut_match_check_13 = None  #583 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_80, TableFoot, 'TableFoot', 2, ())  #583 (line in Coconut source)
            if _coconut_match_check_13:  #583 (line in Coconut source)
                width = _coconut_match_set_name_width  #583 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #583 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #583 (line in Coconut source)

                return _coconut_tail_call_of(TableFoot)(attr, _normal_rows(width, 0, rows))  #583 (line in Coconut source)



        if not _coconut_match_check_13:  #580 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def normalizeTableFoot', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_13 is None and _coconut_match_left_out_5)  #580 (line in Coconut source)




@_coconut_tco  #586 (line in Coconut source)
def _normal_rows(width: int, heads: int, rows: _coconut.typing.Sequence[Row]) -> _coconut.typing.Sequence[Row]:  #586 (line in Coconut source)
    """Rows that are this wide, where no cell of the first columns goes beyond those."""  #587 (line in Coconut source)
    return _coconut_tail_call_of((list))((map)(_coconut.operator.itemgetter((1)), _coconut_iter_getitem(scan(  #588 (line in Coconut source)
        lambda last, row: _normal_row(last[0], row),  #589 (line in Coconut source)
        clipRows(rows),  #590 (line in Coconut source)
        (([RowSpan(1),] * heads, [RowSpan(1),] * (width - heads)), Row(nullAttr, []))), _coconut.slice(1, None))))  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normal_rows)  #586 (line in Coconut source)


def _normal_row(  #595 (line in Coconut source)
    hangs: (_coconut.typing.Tuple[_coconut.typing.Sequence[RowSpan], _coconut.typing.Sequence[RowSpan]]),  #596 (line in Coconut source)
    row: Row) -> (  #597 (line in Coconut source)
    _coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut.typing.Sequence[RowSpan], _coconut.typing.Sequence[RowSpan]]), Row]):  #598 (line in Coconut source)
    """A row, below cells that hang this far into it and the rows after it."""  #599 (line in Coconut source)
    _coconut_where_padded_0 = [*row.cells, *([emptyCell,] * (len(hangs[0]) + len(hangs[1])))]  #603 (line in Coconut source)
    _coconut_where_head_hang_0, _coconut_where_head_0, _coconut_where_others_0 = placeRowSection(hangs[0], _coconut_where_padded_0)  #604 (line in Coconut source)
    _coconut_where_body_hang_0, _coconut_where_body_0, _coconut_where___0 = placeRowSection(hangs[1], _coconut_where_others_0)  #605 (line in Coconut source)


    return ((_coconut_where_head_hang_0, _coconut_where_body_hang_0)  #600 (line in Coconut source)
        , Row(row.attr, [*_coconut_where_head_0, *_coconut_where_body_0]))  #601 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normal_row)  #595 (line in Coconut source)


@_coconut_tco  #608 (line in Coconut source)
def placeRowSection(  #608 (line in Coconut source)
    hang: _coconut.typing.Sequence[RowSpan],  #609 (line in Coconut source)
    cells: _coconut.typing.Sequence[Cell]) -> (  #610 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Sequence[RowSpan], _coconut.typing.Sequence[Cell], _coconut.typing.Sequence[Cell]]):  #611 (line in Coconut source)
    """
    placeRowSection :: [RowSpan] -> [Cell] -> ([RowSpan], [Cell], [Cell])
    -- put cells below a row, each of whose columns goes on for this many rows
    --  (1 if it ends there). It gives the same for the next row, the cells that
    --  went here, made narrow enough, and those that are left
    """  #617 (line in Coconut source)
    return _coconut_tail_call_of(_place)(hang, cells, (), ())  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(placeRowSection)  #608 (line in Coconut source)


if TYPE_CHECKING:  #621 (line in Coconut source)
    @_coconut_tco  #621 (line in Coconut source)
    def _place(hang: _coconut.typing.Sequence[RowSpan], cells: _coconut.typing.Sequence[Cell], new_hang: _coconut.typing.Sequence[RowSpan], placed: _coconut.typing.Sequence[Cell]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[RowSpan], _coconut.typing.Sequence[Cell], _coconut.typing.Sequence[Cell]]):  #621 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((hang,)))  #628 (line in Coconut source)
        _coconut_case_item_23 = hang  #628 (line in Coconut source)
        if _coconut.bool():  #628 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_23, (_coconut.str, _coconut.bytes))  #628 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_23) >= 1  #628 (line in Coconut source)
            h = _coconut_case_item_23[0]  # pyright: ignore[reportGeneralTypeIssues]  #628 (line in Coconut source)
            _coconut_case_hang_0 = _coconut.list(_coconut_case_item_23)[1:]  #628 (line in Coconut source)
            if h > 1:  #628 (line in Coconut source)
                return _place(_coconut_case_hang_0, cells, (*new_hang, RowSpan(h - 1)), placed)  #629 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((hang,)))  #630 (line in Coconut source)
        _coconut_case_item_24 = hang  #630 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((cells,)))  #630 (line in Coconut source)
        _coconut_case_item_25 = cells  #630 (line in Coconut source)
        if _coconut.bool():  #630 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_24, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_24, (_coconut.str, _coconut.bytes))  #630 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_24) >= 1  #630 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_25, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_25, (_coconut.str, _coconut.bytes))  #630 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_25) >= 1  #630 (line in Coconut source)
            _coconut_case_hang_1 = _coconut_case_item_24  #630 (line in Coconut source)
            c = _coconut_case_item_25[0]  # pyright: ignore[reportGeneralTypeIssues]  #630 (line in Coconut source)
            _coconut_case_cells_0 = _coconut.list(_coconut_case_item_25)[1:]  #630 (line in Coconut source)
            _coconut_where_room_0 = (  #637 (line in Coconut source)
                (len)(  #641 (line in Coconut source)
                (list)(  #640 (line in Coconut source)
                (takewhile)(_coconut_complex_partial(_coconut.operator.eq, {1: 1}, 2, ()), _coconut_case_hang_1))))  #639 (line in Coconut source)
            _coconut_where_width_0 = min(_coconut_where_room_0, max(1, c.colSpan))  #643 (line in Coconut source)
            return _place(_coconut_case_hang_1[_coconut_where_width_0:],  #631 (line in Coconut source)
                _coconut_case_cells_0,  #633 (line in Coconut source)
                (*new_hang, *([c.rowSpan,] * _coconut_where_width_0)),  #634 (line in Coconut source)
                (*placed, T.cast(T.Any, c)._replace(colSpan=ColSpan(_coconut_where_width_0))))  #635 (line in Coconut source)

        return (list(new_hang), list(placed), cells)  #644 (line in Coconut source)


else:  #621 (line in Coconut source)
    @_coconut_tco  #621 (line in Coconut source)
    @_coconut_match_params('0 hang, cells, new_hang, placed', {"hang": '_coconut.typing.Sequence[RowSpan]', "cells": '_coconut.typing.Sequence[Cell]', "new_hang": '_coconut.typing.Sequence[RowSpan]', "placed": '_coconut.typing.Sequence[Cell]', "return": '(_coconut.typing.Tuple[_coconut.typing.Sequence[RowSpan], _coconut.typing.Sequence[Cell], _coconut.typing.Sequence[Cell]])'})  #621 (line in Coconut source)
    def _place(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #621 (line in Coconut source)

        while True:  #621 (line in Coconut source)
            _coconut_match_check_14 = False  # type: _coconut.bool  #621 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #621 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #621 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #621 (line in Coconut source)
            if not _coconut_match_check_14:  #628 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #628 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("cells" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("new_hang" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("placed" in _coconut_match_kwargs)):  #628 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[0]  #628 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cells")  #628 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("new_hang")  #628 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("placed")  #628 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list) or _coconut.isinstance(_coconut_match_temp_82, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_82, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_82) >= 1):  #628 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_82[0]  #628 (line in Coconut source)
                        _coconut_match_set_name_cells = _coconut_match_temp_83  #628 (line in Coconut source)
                        _coconut_match_set_name_new_hang = _coconut_match_temp_84  #628 (line in Coconut source)
                        _coconut_match_set_name_placed = _coconut_match_temp_85  #628 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut.list(_coconut_match_temp_82)[1:]  #628 (line in Coconut source)
                        _coconut_match_set_name_hang = _coconut_match_temp_86  #628 (line in Coconut source)
                        if not _coconut_match_kwargs:  #628 (line in Coconut source)
                            _coconut_match_check_14 = True  #628 (line in Coconut source)
                if _coconut_match_check_14:  #628 (line in Coconut source)
                    h = _coconut_match_set_name_h  #628 (line in Coconut source)
                    hang = _coconut_match_set_name_hang  #628 (line in Coconut source)
                    cells = _coconut_match_set_name_cells  #628 (line in Coconut source)
                    new_hang = _coconut_match_set_name_new_hang  #628 (line in Coconut source)
                    placed = _coconut_match_set_name_placed  #628 (line in Coconut source)
                    if h > 1:  #628 (line in Coconut source)
                        if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_82, _coconut.str_like_types)):  #628 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([h] + hang, cells, new_hang, placed if h > 1)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #628 (line in Coconut source)

                        try:  #629 (line in Coconut source)
                            _coconut_tre_check_0 = _place is _coconut_recursive_func_0  #629 (line in Coconut source)
                        except _coconut.NameError:  #629 (line in Coconut source)
                            _coconut_tre_check_0 = False  #629 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #629 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (hang, cells, (*new_hang, RowSpan(h - 1)), placed,), {}  #629 (line in Coconut source)
                            continue  #629 (line in Coconut source)
                        else:  #629 (line in Coconut source)
                            return _coconut_tail_call_of(_place)(hang, cells, (*new_hang, RowSpan(h - 1)), placed)  #629 (line in Coconut source)

                    else:  #628 (line in Coconut source)
                        _coconut_match_check_14 = False  #628 (line in Coconut source)

            if not _coconut_match_check_14:  #630 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #630 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("hang" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("new_hang" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("placed" in _coconut_match_kwargs)):  #630 (line in Coconut source)
                    _coconut_match_set_name_hang = _coconut_match_args[0]  #630 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[0]  #630 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[1]  #630 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("new_hang")  #630 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("placed")  #630 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_87, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_87, _coconut.list) or _coconut.isinstance(_coconut_match_temp_87, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_87, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_87) >= 1) and ((_coconut.isinstance(_coconut_match_temp_88, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_88, _coconut.list) or _coconut.isinstance(_coconut_match_temp_88, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_88, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_88) >= 1):  #630 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_88[0]  #630 (line in Coconut source)
                        _coconut_match_set_name_new_hang = _coconut_match_temp_89  #630 (line in Coconut source)
                        _coconut_match_set_name_placed = _coconut_match_temp_90  #630 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut.list(_coconut_match_temp_88)[1:]  #630 (line in Coconut source)
                        _coconut_match_set_name_cells = _coconut_match_temp_91  #630 (line in Coconut source)
                        if not _coconut_match_kwargs:  #630 (line in Coconut source)
                            _coconut_match_check_14 = True  #630 (line in Coconut source)
                if _coconut_match_check_14:  #630 (line in Coconut source)
                    hang = _coconut_match_set_name_hang  #630 (line in Coconut source)
                    c = _coconut_match_set_name_c  #630 (line in Coconut source)
                    cells = _coconut_match_set_name_cells  #630 (line in Coconut source)
                    new_hang = _coconut_match_set_name_new_hang  #630 (line in Coconut source)
                    placed = _coconut_match_set_name_placed  #630 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_87, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_87, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_87, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_88, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_88, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_88, _coconut.str_like_types)):  #630 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([_] + _ as hang, [c] + cells, new_hang, placed)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #630 (line in Coconut source)

                    _coconut_where_room_0 = ((len)(  #641 (line in Coconut source)
                        (list)(  #640 (line in Coconut source)
                        (takewhile)(_coconut_complex_partial(_coconut.operator.eq, {1: 1}, 2, ()), hang))))  #639 (line in Coconut source)
                    _coconut_where_width_0 = min(_coconut_where_room_0, max(1, c.colSpan))  #643 (line in Coconut source)
                    try:  #631 (line in Coconut source)
                        _coconut_tre_check_0 = _place is _coconut_recursive_func_0  #631 (line in Coconut source)
                    except _coconut.NameError:  #631 (line in Coconut source)
                        _coconut_tre_check_0 = False  #631 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #631 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #631 (line in Coconut source)
                            hang[_coconut_where_width_0:], cells,  #632 (line in Coconut source)
                            (*new_hang, *([c.rowSpan,] * _coconut_where_width_0)),  #634 (line in Coconut source)
                            (*placed, T.cast(T.Any, c)._replace(colSpan=ColSpan(_coconut_where_width_0))),), {}  #635 (line in Coconut source)
                        continue  #631 (line in Coconut source)
                    else:  #631 (line in Coconut source)
                        return _coconut_tail_call_of(_place)(  #631 (line in Coconut source)
                            hang[_coconut_where_width_0:],  #632 (line in Coconut source)
                            cells,  #633 (line in Coconut source)
                            (*new_hang, *([c.rowSpan,] * _coconut_where_width_0)),  #634 (line in Coconut source)
                            (*placed, T.cast(T.Any, c)._replace(colSpan=ColSpan(_coconut_where_width_0))))  #635 (line in Coconut source)



            if not _coconut_match_check_14:  #644 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #644 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("cells" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("new_hang" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("placed" in _coconut_match_kwargs)):  #644 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cells")  #644 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("new_hang")  #644 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("placed")  #644 (line in Coconut source)
                    _coconut_match_set_name_cells = _coconut_match_temp_92  #644 (line in Coconut source)
                    _coconut_match_set_name_new_hang = _coconut_match_temp_93  #644 (line in Coconut source)
                    _coconut_match_set_name_placed = _coconut_match_temp_94  #644 (line in Coconut source)
                    if not _coconut_match_kwargs:  #644 (line in Coconut source)
                        _coconut_match_check_14 = True  #644 (line in Coconut source)
                if _coconut_match_check_14:  #644 (line in Coconut source)
                    cells = _coconut_match_set_name_cells  #644 (line in Coconut source)
                    new_hang = _coconut_match_set_name_new_hang  #644 (line in Coconut source)
                    placed = _coconut_match_set_name_placed  #644 (line in Coconut source)

                    return (list(new_hang), list(placed), cells)  #644 (line in Coconut source)



            if _coconut_match_check_14 is False:  #621 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _place', _coconut_match_args, _coconut_match_kwargs)  #621 (line in Coconut source)
            return None  #621 (line in Coconut source)

    _coconut_recursive_func_0 = _place  #621 (line in Coconut source)



def clipRows(rows: _coconut.typing.Sequence[Row]) -> _coconut.typing.Sequence[Row]:  #647 (line in Coconut source)
    """
    clipRows :: [Row] -> [Row]
    -- with cells that don't go beyond the last row
    """  #651 (line in Coconut source)
    return [  #652 (line in Coconut source)
        T.cast(T.Any, row)._replace(cells=[  #653 (line in Coconut source)
            T.cast(T.Any, c)._replace(  #654 (line in Coconut source)
                rowSpan=RowSpan(min(len(rows) - i, max(1, c.rowSpan))))  #655 (line in Coconut source)
            for c in row.cells])  #657 (line in Coconut source)
        for i, row in enumerate(rows)]  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clipRows)  #647 (line in Coconut source)


__all__ = [  #663 (line in Coconut source)
    "AnyInlines",  #664 (line in Coconut source)
    "AnyBlocks",  #665 (line in Coconut source)
    "Inlines",  #666 (line in Coconut source)
    "Blocks",  #667 (line in Coconut source)
    "singleton",  #668 (line in Coconut source)
    "fromList",  #669 (line in Coconut source)
    "toList",  #670 (line in Coconut source)
    "isNull",  #671 (line in Coconut source)
    "trimInlines",  #672 (line in Coconut source)
    "doc",  #673 (line in Coconut source)
    "toMetaValue",  #674 (line in Coconut source)
    "setMeta",  #675 (line in Coconut source)
    "deleteMeta",  #676 (line in Coconut source)
    "setTitle",  #677 (line in Coconut source)
    "setAuthors",  #678 (line in Coconut source)
    "setDate",  #679 (line in Coconut source)
    "text",  #680 (line in Coconut source)
    "str_",  #681 (line in Coconut source)
    "emph",  #682 (line in Coconut source)
    "underline",  #683 (line in Coconut source)
    "strong",  #684 (line in Coconut source)
    "strikeout",  #685 (line in Coconut source)
    "superscript",  #686 (line in Coconut source)
    "subscript",  #687 (line in Coconut source)
    "smallcaps",  #688 (line in Coconut source)
    "singleQuoted",  #689 (line in Coconut source)
    "doubleQuoted",  #690 (line in Coconut source)
    "cite",  #691 (line in Coconut source)
    "codeWith",  #692 (line in Coconut source)
    "code",  #693 (line in Coconut source)
    "space",  #694 (line in Coconut source)
    "softbreak",  #695 (line in Coconut source)
    "linebreak",  #696 (line in Coconut source)
    "math",  #697 (line in Coconut source)
    "displayMath",  #698 (line in Coconut source)
    "rawInline",  #699 (line in Coconut source)
    "link",  #700 (line in Coconut source)
    "linkWith",  #701 (line in Coconut source)
    "image",  #702 (line in Coconut source)
    "imageWith",  #703 (line in Coconut source)
    "note",  #704 (line in Coconut source)
    "spanWith",  #705 (line in Coconut source)
    "para",  #706 (line in Coconut source)
    "plain",  #707 (line in Coconut source)
    "lineBlock",  #708 (line in Coconut source)
    "codeBlockWith",  #709 (line in Coconut source)
    "codeBlock",  #710 (line in Coconut source)
    "rawBlock",  #711 (line in Coconut source)
    "blockQuote",  #712 (line in Coconut source)
    "orderedListWith",  #713 (line in Coconut source)
    "orderedList",  #714 (line in Coconut source)
    "bulletList",  #715 (line in Coconut source)
    "definitionList",  #716 (line in Coconut source)
    "header",  #717 (line in Coconut source)
    "headerWith",  #718 (line in Coconut source)
    "horizontalRule",  #719 (line in Coconut source)
    "divWith",  #720 (line in Coconut source)
    "caption",  #721 (line in Coconut source)
    "simpleCaption",  #722 (line in Coconut source)
    "emptyCaption",  #723 (line in Coconut source)
    "figure",  #724 (line in Coconut source)
    "figureWith",  #725 (line in Coconut source)
    "simpleFigure",  #726 (line in Coconut source)
    "simpleFigureWith",  #727 (line in Coconut source)
    "cellWith",  #728 (line in Coconut source)
    "cell",  #729 (line in Coconut source)
    "simpleCell",  #730 (line in Coconut source)
    "emptyCell",  #731 (line in Coconut source)
    "table",  #732 (line in Coconut source)
    "tableWith",  #733 (line in Coconut source)
    "simpleTable",  #734 (line in Coconut source)
    "normalizeTableHead",  #735 (line in Coconut source)
    "normalizeTableBody",  #736 (line in Coconut source)
    "normalizeTableFoot",  #737 (line in Coconut source)
    "placeRowSection",  #738 (line in Coconut source)
    "clipRows"]  #739 (line in Coconut source)
__all__.extend(_Definition.__all__)  # NOQA (re-exported; pyright reads this form)  #741 (line in Coconut source)
