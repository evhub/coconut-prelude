#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x787f94b1

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Text/PrettyPrint/HughesPJ.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.PrettyPrint.HughesPJ: John Hughes's and Simon Peyton Jones's pretty
printing library (the pretty package). prelude.Prettyprinter is the more
modern one.

    from prelude.Text.PrettyPrint import *
    from prelude import operator <>

    def pp(name, args, body) = hang(text(name) <> parens(hsep(punctuate(comma, map(text, args)))), 4, sep(map(text, body)))
    render(pp("f", ["x", "y"], ["return x", "+ y"]))  # f(x, y) return x + y

Documents are put side by side with <> and <+>, and above each other with $$
(which lets the second go on the first one's last line, if it's indented past
its end) and $+$ (which doesn't). sep, cat, fsep, and fcat choose a layout
that fits. All operators have the same precedence in Coconut, unlike in
Haskell, where <> and <+> bind tighter than $$ and $+$.

Long documents are fine, but ones that are nested more than about 100 levels
deep can overflow Python's stack.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #22 (line in Coconut source)
from fractions import Fraction as _Fraction  #23 (line in Coconut source)
from functools import cached_property as _cached_property  #24 (line in Coconut source)

from prelude.base.show import show  #26 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #27 (line in Coconut source)
from prelude.util import deriving  #28 (line in Coconut source)


class _coconut_union_TextDetails(_coconut.union_base):  #31 (line in Coconut source)
    """
    data TextDetails = Chr Char | Str String | PStr String
    -- a piece of output, as fullRender gives it to its function
    """  #35 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Chr], _coconut.typing.Type[Str], _coconut.typing.Type[PStr]], ...]]'  #31 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TextDetails]]'  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        _coconut_union_variants = ('Chr', 'Str', 'PStr')  #31 (line in Coconut source)
_coconut.class_named(_coconut_py_str('TextDetails'))(_coconut_union_TextDetails)  #31 (line in Coconut source)
class Chr(_coconut_union_TextDetails, _coconut.typing.NamedTuple("Chr", [("c", 'str')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('c',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        c: str  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (c,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('c',))  #36 (line in Coconut source)
class Str(_coconut_union_TextDetails, _coconut.typing.NamedTuple("Str", [("s", 'str')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('s',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        s: str  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (s,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('s',))  #37 (line in Coconut source)
class PStr(_coconut_union_TextDetails, _coconut.typing.NamedTuple("PStr", [("p", 'str')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('p',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        p: str  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p',))  #38 (line in Coconut source)


if TYPE_CHECKING:  #31 (line in Coconut source)
    TextDetails = Chr | Str | PStr  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_union_TextDetails.__union_variants__ = (Chr, Str, PStr)  #31 (line in Coconut source)
    _coconut_union_TextDetails.__union__ = _coconut_union_TextDetails  #31 (line in Coconut source)
    TextDetails = _coconut_union_TextDetails  #31 (line in Coconut source)

class _coconut_union_Doc(_coconut.union_base):  #41 (line in Coconut source)
    """
    data Doc
    -- a document; a Monoid, where <> puts documents side by side
    """  #45 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Empty], _coconut.typing.Type[_NilAbove], _coconut.typing.Type[_TextBeside], _coconut.typing.Type[_Nest], _coconut.typing.Type[_Union], _coconut.typing.Type[_NoDoc], _coconut.typing.Type[_Beside], _coconut.typing.Type[_Above]], ...]]'  #41 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Doc]]'  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        _coconut_union_variants = ('_Empty', '_NilAbove', '_TextBeside', '_Nest', '_Union', '_NoDoc', '_Beside', '_Above')  #41 (line in Coconut source)

    @_coconut_tco  #56 (line in Coconut source)
    def __mappend__(self: Doc, other: Doc) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
        return _coconut_tail_call_of(_beside_)(self, False, other)  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    def __mempty__() -> Doc:  #59 (line in Coconut source)
        return empty  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __str__(self: Doc) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)
        return _coconut_tail_call_of(render)(self)  #61 (line in Coconut source)


    def __repr__(self: Doc) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #63 (line in Coconut source)
        return f"<Doc {render(self)!r}>"  #63 (line in Coconut source)


    @_coconut_tco  #65 (line in Coconut source)
    def __show__(self: Doc) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #65 (line in Coconut source)
        return _coconut_tail_call_of(render)(self)  #65 (line in Coconut source)


    def __eq__(self: Doc, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)
        return (isinstance)(other, Doc) and render(self) == render(other)  #67 (line in Coconut source)


    def __ne__(self: Doc, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #69 (line in Coconut source)
        return not self == other  #69 (line in Coconut source)


    def __hash__(self: Doc) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)
        return hash(render(self))  #71 (line in Coconut source)


#: empty :: Doc
#: -- the identity of <>, <+>, $$, and $+$, which takes up no space at all

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #41 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Doc'))(_coconut_union_Doc)  #41 (line in Coconut source)
class _Empty(_coconut_union_Doc, _coconut.collections.namedtuple("_Empty", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class _NilAbove(_coconut_union_Doc, _coconut.typing.NamedTuple("_NilAbove", [("below", 'T.Any')]), _coconut.union_variant):  # a new line, and then below  #47 (line in Coconut source)
    __slots__ = ()  # a new line, and then below  #47 (line in Coconut source)
    _coconut_is_data = True  # a new line, and then below  #47 (line in Coconut source)
    __match_args__ = ('below',)  # a new line, and then below  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # a new line, and then below  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # a new line, and then below  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # a new line, and then below  #47 (line in Coconut source)
    if not TYPE_CHECKING:  # a new line, and then below  #47 (line in Coconut source)
        below: T.Any  # a new line, and then below  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # a new line, and then below  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # a new line, and then below  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # a new line, and then below  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # a new line, and then below  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (below,) = _coconut.data_field_getters(1)  # a new line, and then below  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # a new line, and then below  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('below',))  # a new line, and then below  #47 (line in Coconut source)
class _TextBeside(_coconut_union_Doc, _coconut.typing.NamedTuple("_TextBeside", [("details", 'TextDetails'), ("size", 'int'), ("rest", 'T.Any')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('details', 'size', 'rest')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        details: TextDetails  #48 (line in Coconut source)
        size: int  #48 (line in Coconut source)
        rest: T.Any  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (details, size, rest,) = _coconut.data_field_getters(3)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('details', 'size', 'rest'))  #48 (line in Coconut source)
class _Nest(_coconut_union_Doc, _coconut.typing.NamedTuple("_Nest", [("k", 'int'), ("nested", 'T.Any')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('k', 'nested')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        k: int  #49 (line in Coconut source)
        nested: T.Any  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (k, nested,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('k', 'nested'))  #49 (line in Coconut source)
class _Union(_coconut_union_Doc, _coconut.typing.NamedTuple("_Union", [("wide", 'T.Any'), ("narrow", 'T.Any')]), _coconut.union_variant):  # the same text, laid out in two ways  #50 (line in Coconut source)
    __slots__ = ()  # the same text, laid out in two ways  #50 (line in Coconut source)
    _coconut_is_data = True  # the same text, laid out in two ways  #50 (line in Coconut source)
    __match_args__ = ('wide', 'narrow')  # the same text, laid out in two ways  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # the same text, laid out in two ways  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # the same text, laid out in two ways  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # the same text, laid out in two ways  #50 (line in Coconut source)
    if not TYPE_CHECKING:  # the same text, laid out in two ways  #50 (line in Coconut source)
        wide: T.Any  # the same text, laid out in two ways  #50 (line in Coconut source)
        narrow: T.Any  # the same text, laid out in two ways  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # the same text, laid out in two ways  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # the same text, laid out in two ways  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # the same text, laid out in two ways  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # the same text, laid out in two ways  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (wide, narrow,) = _coconut.data_field_getters(2)  # the same text, laid out in two ways  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # the same text, laid out in two ways  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('wide', 'narrow'))  # the same text, laid out in two ways  #50 (line in Coconut source)
class _NoDoc(_coconut_union_Doc, _coconut.collections.namedtuple("_NoDoc", ()), _coconut.union_variant):  # no layouts at all  #51 (line in Coconut source)
    __slots__ = ()  # no layouts at all  #51 (line in Coconut source)
    _coconut_is_data = True  # no layouts at all  #51 (line in Coconut source)
    __match_args__ = ()  # no layouts at all  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # no layouts at all  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # no layouts at all  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # no layouts at all  #51 (line in Coconut source)
    if not TYPE_CHECKING:  # no layouts at all  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # no layouts at all  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # no layouts at all  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # no layouts at all  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # no layouts at all  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # no layouts at all  #51 (line in Coconut source)

class _Beside(_coconut_union_Doc, _coconut.typing.NamedTuple("_Beside", [("left", 'T.Any'), ("spaced", 'bool'), ("right", 'T.Any')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('left', 'spaced', 'right')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        left: T.Any  #52 (line in Coconut source)
        spaced: bool  #52 (line in Coconut source)
        right: T.Any  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, spaced, right,) = _coconut.data_field_getters(3)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'spaced', 'right'))  #52 (line in Coconut source)
class _Above(_coconut_union_Doc, _coconut.typing.NamedTuple("_Above", [("upper", 'T.Any'), ("no_overlap", 'bool'), ("lower", 'T.Any')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('upper', 'no_overlap', 'lower')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        upper: T.Any  #53 (line in Coconut source)
        no_overlap: bool  #53 (line in Coconut source)
        lower: T.Any  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (upper, no_overlap, lower,) = _coconut.data_field_getters(3)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('upper', 'no_overlap', 'lower'))  #53 (line in Coconut source)

if TYPE_CHECKING:  #41 (line in Coconut source)
    Doc = _Empty | _NilAbove | _TextBeside | _Nest | _Union | _NoDoc | _Beside | _Above  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _coconut_union_Doc.__union_variants__ = (_Empty, _NilAbove, _TextBeside, _Nest, _Union, _NoDoc, _Beside, _Above)  #41 (line in Coconut source)
    _coconut_union_Doc.__union__ = _coconut_union_Doc  #41 (line in Coconut source)
    Doc = _coconut_union_Doc  #41 (line in Coconut source)

empty: Doc = _Empty()  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)


# Haskell's version relies on laziness to lay out only as much of each
#  alternative as it needs to, so the fields of a reduced document (one
#  without _Beside or _Above, which is what everything below works on) are
#  _Laters. _force gets the document that one stands for.


class _Later():  #85 (line in Coconut source)
    """A document that isn't computed until it's needed, and then only once."""  #86 (line in Coconut source)

    def __init__(self, thunk: _coconut.typing.Callable[[], T.Any]) -> None:  #88 (line in Coconut source)
        self.thunk = thunk  # NOQA (initialization)  #89 (line in Coconut source)


    @_cached_property  #91 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def value(self) -> T.Any:  #92 (line in Coconut source)
        return _coconut_tail_call_of(self.thunk)()  #92 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #92 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def _force(d: T.Any) -> Doc:  #95 (line in Coconut source)
    while True:  #95 (line in Coconut source)
        if (isinstance)(d, _Later):  #95 (line in Coconut source)
            try:  #95 (line in Coconut source)
                _coconut_tre_check_0 = _force is _coconut_recursive_func_0  #95 (line in Coconut source)
            except _coconut.NameError:  #95 (line in Coconut source)
                _coconut_tre_check_0 = False  #95 (line in Coconut source)
            if _coconut_tre_check_0:  #95 (line in Coconut source)
                (d,) = (d.value,)  #95 (line in Coconut source)
                continue  #95 (line in Coconut source)
            else:  #95 (line in Coconut source)
                return _coconut_tail_call_of(_force)(d.value)  #95 (line in Coconut source)
        return d  #95 (line in Coconut source)
        return None  #95 (line in Coconut source)





_coconut_recursive_func_0 = _force  #95 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_force)  #95 (line in Coconut source)


def isEmpty(d: Doc) -> bool:  #101 (line in Coconut source)
    """
    isEmpty :: Doc -> Bool
    """  #104 (line in Coconut source)
    return (isinstance)(d, _Empty)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #101 (line in Coconut source)


def sizedText(size: int, s: str) -> Doc:  #108 (line in Coconut source)
    """
    sizedText :: Int -> String -> Doc
    -- text that counts as size characters wide
    """  #112 (line in Coconut source)
    return _TextBeside(Str(s), size, empty)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizedText)  #108 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def text(s: str) -> Doc:  #116 (line in Coconut source)
    """
    text :: String -> Doc
    -- s should be on one line
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(sizedText)(len(s), s)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #116 (line in Coconut source)


def ptext(s: str) -> Doc:  #124 (line in Coconut source)
    """
    ptext :: String -> Doc
    """  #127 (line in Coconut source)
    return _TextBeside(PStr(s), len(s), empty)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ptext)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def zeroWidthText(s: str) -> Doc:  #131 (line in Coconut source)
    """
    zeroWidthText :: String -> Doc
    -- text that doesn't count towards the width, like an HTML tag
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(sizedText)(0, s)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zeroWidthText)  #131 (line in Coconut source)


def char(c: str) -> Doc:  #139 (line in Coconut source)
    """
    char :: Char -> Doc
    """  #142 (line in Coconut source)
    return _TextBeside(Chr(c), 1, empty)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #139 (line in Coconut source)


semi: Doc = char(";")  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)
comma: Doc = char(",")  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)
colon: Doc = char(":")  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)
space: Doc = char(" ")  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)
equals: Doc = char("=")  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)
lparen: Doc = char("(")  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)
rparen: Doc = char(")")  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)
lbrack: Doc = char("[")  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)
rbrack: Doc = char("]")  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)
lbrace: Doc = char("{")  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)
rbrace: Doc = char("}")  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def integer(n: int) -> Doc:  #159 (line in Coconut source)
    """
    integer :: Integer -> Doc
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(text)(str(n))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integer)  #159 (line in Coconut source)


int_ = integer  #166 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def double(x: float) -> Doc:  #169 (line in Coconut source)
    """
    double :: Double -> Doc
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(text)(show(float(x)))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(double)  #169 (line in Coconut source)


float_ = double  #176 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def rational(r: _Fraction) -> Doc:  #179 (line in Coconut source)
    """
    rational :: Rational -> Doc
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(text)(show(r))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rational)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def parens(d: Doc) -> Doc:  #186 (line in Coconut source)
    """
    parens :: Doc -> Doc
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)(lparen, d), rparen)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def brackets(d: Doc) -> Doc:  #193 (line in Coconut source)
    """
    brackets :: Doc -> Doc
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)(lbrack, d), rbrack)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brackets)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def braces(d: Doc) -> Doc:  #200 (line in Coconut source)
    """
    braces :: Doc -> Doc
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)(lbrace, d), rbrace)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(braces)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def quotes(d: Doc) -> Doc:  #207 (line in Coconut source)
    """
    quotes :: Doc -> Doc
    -- in single quotes
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)(char("'"), d), char("'"))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quotes)  #207 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def doubleQuotes(d: Doc) -> Doc:  #215 (line in Coconut source)
    """
    doubleQuotes :: Doc -> Doc
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)(char('"'), d), char('"'))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubleQuotes)  #215 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _maybe_wrap(wrap: _coconut.typing.Callable[[Doc], Doc], cond: bool, d: Doc) -> Doc:  #222 (line in Coconut source)
    if cond:  #223 (line in Coconut source)
        return _coconut_tail_call_of(wrap)(d)  #223 (line in Coconut source)
    return d  #223 (line in Coconut source)


#: maybeParens :: Bool -> Doc -> Doc
#: -- parens, if the condition is true
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_wrap)  #222 (line in Coconut source)


maybeParens: _coconut.typing.Callable[[bool, Doc], Doc] = _coconut_partial(_maybe_wrap, parens)  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)
maybeBrackets: _coconut.typing.Callable[[bool, Doc], Doc] = _coconut_partial(_maybe_wrap, brackets)  #229 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #229 (line in Coconut source)
maybeBraces: _coconut.typing.Callable[[bool, Doc], Doc] = _coconut_partial(_maybe_wrap, braces)  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #230 (line in Coconut source)
maybeQuotes: _coconut.typing.Callable[[bool, Doc], Doc] = _coconut_partial(_maybe_wrap, quotes)  #231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #231 (line in Coconut source)
maybeDoubleQuotes: _coconut.typing.Callable[[bool, Doc], Doc] = _coconut_partial(_maybe_wrap, doubleQuotes)  #232 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)


# Combining documents:


def _beside_(p: Doc, spaced: bool, q: Doc) -> Doc:  #238 (line in Coconut source)
    return p if isEmpty(q) else q if isEmpty(p) else _Beside(p, spaced, q)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beside_)  #238 (line in Coconut source)


def _above_(p: Doc, no_overlap: bool, q: Doc) -> Doc:  #242 (line in Coconut source)
    return p if isEmpty(q) else q if isEmpty(p) else _Above(p, no_overlap, q)  #243 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_above_)  #242 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(p: Doc, q: Doc) -> Doc:  #251 (line in Coconut source)
    """
    (<+>) :: Doc -> Doc -> Doc
    -- side by side, with a space between them if neither is empty
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(_beside_)(p, True, q)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U3e)  #251 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def _coconut_op_U24_U24(p: Doc, q: Doc) -> Doc:  #259 (line in Coconut source)
    """
    ($$) :: Doc -> Doc -> Doc
    -- p above q, except that q goes on p's last line if it's indented past the
    --  end of it: text("hi") $$ nest(5, text("there")) is "hi   there"
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(_above_)(p, False, q)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U24)  #259 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def _coconut_op_U24_U2b_U24(p: Doc, q: Doc) -> Doc:  #268 (line in Coconut source)
    """
    ($+$) :: Doc -> Doc -> Doc
    -- p above q, which always starts on a new line
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(_above_)(p, True, q)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U2b_U24)  #268 (line in Coconut source)


def _fold(join: _coconut.typing.Callable[[Doc, bool, Doc], Doc], flag: bool, ds: _coconut.typing.Iterable[Doc]) -> Doc:  #276 (line in Coconut source)
    return reduce(lambda acc, d: join(d, flag, acc), reversed(list(ds)), empty)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold)  #276 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def hcat(ds: _coconut.typing.Iterable[Doc]) -> Doc:  #280 (line in Coconut source)
    """
    hcat :: [Doc] -> Doc
    -- a list version of <>
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(_fold)(_beside_, False, ds)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcat)  #280 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def hsep(ds: _coconut.typing.Iterable[Doc]) -> Doc:  #288 (line in Coconut source)
    """
    hsep :: [Doc] -> Doc
    -- a list version of <+>
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(_fold)(_beside_, True, ds)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsep)  #288 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def vcat(ds: _coconut.typing.Iterable[Doc]) -> Doc:  #296 (line in Coconut source)
    """
    vcat :: [Doc] -> Doc
    -- a list version of $$
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(_fold)(_above_, False, ds)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcat)  #296 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def nest(k: int, d: Doc) -> Doc:  #304 (line in Coconut source)
    """
    nest :: Int -> Doc -> Doc
    -- indents d by k more spaces (which can be negative)
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(_mk_nest)(k, _reduce(d))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nest)  #304 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def hang(d1: Doc, n: int, d2: Doc) -> Doc:  #312 (line in Coconut source)
    """
    hang :: Doc -> Int -> Doc -> Doc
    -- d1, and d2 beside it or, if that doesn't fit, below it, indented by n
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(sep)([d1, nest(n, d2)])  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hang)  #312 (line in Coconut source)


def punctuate(p: Doc, ds: _coconut.typing.Iterable[Doc]) -> T.List[Doc]:  #320 (line in Coconut source)
    """
    punctuate :: Doc -> [Doc] -> [Doc]
    -- adds p after every document except for the last one
    """  #324 (line in Coconut source)
    _coconut_where_docs_0 = list(ds)  #326 (line in Coconut source)


    return [(_coconut_op_U3c_U3e)(d, p) for d in _coconut_where_docs_0[:-1]] + _coconut_where_docs_0[-1:]  #325 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(punctuate)  #320 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def sep(ds: _coconut.typing.Iterable[Doc]) -> Doc:  #329 (line in Coconut source)
    """
    sep :: [Doc] -> Doc
    -- hsep if it fits, or else vcat
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(_sep_x)(True, tuple(ds))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sep)  #329 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def cat(ds: _coconut.typing.Iterable[Doc]) -> Doc:  #337 (line in Coconut source)
    """
    cat :: [Doc] -> Doc
    -- hcat if it fits, or else vcat
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(_sep_x)(False, tuple(ds))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cat)  #337 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def fsep(ds: _coconut.typing.Iterable[Doc]) -> Doc:  #345 (line in Coconut source)
    """
    fsep :: [Doc] -> Doc
    -- as many documents as fit on each line, like words in a paragraph
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(_fill)(True, tuple(ds))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fsep)  #345 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def fcat(ds: _coconut.typing.Iterable[Doc]) -> Doc:  #353 (line in Coconut source)
    """
    fcat :: [Doc] -> Doc
    -- fsep, without the spaces
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(_fill)(False, tuple(ds))  #358 (line in Coconut source)


# Reducing documents, so that they start with either _Empty, _NoDoc, or the
#  first line's text (perhaps inside a _Nest or a _Union). These follow the
#  Haskell source, where the invariants that they rely on are written down.
#  An argument that's annotated as a Doc has been forced.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fcat)  #353 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def _reduce(d: T.Any) -> Doc:  #367 (line in Coconut source)
    """reduceDoc: gets rid of the _Beside or _Above at the start of a document."""  #368 (line in Coconut source)
    return _coconut_tail_call_of(_reduced)(_force(d))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reduce)  #367 (line in Coconut source)


if TYPE_CHECKING:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def _reduced(d: Doc) -> Doc:  #372 (line in Coconut source)

        if _coconut.isinstance(d, _Beside):  #374 (line in Coconut source)
            _coconut_case_p_0 = d.left  #374 (line in Coconut source)
            _coconut_case_g_0 = d.spaced  #374 (line in Coconut source)
            _coconut_case_q_0 = d.right  #374 (line in Coconut source)
            return _beside(_coconut_case_p_0, _coconut_case_g_0, _Later(_coconut_implicit_lambda(lambda _=None: _reduce(_coconut_case_q_0))))  #374 (line in Coconut source)
        if _coconut.isinstance(d, _Above):  #375 (line in Coconut source)
            _coconut_case_p_1 = d.upper  #375 (line in Coconut source)
            _coconut_case_g_1 = d.no_overlap  #375 (line in Coconut source)
            _coconut_case_q_1 = d.lower  #375 (line in Coconut source)
            return _above(_coconut_case_p_1, _coconut_case_g_1, _Later(_coconut_implicit_lambda(lambda _=None: _reduce(_coconut_case_q_1))))  #375 (line in Coconut source)
        return d  #376 (line in Coconut source)


else:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    @_coconut_match_params('0 d', {"d": 'Doc', "return": 'Doc'})  #373 (line in Coconut source)
    def _reduced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #372 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #372 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #372 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #372 (line in Coconut source)
        if not _coconut_match_check_0:  #374 (line in Coconut source)
            if _coconut_match_args_len == 1:  #374 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #374 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Beside):  #374 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Beside and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, _Beside, '_Beside', 3)  #374 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #374 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_1[0]  #374 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_1[1]  #374 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_1[2]  #374 (line in Coconut source)
                        if not _coconut_match_kwargs:  #374 (line in Coconut source)
                            _coconut_match_check_0 = True  #374 (line in Coconut source)
            if _coconut_match_check_0:  #374 (line in Coconut source)
                p = _coconut_match_set_name_p  #374 (line in Coconut source)
                g = _coconut_match_set_name_g  #374 (line in Coconut source)
                q = _coconut_match_set_name_q  #374 (line in Coconut source)

                return _coconut_tail_call_of(_beside)(p, g, _Later(_coconut_implicit_lambda(lambda _=None: _reduce(q))))  #374 (line in Coconut source)

        if not _coconut_match_check_0:  #375 (line in Coconut source)
            if _coconut_match_args_len == 1:  #375 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _Above):  #375 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Above and _coconut.len(_coconut_match_temp_2) == 3 else _coconut_match_data_fields(_coconut_match_temp_2, _Above, '_Above', 3)  #375 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #375 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_3[0]  #375 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_3[1]  #375 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_3[2]  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_0 = True  #375 (line in Coconut source)
            if _coconut_match_check_0:  #375 (line in Coconut source)
                p = _coconut_match_set_name_p  #375 (line in Coconut source)
                g = _coconut_match_set_name_g  #375 (line in Coconut source)
                q = _coconut_match_set_name_q  #375 (line in Coconut source)

                return _coconut_tail_call_of(_above)(p, g, _Later(_coconut_implicit_lambda(lambda _=None: _reduce(q))))  #375 (line in Coconut source)

        if not _coconut_match_check_0:  #376 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)):  #376 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #376 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_4  #376 (line in Coconut source)
                if not _coconut_match_kwargs:  #376 (line in Coconut source)
                    _coconut_match_check_0 = True  #376 (line in Coconut source)
            if _coconut_match_check_0:  #376 (line in Coconut source)
                d = _coconut_match_set_name_d  #376 (line in Coconut source)

                return d  #376 (line in Coconut source)



        if _coconut_match_check_0 is False:  #372 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reduced:', _coconut_match_args, _coconut_match_kwargs)  #372 (line in Coconut source)




reduceDoc = _reduce  #379 (line in Coconut source)


if TYPE_CHECKING:  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def _mk_nest(k: int, d: Doc) -> Doc:  #382 (line in Coconut source)

        if _coconut.isinstance(d, _Nest):  #384 (line in Coconut source)
            k1 = d.k  #384 (line in Coconut source)
            p = d.nested  #384 (line in Coconut source)
            return _mk_nest(k + k1, _force(p))  #384 (line in Coconut source)
        if (isinstance)(d, (_NoDoc, _Empty)):  #385 (line in Coconut source)
            return d  #385 (line in Coconut source)
        if k == 0:  #386 (line in Coconut source)
            return d  #386 (line in Coconut source)
        return _Nest(k, d)  #387 (line in Coconut source)


else:  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    @_coconut_match_params('0 k, d', {"k": 'int', "d": 'Doc', "return": 'Doc'})  #383 (line in Coconut source)
    def _mk_nest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #382 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #382 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #382 (line in Coconut source)
        while True:  #382 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #382 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #382 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #382 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #382 (line in Coconut source)
            if not _coconut_match_check_1:  #384 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("k" not in _coconut_match_kwargs):  #384 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_args[0]  #384 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #384 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, _Nest):  #384 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Nest and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, _Nest, '_Nest', 2)  #384 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #384 (line in Coconut source)
                            _coconut_match_set_name_k1 = _coconut_match_temp_6[0]  #384 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_6[1]  #384 (line in Coconut source)
                            if not _coconut_match_kwargs:  #384 (line in Coconut source)
                                _coconut_match_check_1 = True  #384 (line in Coconut source)
                if _coconut_match_check_1:  #384 (line in Coconut source)
                    k = _coconut_match_set_name_k  #384 (line in Coconut source)
                    k1 = _coconut_match_set_name_k1  #384 (line in Coconut source)
                    p = _coconut_match_set_name_p  #384 (line in Coconut source)

                    try:  #384 (line in Coconut source)
                        _coconut_tre_check_0 = _mk_nest is _coconut_recursive_func_1  #384 (line in Coconut source)
                    except _coconut.NameError:  #384 (line in Coconut source)
                        _coconut_tre_check_0 = False  #384 (line in Coconut source)
                    if _coconut_tre_check_0:  #384 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(k + k1, _force(p))  #384 (line in Coconut source)
                        continue  #384 (line in Coconut source)
                    else:  #384 (line in Coconut source)
                        return _coconut_tail_call_of(_mk_nest)(k + k1, _force(p))  #384 (line in Coconut source)


            if not _coconut_match_check_1:  #385 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #385 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #385 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_7  #385 (line in Coconut source)
                    if not _coconut_match_kwargs:  #385 (line in Coconut source)
                        _coconut_match_check_1 = True  #385 (line in Coconut source)
                if _coconut_match_check_1:  #385 (line in Coconut source)
                    d = _coconut_match_set_name_d  #385 (line in Coconut source)
                    if (isinstance)(d, (_NoDoc, _Empty)):  #385 (line in Coconut source)

                        return d  #385 (line in Coconut source)
                    else:  #385 (line in Coconut source)
                        _coconut_match_check_1 = False  #385 (line in Coconut source)

            if not _coconut_match_check_1:  #386 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #386 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                    if _coconut_match_args[0] == 0:  #386 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #386 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_8  #386 (line in Coconut source)
                        if not _coconut_match_kwargs:  #386 (line in Coconut source)
                            _coconut_match_check_1 = True  #386 (line in Coconut source)
                if _coconut_match_check_1:  #386 (line in Coconut source)
                    d = _coconut_match_set_name_d  #386 (line in Coconut source)

                    return d  #386 (line in Coconut source)

            if not _coconut_match_check_1:  #387 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #387 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #387 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #387 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_9  #387 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_10  #387 (line in Coconut source)
                    if not _coconut_match_kwargs:  #387 (line in Coconut source)
                        _coconut_match_check_1 = True  #387 (line in Coconut source)
                if _coconut_match_check_1:  #387 (line in Coconut source)
                    k = _coconut_match_set_name_k  #387 (line in Coconut source)
                    d = _coconut_match_set_name_d  #387 (line in Coconut source)

                    return _Nest(k, d)  #387 (line in Coconut source)



            if _coconut_match_check_1 is False:  #382 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _mk_nest:', _coconut_match_args, _coconut_match_kwargs)  #382 (line in Coconut source)
            return None  #382 (line in Coconut source)

    _coconut_recursive_func_1 = _mk_nest  #382 (line in Coconut source)



def _mk_union(p: Doc, q: T.Any) -> Doc:  #390 (line in Coconut source)
    return p if isEmpty(p) else _Union(p, q)  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mk_union)  #390 (line in Coconut source)


if TYPE_CHECKING:  #394 (line in Coconut source)
    @_coconut_tco  #394 (line in Coconut source)
    def _above(p: Doc, g: bool, q: T.Any) -> Doc:  #394 (line in Coconut source)
        """p above q (which is reduced, but maybe not forced)."""  #394 (line in Coconut source)

        if _coconut.isinstance(p, _Above):  #397 (line in Coconut source)
            _coconut_case_p_2 = p.upper  #397 (line in Coconut source)
            g1 = p.no_overlap  #397 (line in Coconut source)
            q1 = p.lower  #397 (line in Coconut source)
            g2 = g  #397 (line in Coconut source)
            q2 = q  #397 (line in Coconut source)
            return _above(_coconut_case_p_2, g1, _Later(_coconut_implicit_lambda(lambda _=None: _above(q1, g2, q2))))  #397 (line in Coconut source)
        return _above_nest(_reduce(p), g, 0, q)  #398 (line in Coconut source)


else:  #394 (line in Coconut source)
    @_coconut_tco  #394 (line in Coconut source)
    @_coconut_match_params('0 p, g, q', {"p": 'Doc', "g": 'bool', "q": 'T.Any', "return": 'Doc'})  #395 (line in Coconut source)
    def _above(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #394 (line in Coconut source)
        """p above q (which is reduced, but maybe not forced)."""  #394 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #394 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #394 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #394 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #394 (line in Coconut source)
        if not _coconut_match_check_2:  #397 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #397 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q2" in _coconut_match_kwargs)):  #397 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #397 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g2")  #397 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q2")  #397 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, _Above):  #397 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Above and _coconut.len(_coconut_match_temp_11) == 3 else _coconut_match_data_fields(_coconut_match_temp_11, _Above, '_Above', 3)  #397 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_match_temp_12  #397 (line in Coconut source)
                    _coconut_match_set_name_q2 = _coconut_match_temp_13  #397 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #397 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_14[0]  #397 (line in Coconut source)
                        _coconut_match_set_name_g1 = _coconut_match_temp_14[1]  #397 (line in Coconut source)
                        _coconut_match_set_name_q1 = _coconut_match_temp_14[2]  #397 (line in Coconut source)
                        if not _coconut_match_kwargs:  #397 (line in Coconut source)
                            _coconut_match_check_2 = True  #397 (line in Coconut source)
            if _coconut_match_check_2:  #397 (line in Coconut source)
                p = _coconut_match_set_name_p  #397 (line in Coconut source)
                g1 = _coconut_match_set_name_g1  #397 (line in Coconut source)
                q1 = _coconut_match_set_name_q1  #397 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #397 (line in Coconut source)
                q2 = _coconut_match_set_name_q2  #397 (line in Coconut source)

                return _coconut_tail_call_of(_above)(p, g1, _Later(_coconut_implicit_lambda(lambda _=None: _above(q1, g2, q2))))  #397 (line in Coconut source)

        if not _coconut_match_check_2:  #398 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #398 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #398 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #398 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #398 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #398 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_15  #398 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_16  #398 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_17  #398 (line in Coconut source)
                if not _coconut_match_kwargs:  #398 (line in Coconut source)
                    _coconut_match_check_2 = True  #398 (line in Coconut source)
            if _coconut_match_check_2:  #398 (line in Coconut source)
                p = _coconut_match_set_name_p  #398 (line in Coconut source)
                g = _coconut_match_set_name_g  #398 (line in Coconut source)
                q = _coconut_match_set_name_q  #398 (line in Coconut source)

                return _coconut_tail_call_of(_above_nest)(_reduce(p), g, 0, q)  #398 (line in Coconut source)



        if _coconut_match_check_2 is False:  #394 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _above:', _coconut_match_args, _coconut_match_kwargs)  #394 (line in Coconut source)




if TYPE_CHECKING:  #401 (line in Coconut source)
    @_coconut_tco  #401 (line in Coconut source)
    def _above_nest(p: Doc, g: bool, k: int, q: T.Any) -> Doc:  #401 (line in Coconut source)
        """p above nest(k, q)."""  #401 (line in Coconut source)

        if _coconut.isinstance(p, _NoDoc):  #404 (line in Coconut source)
            _coconut_case_p_3 = p  #404 (line in Coconut source)
            return _coconut_case_p_3  #404 (line in Coconut source)
        if _coconut.isinstance(p, _Union):  #405 (line in Coconut source)
            p1 = p.wide  #405 (line in Coconut source)
            p2 = p.narrow  #405 (line in Coconut source)
            return _Union(  #405 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(p1), g, k, q))), _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(p2), g, k, q))))  #406 (line in Coconut source)
        if _coconut.isinstance(p, _Empty):  #408 (line in Coconut source)
            return _mk_nest(k, _force(q))  #408 (line in Coconut source)
        if _coconut.isinstance(p, _Nest):  #409 (line in Coconut source)
            k1 = p.k  #409 (line in Coconut source)
            _coconut_case_p_4 = p.nested  #409 (line in Coconut source)
            return _Nest(k1, _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(_coconut_case_p_4), g, k - k1, q))))  #409 (line in Coconut source)
        if _coconut.isinstance(p, _NilAbove):  #410 (line in Coconut source)
            _coconut_case_p_5 = p.below  #410 (line in Coconut source)
            return _NilAbove(_Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(_coconut_case_p_5), g, k, q))))  #410 (line in Coconut source)
        if _coconut.isinstance(p, _TextBeside):  #411 (line in Coconut source)
            s = p.details  #411 (line in Coconut source)
            size = p.size  #411 (line in Coconut source)
            _coconut_case_p_6 = p.rest  #411 (line in Coconut source)
            return _TextBeside(s, size, _Later(_coconut_implicit_lambda(lambda _=None: _above_rest(_force(_coconut_case_p_6), g, k - size, q))))  #411 (line in Coconut source)
        if _coconut.bool():  #412 (line in Coconut source)
            _coconut_case_p_7 = _coconut_sentinel  #412 (line in Coconut source)
            return _above_nest(_reduce(_coconut_case_p_7), g, k, q)  #412 (line in Coconut source)


        raise _coconut.NotImplementedError  #401 (line in Coconut source)
else:  #401 (line in Coconut source)
    @_coconut_tco  #401 (line in Coconut source)
    @_coconut_match_params('0 p, g, k, q', {"p": 'Doc', "g": 'bool', "k": 'int', "q": 'T.Any', "return": 'Doc'})  #402 (line in Coconut source)
    def _above_nest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #401 (line in Coconut source)
        """p above nest(k, q)."""  #401 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #401 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #401 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #401 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #401 (line in Coconut source)
        if not _coconut_match_check_3:  #404 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("p" not in _coconut_match_kwargs):  #404 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _NoDoc):  #404 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[0]  #404 (line in Coconut source)
                    if not _coconut_match_kwargs:  #404 (line in Coconut source)
                        _coconut_match_check_3 = True  #404 (line in Coconut source)
            if _coconut_match_check_3:  #404 (line in Coconut source)
                p = _coconut_match_set_name_p  #404 (line in Coconut source)

                return p  #404 (line in Coconut source)

        if not _coconut_match_check_3:  #405 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #405 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #405 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #405 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #405 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #405 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #405 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, _Union):  #405 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Union and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, _Union, '_Union', 2)  #405 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_19  #405 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_20  #405 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_21  #405 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #405 (line in Coconut source)
                        _coconut_match_set_name_p1 = _coconut_match_temp_22[0]  #405 (line in Coconut source)
                        _coconut_match_set_name_p2 = _coconut_match_temp_22[1]  #405 (line in Coconut source)
                        if not _coconut_match_kwargs:  #405 (line in Coconut source)
                            _coconut_match_check_3 = True  #405 (line in Coconut source)
            if _coconut_match_check_3:  #405 (line in Coconut source)
                p1 = _coconut_match_set_name_p1  #405 (line in Coconut source)
                p2 = _coconut_match_set_name_p2  #405 (line in Coconut source)
                g = _coconut_match_set_name_g  #405 (line in Coconut source)
                k = _coconut_match_set_name_k  #405 (line in Coconut source)
                q = _coconut_match_set_name_q  #405 (line in Coconut source)

                return _Union(  #405 (line in Coconut source)
                    _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(p1), g, k, q))), _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(p2), g, k, q))))  #406 (line in Coconut source)

        if not _coconut_match_check_3:  #408 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #408 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #408 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #408 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #408 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #408 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, _Empty):  #408 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Empty and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, _Empty, '_Empty', 0)  #408 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_24  #408 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_25  #408 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #408 (line in Coconut source)
                        if not _coconut_match_kwargs:  #408 (line in Coconut source)
                            _coconut_match_check_3 = True  #408 (line in Coconut source)
            if _coconut_match_check_3:  #408 (line in Coconut source)
                k = _coconut_match_set_name_k  #408 (line in Coconut source)
                q = _coconut_match_set_name_q  #408 (line in Coconut source)

                return _coconut_tail_call_of(_mk_nest)(k, _force(q))  #408 (line in Coconut source)

        if not _coconut_match_check_3:  #409 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #409 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #409 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #409 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #409 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #409 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #409 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, _Nest):  #409 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is _Nest and _coconut.len(_coconut_match_temp_27) == 2 else _coconut_match_data_fields(_coconut_match_temp_27, _Nest, '_Nest', 2)  #409 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_28  #409 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_29  #409 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_30  #409 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #409 (line in Coconut source)
                        _coconut_match_set_name_k1 = _coconut_match_temp_31[0]  #409 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_31[1]  #409 (line in Coconut source)
                        if not _coconut_match_kwargs:  #409 (line in Coconut source)
                            _coconut_match_check_3 = True  #409 (line in Coconut source)
            if _coconut_match_check_3:  #409 (line in Coconut source)
                k1 = _coconut_match_set_name_k1  #409 (line in Coconut source)
                p = _coconut_match_set_name_p  #409 (line in Coconut source)
                g = _coconut_match_set_name_g  #409 (line in Coconut source)
                k = _coconut_match_set_name_k  #409 (line in Coconut source)
                q = _coconut_match_set_name_q  #409 (line in Coconut source)

                return _Nest(k1, _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(p), g, k - k1, q))))  #409 (line in Coconut source)

        if not _coconut_match_check_3:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #410 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #410 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #410 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #410 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #410 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #410 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, _NilAbove):  #410 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _NilAbove and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, _NilAbove, '_NilAbove', 1)  #410 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_33  #410 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_34  #410 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_35  #410 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #410 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_36[0]  #410 (line in Coconut source)
                        if not _coconut_match_kwargs:  #410 (line in Coconut source)
                            _coconut_match_check_3 = True  #410 (line in Coconut source)
            if _coconut_match_check_3:  #410 (line in Coconut source)
                p = _coconut_match_set_name_p  #410 (line in Coconut source)
                g = _coconut_match_set_name_g  #410 (line in Coconut source)
                k = _coconut_match_set_name_k  #410 (line in Coconut source)
                q = _coconut_match_set_name_q  #410 (line in Coconut source)

                return _NilAbove(_Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(p), g, k, q))))  #410 (line in Coconut source)

        if not _coconut_match_check_3:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #411 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #411 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #411 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #411 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #411 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #411 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, _TextBeside):  #411 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is _TextBeside and _coconut.len(_coconut_match_temp_37) == 3 else _coconut_match_data_fields(_coconut_match_temp_37, _TextBeside, '_TextBeside', 3)  #411 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_38  #411 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_39  #411 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_40  #411 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #411 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_41[0]  #411 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_41[1]  #411 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_41[2]  #411 (line in Coconut source)
                        if not _coconut_match_kwargs:  #411 (line in Coconut source)
                            _coconut_match_check_3 = True  #411 (line in Coconut source)
            if _coconut_match_check_3:  #411 (line in Coconut source)
                s = _coconut_match_set_name_s  #411 (line in Coconut source)
                size = _coconut_match_set_name_size  #411 (line in Coconut source)
                p = _coconut_match_set_name_p  #411 (line in Coconut source)
                g = _coconut_match_set_name_g  #411 (line in Coconut source)
                k = _coconut_match_set_name_k  #411 (line in Coconut source)
                q = _coconut_match_set_name_q  #411 (line in Coconut source)

                return _TextBeside(s, size, _Later(_coconut_implicit_lambda(lambda _=None: _above_rest(_force(p), g, k - size, q))))  #411 (line in Coconut source)

        if not _coconut_match_check_3:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #412 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #412 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #412 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #412 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #412 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #412 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_42, (_Beside, _Above)):  #412 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_42  #412 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_43  #412 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_44  #412 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_45  #412 (line in Coconut source)
                    if not _coconut_match_kwargs:  #412 (line in Coconut source)
                        _coconut_match_check_3 = True  #412 (line in Coconut source)
            if _coconut_match_check_3:  #412 (line in Coconut source)
                p = _coconut_match_set_name_p  #412 (line in Coconut source)
                g = _coconut_match_set_name_g  #412 (line in Coconut source)
                k = _coconut_match_set_name_k  #412 (line in Coconut source)
                q = _coconut_match_set_name_q  #412 (line in Coconut source)

                return _coconut_tail_call_of(_above_nest)(_reduce(p), g, k, q)  #412 (line in Coconut source)



        if _coconut_match_check_3 is False:  #401 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _above_nest:', _coconut_match_args, _coconut_match_kwargs)  #401 (line in Coconut source)




if TYPE_CHECKING:  #415 (line in Coconut source)
    @_coconut_tco  #415 (line in Coconut source)
    def _above_rest(p: Doc, g: bool, k: int, q: T.Any) -> Doc:  #415 (line in Coconut source)

        if _coconut.isinstance(p, _Empty):  #417 (line in Coconut source)
            return _nil_above_nest(g, k, _force(q))  #417 (line in Coconut source)
        return _above_nest(p, g, k, q)  #418 (line in Coconut source)


else:  #415 (line in Coconut source)
    @_coconut_tco  #415 (line in Coconut source)
    @_coconut_match_params('0 p, g, k, q', {"p": 'Doc', "g": 'bool', "k": 'int', "q": 'T.Any', "return": 'Doc'})  #416 (line in Coconut source)
    def _above_rest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #415 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #415 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #415 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #415 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #415 (line in Coconut source)
        if not _coconut_match_check_4:  #417 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #417 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #417 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #417 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #417 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #417 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #417 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, _Empty):  #417 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is _Empty and _coconut.len(_coconut_match_temp_46) == 0 else _coconut_match_data_fields(_coconut_match_temp_46, _Empty, '_Empty', 0)  #417 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_47  #417 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_48  #417 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_49  #417 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #417 (line in Coconut source)
                        if not _coconut_match_kwargs:  #417 (line in Coconut source)
                            _coconut_match_check_4 = True  #417 (line in Coconut source)
            if _coconut_match_check_4:  #417 (line in Coconut source)
                g = _coconut_match_set_name_g  #417 (line in Coconut source)
                k = _coconut_match_set_name_k  #417 (line in Coconut source)
                q = _coconut_match_set_name_q  #417 (line in Coconut source)

                return _coconut_tail_call_of(_nil_above_nest)(g, k, _force(q))  #417 (line in Coconut source)

        if not _coconut_match_check_4:  #418 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #418 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #418 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #418 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #418 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #418 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #418 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_51  #418 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_52  #418 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_53  #418 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_54  #418 (line in Coconut source)
                if not _coconut_match_kwargs:  #418 (line in Coconut source)
                    _coconut_match_check_4 = True  #418 (line in Coconut source)
            if _coconut_match_check_4:  #418 (line in Coconut source)
                p = _coconut_match_set_name_p  #418 (line in Coconut source)
                g = _coconut_match_set_name_g  #418 (line in Coconut source)
                k = _coconut_match_set_name_k  #418 (line in Coconut source)
                q = _coconut_match_set_name_q  #418 (line in Coconut source)

                return _coconut_tail_call_of(_above_nest)(p, g, k, q)  #418 (line in Coconut source)



        if _coconut_match_check_4 is False:  #415 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _above_rest:', _coconut_match_args, _coconut_match_kwargs)  #415 (line in Coconut source)




if TYPE_CHECKING:  #421 (line in Coconut source)
    @_coconut_tco  #421 (line in Coconut source)
    def _nil_above_nest(g: bool, k: int, q: Doc) -> Doc:  #421 (line in Coconut source)
        """nest(k, q), after the end of a line (which it can go on, if it's to the right of it and not g)."""  #421 (line in Coconut source)

        if _coconut.isinstance(q, _Empty):  #424 (line in Coconut source)
            _coconut_case_q_2 = q  #424 (line in Coconut source)
            return _coconut_case_q_2  #424 (line in Coconut source)
        if _coconut.isinstance(q, _Nest):  #425 (line in Coconut source)
            k1 = q.k  #425 (line in Coconut source)
            _coconut_case_q_3 = q.nested  #425 (line in Coconut source)
            return _nil_above_nest(g, k + k1, _force(_coconut_case_q_3))  #425 (line in Coconut source)
        if _coconut.isinstance(g, _coconut.bool) and g is False:  #426 (line in Coconut source)
            if k > 0:  #426 (line in Coconut source)
                return _TextBeside(Str(" " * k), k, q)  #426 (line in Coconut source)
        return _NilAbove(_mk_nest(k, q))  #427 (line in Coconut source)


else:  #421 (line in Coconut source)
    @_coconut_tco  #421 (line in Coconut source)
    @_coconut_match_params('0 g, k, q', {"g": 'bool', "k": 'int', "q": 'Doc', "return": 'Doc'})  #422 (line in Coconut source)
    def _nil_above_nest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #421 (line in Coconut source)
        """nest(k, q), after the end of a line (which it can go on, if it's to the right of it and not g)."""  #421 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #421 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #421 (line in Coconut source)
        while True:  #421 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #421 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #421 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #421 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #421 (line in Coconut source)
            if not _coconut_match_check_5:  #424 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #424 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #424 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #424 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_55, _Empty):  #424 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_55  #424 (line in Coconut source)
                        if not _coconut_match_kwargs:  #424 (line in Coconut source)
                            _coconut_match_check_5 = True  #424 (line in Coconut source)
                if _coconut_match_check_5:  #424 (line in Coconut source)
                    q = _coconut_match_set_name_q  #424 (line in Coconut source)

                    return q  #424 (line in Coconut source)

            if not _coconut_match_check_5:  #425 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #425 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("g" not in _coconut_match_kwargs) and ("k" not in _coconut_match_kwargs):  #425 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #425 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_args[1]  #425 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[2]  #425 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, _Nest):  #425 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is _Nest and _coconut.len(_coconut_match_temp_56) == 2 else _coconut_match_data_fields(_coconut_match_temp_56, _Nest, '_Nest', 2)  #425 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #425 (line in Coconut source)
                            _coconut_match_set_name_k1 = _coconut_match_temp_57[0]  #425 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_57[1]  #425 (line in Coconut source)
                            if not _coconut_match_kwargs:  #425 (line in Coconut source)
                                _coconut_match_check_5 = True  #425 (line in Coconut source)
                if _coconut_match_check_5:  #425 (line in Coconut source)
                    g = _coconut_match_set_name_g  #425 (line in Coconut source)
                    k = _coconut_match_set_name_k  #425 (line in Coconut source)
                    k1 = _coconut_match_set_name_k1  #425 (line in Coconut source)
                    q = _coconut_match_set_name_q  #425 (line in Coconut source)

                    try:  #425 (line in Coconut source)
                        _coconut_tre_check_0 = _nil_above_nest is _coconut_recursive_func_2  #425 (line in Coconut source)
                    except _coconut.NameError:  #425 (line in Coconut source)
                        _coconut_tre_check_0 = False  #425 (line in Coconut source)
                    if _coconut_tre_check_0:  #425 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(g, k + k1, _force(q))  #425 (line in Coconut source)
                        continue  #425 (line in Coconut source)
                    else:  #425 (line in Coconut source)
                        return _coconut_tail_call_of(_nil_above_nest)(g, k + k1, _force(q))  #425 (line in Coconut source)


            if not _coconut_match_check_5:  #426 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #426 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #426 (line in Coconut source)
                    if _coconut_match_args[0] is False:  #426 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #426 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #426 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_58  #426 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_59  #426 (line in Coconut source)
                        if not _coconut_match_kwargs:  #426 (line in Coconut source)
                            _coconut_match_check_5 = True  #426 (line in Coconut source)
                if _coconut_match_check_5:  #426 (line in Coconut source)
                    k = _coconut_match_set_name_k  #426 (line in Coconut source)
                    q = _coconut_match_set_name_q  #426 (line in Coconut source)
                    if k > 0:  #426 (line in Coconut source)

                        return _TextBeside(Str(" " * k), k, q)  #426 (line in Coconut source)
                    else:  #426 (line in Coconut source)
                        _coconut_match_check_5 = False  #426 (line in Coconut source)

            if not _coconut_match_check_5:  #427 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #427 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #427 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #427 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #427 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_60  #427 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_61  #427 (line in Coconut source)
                    if not _coconut_match_kwargs:  #427 (line in Coconut source)
                        _coconut_match_check_5 = True  #427 (line in Coconut source)
                if _coconut_match_check_5:  #427 (line in Coconut source)
                    k = _coconut_match_set_name_k  #427 (line in Coconut source)
                    q = _coconut_match_set_name_q  #427 (line in Coconut source)

                    return _NilAbove(_mk_nest(k, q))  #427 (line in Coconut source)



            if _coconut_match_check_5 is False:  #421 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _nil_above_nest:', _coconut_match_args, _coconut_match_kwargs)  #421 (line in Coconut source)
            return None  #421 (line in Coconut source)

    _coconut_recursive_func_2 = _nil_above_nest  #421 (line in Coconut source)



if TYPE_CHECKING:  #430 (line in Coconut source)
    @_coconut_tco  #430 (line in Coconut source)
    def _beside(p: Doc, g: bool, q: T.Any) -> Doc:  #430 (line in Coconut source)
        """p beside q (which is reduced, but maybe not forced), with a space between them if g."""  #430 (line in Coconut source)

        if _coconut.isinstance(p, _NoDoc):  #433 (line in Coconut source)
            _coconut_case_p_8 = p  #433 (line in Coconut source)
            return _coconut_case_p_8  #433 (line in Coconut source)
        if _coconut.isinstance(p, _Union):  #434 (line in Coconut source)
            _coconut_case_p1_0 = p.wide  #434 (line in Coconut source)
            p2 = p.narrow  #434 (line in Coconut source)
            return _Union(_Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(_coconut_case_p1_0), g, q))), _Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(p2), g, q))))  #434 (line in Coconut source)
        if _coconut.isinstance(p, _Empty):  #435 (line in Coconut source)
            return _force(q)  #435 (line in Coconut source)
        if _coconut.isinstance(p, _Nest):  #436 (line in Coconut source)
            k = p.k  #436 (line in Coconut source)
            _coconut_case_p_9 = p.nested  #436 (line in Coconut source)
            return _Nest(k, _Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(_coconut_case_p_9), g, q))))  #436 (line in Coconut source)
        if _coconut.isinstance(p, _Beside):  #437 (line in Coconut source)
            _coconut_case_p1_1 = p.left  #437 (line in Coconut source)
            g1 = p.spaced  #437 (line in Coconut source)
            q1 = p.right  #437 (line in Coconut source)
            q2 = q  #437 (line in Coconut source)
            if g1 == g:  #437 (line in Coconut source)
                g2 = g  #437 (line in Coconut source)
                return _beside(_coconut_case_p1_1, g1, _Later(_coconut_implicit_lambda(lambda _=None: _beside(q1, g2, q2))))  #437 (line in Coconut source)
        if _coconut.isinstance(p, _NilAbove):  #438 (line in Coconut source)
            _coconut_case_p_10 = p.below  #438 (line in Coconut source)
            return _NilAbove(_Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(_coconut_case_p_10), g, q))))  #438 (line in Coconut source)
        if _coconut.isinstance(p, _TextBeside):  #439 (line in Coconut source)
            s = p.details  #439 (line in Coconut source)
            size = p.size  #439 (line in Coconut source)
            _coconut_case_p_11 = p.rest  #439 (line in Coconut source)
            return _TextBeside(s, size, _Later(_coconut_implicit_lambda(lambda _=None: _beside_rest(_force(_coconut_case_p_11), g, q))))  #439 (line in Coconut source)
        if _coconut.bool():  #440 (line in Coconut source)
            _coconut_case_p_12 = _coconut_sentinel  #440 (line in Coconut source)
            return _beside(_reduce(_coconut_case_p_12), g, q)  #440 (line in Coconut source)


        raise _coconut.NotImplementedError  #430 (line in Coconut source)
else:  #430 (line in Coconut source)
    @_coconut_tco  #430 (line in Coconut source)
    @_coconut_match_params('0 p, g, q', {"p": 'Doc', "g": 'bool', "q": 'T.Any', "return": 'Doc'})  #431 (line in Coconut source)
    def _beside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #430 (line in Coconut source)
        """p beside q (which is reduced, but maybe not forced), with a space between them if g."""  #430 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #430 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #430 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #430 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #430 (line in Coconut source)
        if not _coconut_match_check_6:  #433 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("p" not in _coconut_match_kwargs):  #433 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _NoDoc):  #433 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[0]  #433 (line in Coconut source)
                    if not _coconut_match_kwargs:  #433 (line in Coconut source)
                        _coconut_match_check_6 = True  #433 (line in Coconut source)
            if _coconut_match_check_6:  #433 (line in Coconut source)
                p = _coconut_match_set_name_p  #433 (line in Coconut source)

                return p  #433 (line in Coconut source)

        if not _coconut_match_check_6:  #434 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #434 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #434 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #434 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #434 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #434 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, _Union):  #434 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is _Union and _coconut.len(_coconut_match_temp_62) == 2 else _coconut_match_data_fields(_coconut_match_temp_62, _Union, '_Union', 2)  #434 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_63  #434 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_64  #434 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #434 (line in Coconut source)
                        _coconut_match_set_name_p1 = _coconut_match_temp_65[0]  #434 (line in Coconut source)
                        _coconut_match_set_name_p2 = _coconut_match_temp_65[1]  #434 (line in Coconut source)
                        if not _coconut_match_kwargs:  #434 (line in Coconut source)
                            _coconut_match_check_6 = True  #434 (line in Coconut source)
            if _coconut_match_check_6:  #434 (line in Coconut source)
                p1 = _coconut_match_set_name_p1  #434 (line in Coconut source)
                p2 = _coconut_match_set_name_p2  #434 (line in Coconut source)
                g = _coconut_match_set_name_g  #434 (line in Coconut source)
                q = _coconut_match_set_name_q  #434 (line in Coconut source)

                return _Union(_Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(p1), g, q))), _Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(p2), g, q))))  #434 (line in Coconut source)

        if not _coconut_match_check_6:  #435 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #435 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #435 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #435 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #435 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, _Empty):  #435 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is _Empty and _coconut.len(_coconut_match_temp_66) == 0 else _coconut_match_data_fields(_coconut_match_temp_66, _Empty, '_Empty', 0)  #435 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_67  #435 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #435 (line in Coconut source)
                        if not _coconut_match_kwargs:  #435 (line in Coconut source)
                            _coconut_match_check_6 = True  #435 (line in Coconut source)
            if _coconut_match_check_6:  #435 (line in Coconut source)
                q = _coconut_match_set_name_q  #435 (line in Coconut source)

                return _coconut_tail_call_of(_force)(q)  #435 (line in Coconut source)

        if not _coconut_match_check_6:  #436 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #436 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #436 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #436 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #436 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #436 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_69, _Nest):  #436 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_temp_69 if _coconut_type(_coconut_match_temp_69) is _Nest and _coconut.len(_coconut_match_temp_69) == 2 else _coconut_match_data_fields(_coconut_match_temp_69, _Nest, '_Nest', 2)  #436 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_70  #436 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_71  #436 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #436 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_72[0]  #436 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_72[1]  #436 (line in Coconut source)
                        if not _coconut_match_kwargs:  #436 (line in Coconut source)
                            _coconut_match_check_6 = True  #436 (line in Coconut source)
            if _coconut_match_check_6:  #436 (line in Coconut source)
                k = _coconut_match_set_name_k  #436 (line in Coconut source)
                p = _coconut_match_set_name_p  #436 (line in Coconut source)
                g = _coconut_match_set_name_g  #436 (line in Coconut source)
                q = _coconut_match_set_name_q  #436 (line in Coconut source)

                return _Nest(k, _Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(p), g, q))))  #436 (line in Coconut source)

        if not _coconut_match_check_6:  #437 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #437 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q2" in _coconut_match_kwargs)):  #437 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0]  #437 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g2")  #437 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q2")  #437 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_73, _Beside):  #437 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is _Beside and _coconut.len(_coconut_match_temp_73) == 3 else _coconut_match_data_fields(_coconut_match_temp_73, _Beside, '_Beside', 3)  #437 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_match_temp_74  #437 (line in Coconut source)
                    _coconut_match_set_name_q2 = _coconut_match_temp_75  #437 (line in Coconut source)
                    if _coconut_match_temp_76 is not None:  #437 (line in Coconut source)
                        _coconut_match_set_name_p1 = _coconut_match_temp_76[0]  #437 (line in Coconut source)
                        _coconut_match_set_name_g1 = _coconut_match_temp_76[1]  #437 (line in Coconut source)
                        _coconut_match_set_name_q1 = _coconut_match_temp_76[2]  #437 (line in Coconut source)
                        if not _coconut_match_kwargs:  #437 (line in Coconut source)
                            _coconut_match_check_6 = True  #437 (line in Coconut source)
            if _coconut_match_check_6:  #437 (line in Coconut source)
                p1 = _coconut_match_set_name_p1  #437 (line in Coconut source)
                g1 = _coconut_match_set_name_g1  #437 (line in Coconut source)
                q1 = _coconut_match_set_name_q1  #437 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #437 (line in Coconut source)
                q2 = _coconut_match_set_name_q2  #437 (line in Coconut source)
                if g1 == g2:  #437 (line in Coconut source)

                    return _coconut_tail_call_of(_beside)(p1, g1, _Later(_coconut_implicit_lambda(lambda _=None: _beside(q1, g2, q2))))  #437 (line in Coconut source)
                else:  #437 (line in Coconut source)
                    _coconut_match_check_6 = False  #437 (line in Coconut source)

        if not _coconut_match_check_6:  #438 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #438 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #438 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #438 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #438 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #438 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, _NilAbove):  #438 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_temp_77 if _coconut_type(_coconut_match_temp_77) is _NilAbove and _coconut.len(_coconut_match_temp_77) == 1 else _coconut_match_data_fields(_coconut_match_temp_77, _NilAbove, '_NilAbove', 1)  #438 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_78  #438 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_79  #438 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #438 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_80[0]  #438 (line in Coconut source)
                        if not _coconut_match_kwargs:  #438 (line in Coconut source)
                            _coconut_match_check_6 = True  #438 (line in Coconut source)
            if _coconut_match_check_6:  #438 (line in Coconut source)
                p = _coconut_match_set_name_p  #438 (line in Coconut source)
                g = _coconut_match_set_name_g  #438 (line in Coconut source)
                q = _coconut_match_set_name_q  #438 (line in Coconut source)

                return _NilAbove(_Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(p), g, q))))  #438 (line in Coconut source)

        if not _coconut_match_check_6:  #439 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #439 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #439 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0]  #439 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #439 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #439 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, _TextBeside):  #439 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_temp_81 if _coconut_type(_coconut_match_temp_81) is _TextBeside and _coconut.len(_coconut_match_temp_81) == 3 else _coconut_match_data_fields(_coconut_match_temp_81, _TextBeside, '_TextBeside', 3)  #439 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_82  #439 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_83  #439 (line in Coconut source)
                    if _coconut_match_temp_84 is not None:  #439 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_84[0]  #439 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_84[1]  #439 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_84[2]  #439 (line in Coconut source)
                        if not _coconut_match_kwargs:  #439 (line in Coconut source)
                            _coconut_match_check_6 = True  #439 (line in Coconut source)
            if _coconut_match_check_6:  #439 (line in Coconut source)
                s = _coconut_match_set_name_s  #439 (line in Coconut source)
                size = _coconut_match_set_name_size  #439 (line in Coconut source)
                p = _coconut_match_set_name_p  #439 (line in Coconut source)
                g = _coconut_match_set_name_g  #439 (line in Coconut source)
                q = _coconut_match_set_name_q  #439 (line in Coconut source)

                return _TextBeside(s, size, _Later(_coconut_implicit_lambda(lambda _=None: _beside_rest(_force(p), g, q))))  #439 (line in Coconut source)

        if not _coconut_match_check_6:  #440 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #440 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #440 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #440 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #440 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #440 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_85, (_Beside, _Above)):  #440 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_85  #440 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_86  #440 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_87  #440 (line in Coconut source)
                    if not _coconut_match_kwargs:  #440 (line in Coconut source)
                        _coconut_match_check_6 = True  #440 (line in Coconut source)
            if _coconut_match_check_6:  #440 (line in Coconut source)
                p = _coconut_match_set_name_p  #440 (line in Coconut source)
                g = _coconut_match_set_name_g  #440 (line in Coconut source)
                q = _coconut_match_set_name_q  #440 (line in Coconut source)

                return _coconut_tail_call_of(_beside)(_reduce(p), g, q)  #440 (line in Coconut source)



        if _coconut_match_check_6 is False:  #430 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _beside:', _coconut_match_args, _coconut_match_kwargs)  #430 (line in Coconut source)




if TYPE_CHECKING:  #443 (line in Coconut source)
    @_coconut_tco  #443 (line in Coconut source)
    def _beside_rest(p: Doc, g: bool, q: T.Any) -> Doc:  #443 (line in Coconut source)

        if _coconut.isinstance(p, _Empty):  #445 (line in Coconut source)
            return _nil_beside(g, _force(q))  #445 (line in Coconut source)
        return _beside(p, g, q)  #446 (line in Coconut source)


else:  #443 (line in Coconut source)
    @_coconut_tco  #443 (line in Coconut source)
    @_coconut_match_params('0 p, g, q', {"p": 'Doc', "g": 'bool', "q": 'T.Any', "return": 'Doc'})  #444 (line in Coconut source)
    def _beside_rest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #443 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #443 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #443 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #443 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #443 (line in Coconut source)
        if not _coconut_match_check_7:  #445 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #445 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #445 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0]  #445 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #445 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #445 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, _Empty):  #445 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is _Empty and _coconut.len(_coconut_match_temp_88) == 0 else _coconut_match_data_fields(_coconut_match_temp_88, _Empty, '_Empty', 0)  #445 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_89  #445 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_90  #445 (line in Coconut source)
                    if _coconut_match_temp_91 is not None:  #445 (line in Coconut source)
                        if not _coconut_match_kwargs:  #445 (line in Coconut source)
                            _coconut_match_check_7 = True  #445 (line in Coconut source)
            if _coconut_match_check_7:  #445 (line in Coconut source)
                g = _coconut_match_set_name_g  #445 (line in Coconut source)
                q = _coconut_match_set_name_q  #445 (line in Coconut source)

                return _coconut_tail_call_of(_nil_beside)(g, _force(q))  #445 (line in Coconut source)

        if not _coconut_match_check_7:  #446 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #446 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #446 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #446 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #446 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #446 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_92  #446 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_93  #446 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_94  #446 (line in Coconut source)
                if not _coconut_match_kwargs:  #446 (line in Coconut source)
                    _coconut_match_check_7 = True  #446 (line in Coconut source)
            if _coconut_match_check_7:  #446 (line in Coconut source)
                p = _coconut_match_set_name_p  #446 (line in Coconut source)
                g = _coconut_match_set_name_g  #446 (line in Coconut source)
                q = _coconut_match_set_name_q  #446 (line in Coconut source)

                return _coconut_tail_call_of(_beside)(p, g, q)  #446 (line in Coconut source)



        if _coconut_match_check_7 is False:  #443 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _beside_rest:', _coconut_match_args, _coconut_match_kwargs)  #443 (line in Coconut source)




if TYPE_CHECKING:  #449 (line in Coconut source)
    @_coconut_tco  #449 (line in Coconut source)
    def _nil_beside(g: bool, q: Doc) -> Doc:  #449 (line in Coconut source)
        """q, after some text on the same line."""  #449 (line in Coconut source)

        if _coconut.isinstance(q, _Empty):  #452 (line in Coconut source)
            _coconut_case_q_4 = q  #452 (line in Coconut source)
            return _coconut_case_q_4  #452 (line in Coconut source)
        if _coconut.isinstance(q, _Nest):  #453 (line in Coconut source)
            _coconut_case_q_5 = q.nested  #453 (line in Coconut source)
            return _nil_beside(g, _force(_coconut_case_q_5))  #453 (line in Coconut source)
        if _coconut.isinstance(g, _coconut.bool) and g is True:  #454 (line in Coconut source)
            return _TextBeside(Chr(" "), 1, q)  #454 (line in Coconut source)
        return q  #455 (line in Coconut source)


else:  #449 (line in Coconut source)
    @_coconut_tco  #449 (line in Coconut source)
    @_coconut_match_params('0 g, q', {"g": 'bool', "q": 'Doc', "return": 'Doc'})  #450 (line in Coconut source)
    def _nil_beside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #449 (line in Coconut source)
        """q, after some text on the same line."""  #449 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #449 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #449 (line in Coconut source)
        while True:  #449 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #449 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #449 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #449 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #449 (line in Coconut source)
            if not _coconut_match_check_8:  #452 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #452 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #452 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #452 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_95, _Empty):  #452 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_95  #452 (line in Coconut source)
                        if not _coconut_match_kwargs:  #452 (line in Coconut source)
                            _coconut_match_check_8 = True  #452 (line in Coconut source)
                if _coconut_match_check_8:  #452 (line in Coconut source)
                    q = _coconut_match_set_name_q  #452 (line in Coconut source)

                    return q  #452 (line in Coconut source)

            if not _coconut_match_check_8:  #453 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #453 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("g" not in _coconut_match_kwargs):  #453 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #453 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[1]  #453 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_96, _Nest):  #453 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut_match_temp_96 if _coconut_type(_coconut_match_temp_96) is _Nest and _coconut.len(_coconut_match_temp_96) == 2 else _coconut_match_data_fields(_coconut_match_temp_96, _Nest, '_Nest', 2)  #453 (line in Coconut source)
                        if _coconut_match_temp_97 is not None:  #453 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_97[1]  #453 (line in Coconut source)
                            if not _coconut_match_kwargs:  #453 (line in Coconut source)
                                _coconut_match_check_8 = True  #453 (line in Coconut source)
                if _coconut_match_check_8:  #453 (line in Coconut source)
                    g = _coconut_match_set_name_g  #453 (line in Coconut source)
                    q = _coconut_match_set_name_q  #453 (line in Coconut source)

                    try:  #453 (line in Coconut source)
                        _coconut_tre_check_0 = _nil_beside is _coconut_recursive_func_3  #453 (line in Coconut source)
                    except _coconut.NameError:  #453 (line in Coconut source)
                        _coconut_tre_check_0 = False  #453 (line in Coconut source)
                    if _coconut_tre_check_0:  #453 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(g, _force(q))  #453 (line in Coconut source)
                        continue  #453 (line in Coconut source)
                    else:  #453 (line in Coconut source)
                        return _coconut_tail_call_of(_nil_beside)(g, _force(q))  #453 (line in Coconut source)


            if not _coconut_match_check_8:  #454 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #454 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #454 (line in Coconut source)
                    if _coconut_match_args[0] is True:  #454 (line in Coconut source)
                        _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #454 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_98  #454 (line in Coconut source)
                        if not _coconut_match_kwargs:  #454 (line in Coconut source)
                            _coconut_match_check_8 = True  #454 (line in Coconut source)
                if _coconut_match_check_8:  #454 (line in Coconut source)
                    q = _coconut_match_set_name_q  #454 (line in Coconut source)

                    return _TextBeside(Chr(" "), 1, q)  #454 (line in Coconut source)

            if not _coconut_match_check_8:  #455 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #455 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #455 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #455 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_99  #455 (line in Coconut source)
                    if not _coconut_match_kwargs:  #455 (line in Coconut source)
                        _coconut_match_check_8 = True  #455 (line in Coconut source)
                if _coconut_match_check_8:  #455 (line in Coconut source)
                    q = _coconut_match_set_name_q  #455 (line in Coconut source)

                    return q  #455 (line in Coconut source)



            if _coconut_match_check_8 is False:  #449 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _nil_beside:', _coconut_match_args, _coconut_match_kwargs)  #449 (line in Coconut source)
            return None  #449 (line in Coconut source)

    _coconut_recursive_func_3 = _nil_beside  #449 (line in Coconut source)



if TYPE_CHECKING:  #458 (line in Coconut source)
    _Docs = _coconut.TypeAliasType("_Docs", 'T.Tuple[Doc, ...]')  # type: _coconut.typing.TypeAlias  #458 (line in Coconut source)
else:  #458 (line in Coconut source)
    _Docs = _coconut_type_alias('_Docs', 'T.Tuple[Doc, ...]', _coconut.globals())  #458 (line in Coconut source)



@_coconut_tco  #461 (line in Coconut source)
def _sep_x(g: bool, ds: _Docs) -> Doc:  #461 (line in Coconut source)
    if ds:  #462 (line in Coconut source)
        return _coconut_tail_call_of(_sep1)(g, _reduce(ds[0]), 0, ds[1:])  #462 (line in Coconut source)
    return empty  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sep_x)  #461 (line in Coconut source)


def _vcat_later(ds: _Docs) -> _Later:  #465 (line in Coconut source)
    return _Later(_coconut_implicit_lambda(lambda _=None: _reduce(vcat(ds))))  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_vcat_later)  #465 (line in Coconut source)


if TYPE_CHECKING:  #468 (line in Coconut source)
    @_coconut_tco  #468 (line in Coconut source)
    def _sep1(g: bool, p: Doc, k: int, ds: _Docs) -> Doc:  #468 (line in Coconut source)
        """sep of p and nest(k, d) for every d in ds."""  #468 (line in Coconut source)

        if _coconut.isinstance(p, _NoDoc):  #471 (line in Coconut source)
            _coconut_case_p_13 = p  #471 (line in Coconut source)
            return _coconut_case_p_13  #471 (line in Coconut source)
        if _coconut.isinstance(p, _Union):  #472 (line in Coconut source)
            _coconut_case_p_14 = p.wide  #472 (line in Coconut source)
            q = p.narrow  #472 (line in Coconut source)
            return _Union(  #472 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _sep1(g, _force(_coconut_case_p_14), k, ds))), _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(q), False, k, _vcat_later(ds)))))  #473 (line in Coconut source)
        if _coconut.isinstance(p, _Empty):  #475 (line in Coconut source)
            return _mk_nest(k, _sep_x(g, ds))  #475 (line in Coconut source)
        if _coconut.isinstance(p, _Nest):  #476 (line in Coconut source)
            n = p.k  #476 (line in Coconut source)
            _coconut_case_p_15 = p.nested  #476 (line in Coconut source)
            return _Nest(n, _Later(_coconut_implicit_lambda(lambda _=None: _sep1(g, _force(_coconut_case_p_15), k - n, ds))))  #476 (line in Coconut source)
        if _coconut.isinstance(p, _NilAbove):  #477 (line in Coconut source)
            _coconut_case_p_16 = p.below  #477 (line in Coconut source)
            return _NilAbove(_Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(_coconut_case_p_16), False, k, _vcat_later(ds)))))  #477 (line in Coconut source)
        if _coconut.isinstance(p, _TextBeside):  #478 (line in Coconut source)
            s = p.details  #478 (line in Coconut source)
            size = p.size  #478 (line in Coconut source)
            _coconut_case_p_17 = p.rest  #478 (line in Coconut source)
            return _TextBeside(s, size, _Later(_coconut_implicit_lambda(lambda _=None: _sep_nb(g, _force(_coconut_case_p_17), k - size, ds))))  #478 (line in Coconut source)
        if _coconut.bool():  #479 (line in Coconut source)
            _coconut_case_p_18 = _coconut_sentinel  #479 (line in Coconut source)
            return _sep1(g, _reduce(_coconut_case_p_18), k, ds)  #479 (line in Coconut source)


        raise _coconut.NotImplementedError  #468 (line in Coconut source)
else:  #468 (line in Coconut source)
    @_coconut_tco  #468 (line in Coconut source)
    @_coconut_match_params('0 g, p, k, ds', {"g": 'bool', "p": 'Doc', "k": 'int', "ds": '_Docs', "return": 'Doc'})  #469 (line in Coconut source)
    def _sep1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #468 (line in Coconut source)
        """sep of p and nest(k, d) for every d in ds."""  #468 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #468 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #468 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #468 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #468 (line in Coconut source)
        if not _coconut_match_check_9:  #471 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("p" not in _coconut_match_kwargs):  #471 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], _NoDoc):  #471 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[1]  #471 (line in Coconut source)
                    if not _coconut_match_kwargs:  #471 (line in Coconut source)
                        _coconut_match_check_9 = True  #471 (line in Coconut source)
            if _coconut_match_check_9:  #471 (line in Coconut source)
                p = _coconut_match_set_name_p  #471 (line in Coconut source)

                return p  #471 (line in Coconut source)

        if not _coconut_match_check_9:  #472 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #472 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #472 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #472 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[1]  #472 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #472 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #472 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_100, _Union):  #472 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_temp_100 if _coconut_type(_coconut_match_temp_100) is _Union and _coconut.len(_coconut_match_temp_100) == 2 else _coconut_match_data_fields(_coconut_match_temp_100, _Union, '_Union', 2)  #472 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_101  #472 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_102  #472 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #472 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_103[0]  #472 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_103[1]  #472 (line in Coconut source)
                        if not _coconut_match_kwargs:  #472 (line in Coconut source)
                            _coconut_match_check_9 = True  #472 (line in Coconut source)
            if _coconut_match_check_9:  #472 (line in Coconut source)
                g = _coconut_match_set_name_g  #472 (line in Coconut source)
                p = _coconut_match_set_name_p  #472 (line in Coconut source)
                q = _coconut_match_set_name_q  #472 (line in Coconut source)
                k = _coconut_match_set_name_k  #472 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #472 (line in Coconut source)

                return _Union(  #472 (line in Coconut source)
                    _Later(_coconut_implicit_lambda(lambda _=None: _sep1(g, _force(p), k, ds))), _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(q), False, k, _vcat_later(ds)))))  #473 (line in Coconut source)

        if not _coconut_match_check_9:  #475 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #475 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #475 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #475 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1]  #475 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #475 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #475 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, _Empty):  #475 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_temp_104 if _coconut_type(_coconut_match_temp_104) is _Empty and _coconut.len(_coconut_match_temp_104) == 0 else _coconut_match_data_fields(_coconut_match_temp_104, _Empty, '_Empty', 0)  #475 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_105  #475 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_106  #475 (line in Coconut source)
                    if _coconut_match_temp_107 is not None:  #475 (line in Coconut source)
                        if not _coconut_match_kwargs:  #475 (line in Coconut source)
                            _coconut_match_check_9 = True  #475 (line in Coconut source)
            if _coconut_match_check_9:  #475 (line in Coconut source)
                g = _coconut_match_set_name_g  #475 (line in Coconut source)
                k = _coconut_match_set_name_k  #475 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #475 (line in Coconut source)

                return _coconut_tail_call_of(_mk_nest)(k, _sep_x(g, ds))  #475 (line in Coconut source)

        if not _coconut_match_check_9:  #476 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #476 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #476 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #476 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1]  #476 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #476 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #476 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_108, _Nest):  #476 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_temp_108 if _coconut_type(_coconut_match_temp_108) is _Nest and _coconut.len(_coconut_match_temp_108) == 2 else _coconut_match_data_fields(_coconut_match_temp_108, _Nest, '_Nest', 2)  #476 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_109  #476 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_110  #476 (line in Coconut source)
                    if _coconut_match_temp_111 is not None:  #476 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_111[0]  #476 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_111[1]  #476 (line in Coconut source)
                        if not _coconut_match_kwargs:  #476 (line in Coconut source)
                            _coconut_match_check_9 = True  #476 (line in Coconut source)
            if _coconut_match_check_9:  #476 (line in Coconut source)
                g = _coconut_match_set_name_g  #476 (line in Coconut source)
                n = _coconut_match_set_name_n  #476 (line in Coconut source)
                p = _coconut_match_set_name_p  #476 (line in Coconut source)
                k = _coconut_match_set_name_k  #476 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #476 (line in Coconut source)

                return _Nest(n, _Later(_coconut_implicit_lambda(lambda _=None: _sep1(g, _force(p), k - n, ds))))  #476 (line in Coconut source)

        if not _coconut_match_check_9:  #477 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #477 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #477 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1]  #477 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #477 (line in Coconut source)
                _coconut_match_temp_114 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #477 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_112, _NilAbove):  #477 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_temp_112 if _coconut_type(_coconut_match_temp_112) is _NilAbove and _coconut.len(_coconut_match_temp_112) == 1 else _coconut_match_data_fields(_coconut_match_temp_112, _NilAbove, '_NilAbove', 1)  #477 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_113  #477 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_114  #477 (line in Coconut source)
                    if _coconut_match_temp_115 is not None:  #477 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_115[0]  #477 (line in Coconut source)
                        if not _coconut_match_kwargs:  #477 (line in Coconut source)
                            _coconut_match_check_9 = True  #477 (line in Coconut source)
            if _coconut_match_check_9:  #477 (line in Coconut source)
                p = _coconut_match_set_name_p  #477 (line in Coconut source)
                k = _coconut_match_set_name_k  #477 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #477 (line in Coconut source)

                return _NilAbove(_Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(p), False, k, _vcat_later(ds)))))  #477 (line in Coconut source)

        if not _coconut_match_check_9:  #478 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #478 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #478 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #478 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1]  #478 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #478 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #478 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_116, _TextBeside):  #478 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_temp_116 if _coconut_type(_coconut_match_temp_116) is _TextBeside and _coconut.len(_coconut_match_temp_116) == 3 else _coconut_match_data_fields(_coconut_match_temp_116, _TextBeside, '_TextBeside', 3)  #478 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_117  #478 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_118  #478 (line in Coconut source)
                    if _coconut_match_temp_119 is not None:  #478 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_119[0]  #478 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_119[1]  #478 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_119[2]  #478 (line in Coconut source)
                        if not _coconut_match_kwargs:  #478 (line in Coconut source)
                            _coconut_match_check_9 = True  #478 (line in Coconut source)
            if _coconut_match_check_9:  #478 (line in Coconut source)
                g = _coconut_match_set_name_g  #478 (line in Coconut source)
                s = _coconut_match_set_name_s  #478 (line in Coconut source)
                size = _coconut_match_set_name_size  #478 (line in Coconut source)
                p = _coconut_match_set_name_p  #478 (line in Coconut source)
                k = _coconut_match_set_name_k  #478 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #478 (line in Coconut source)

                return _TextBeside(s, size, _Later(_coconut_implicit_lambda(lambda _=None: _sep_nb(g, _force(p), k - size, ds))))  #478 (line in Coconut source)

        if not _coconut_match_check_9:  #479 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #479 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #479 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #479 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #479 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #479 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #479 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_120  #479 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_122  #479 (line in Coconut source)
                _coconut_match_set_name_ds = _coconut_match_temp_123  #479 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_121, (_Beside, _Above)):  #479 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_121  #479 (line in Coconut source)
                    if not _coconut_match_kwargs:  #479 (line in Coconut source)
                        _coconut_match_check_9 = True  #479 (line in Coconut source)
            if _coconut_match_check_9:  #479 (line in Coconut source)
                g = _coconut_match_set_name_g  #479 (line in Coconut source)
                p = _coconut_match_set_name_p  #479 (line in Coconut source)
                k = _coconut_match_set_name_k  #479 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #479 (line in Coconut source)

                return _coconut_tail_call_of(_sep1)(g, _reduce(p), k, ds)  #479 (line in Coconut source)



        if _coconut_match_check_9 is False:  #468 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sep1:', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)




if TYPE_CHECKING:  #482 (line in Coconut source)
    @_coconut_tco  #482 (line in Coconut source)
    def _sep_nb(g: bool, p: Doc, k: int, ds: _Docs) -> Doc:  #482 (line in Coconut source)
        """_sep1, after some text."""  #482 (line in Coconut source)

        if _coconut.isinstance(p, _Nest):  #485 (line in Coconut source)
            _coconut_case_p_19 = p.nested  #485 (line in Coconut source)
            return _sep_nb(g, _force(_coconut_case_p_19), k, ds)  #485 (line in Coconut source)
        if _coconut.isinstance(p, _Empty):  #486 (line in Coconut source)
            return _mk_union(  #486 (line in Coconut source)
                _one_liner(_nil_beside(g, _reduce(hsep(ds) if g else hcat(ds)))),  #487 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _nil_above_nest(False, k, _reduce(vcat(ds))))))  #488 (line in Coconut source)
        return _sep1(g, p, k, ds)  #490 (line in Coconut source)


else:  #482 (line in Coconut source)
    @_coconut_tco  #482 (line in Coconut source)
    @_coconut_match_params('0 g, p, k, ds', {"g": 'bool', "p": 'Doc', "k": 'int', "ds": '_Docs', "return": 'Doc'})  #483 (line in Coconut source)
    def _sep_nb(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #482 (line in Coconut source)
        """_sep1, after some text."""  #482 (line in Coconut source)
        def _coconut_mock_3(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #482 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #482 (line in Coconut source)
        while True:  #482 (line in Coconut source)

            _coconut_match_check_10 = False  # type: _coconut.bool  #482 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #482 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #482 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #482 (line in Coconut source)
            if not _coconut_match_check_10:  #485 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #485 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #485 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #485 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut_match_args[1]  #485 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #485 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #485 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_124, _Nest):  #485 (line in Coconut source)
                        _coconut_match_temp_127 = _coconut_match_temp_124 if _coconut_type(_coconut_match_temp_124) is _Nest and _coconut.len(_coconut_match_temp_124) == 2 else _coconut_match_data_fields(_coconut_match_temp_124, _Nest, '_Nest', 2)  #485 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_125  #485 (line in Coconut source)
                        _coconut_match_set_name_ds = _coconut_match_temp_126  #485 (line in Coconut source)
                        if _coconut_match_temp_127 is not None:  #485 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_127[1]  #485 (line in Coconut source)
                            if not _coconut_match_kwargs:  #485 (line in Coconut source)
                                _coconut_match_check_10 = True  #485 (line in Coconut source)
                if _coconut_match_check_10:  #485 (line in Coconut source)
                    g = _coconut_match_set_name_g  #485 (line in Coconut source)
                    p = _coconut_match_set_name_p  #485 (line in Coconut source)
                    k = _coconut_match_set_name_k  #485 (line in Coconut source)
                    ds = _coconut_match_set_name_ds  #485 (line in Coconut source)

                    try:  #485 (line in Coconut source)
                        _coconut_tre_check_0 = _sep_nb is _coconut_recursive_func_4  #485 (line in Coconut source)
                    except _coconut.NameError:  #485 (line in Coconut source)
                        _coconut_tre_check_0 = False  #485 (line in Coconut source)
                    if _coconut_tre_check_0:  #485 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(g, _force(p), k, ds)  #485 (line in Coconut source)
                        continue  #485 (line in Coconut source)
                    else:  #485 (line in Coconut source)
                        return _coconut_tail_call_of(_sep_nb)(g, _force(p), k, ds)  #485 (line in Coconut source)


            if not _coconut_match_check_10:  #486 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #486 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #486 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #486 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_args[1]  #486 (line in Coconut source)
                    _coconut_match_temp_129 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #486 (line in Coconut source)
                    _coconut_match_temp_130 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #486 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_128, _Empty):  #486 (line in Coconut source)
                        _coconut_match_temp_131 = _coconut_match_temp_128 if _coconut_type(_coconut_match_temp_128) is _Empty and _coconut.len(_coconut_match_temp_128) == 0 else _coconut_match_data_fields(_coconut_match_temp_128, _Empty, '_Empty', 0)  #486 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_129  #486 (line in Coconut source)
                        _coconut_match_set_name_ds = _coconut_match_temp_130  #486 (line in Coconut source)
                        if _coconut_match_temp_131 is not None:  #486 (line in Coconut source)
                            if not _coconut_match_kwargs:  #486 (line in Coconut source)
                                _coconut_match_check_10 = True  #486 (line in Coconut source)
                if _coconut_match_check_10:  #486 (line in Coconut source)
                    g = _coconut_match_set_name_g  #486 (line in Coconut source)
                    k = _coconut_match_set_name_k  #486 (line in Coconut source)
                    ds = _coconut_match_set_name_ds  #486 (line in Coconut source)

                    return _coconut_tail_call_of(_mk_union)(  #486 (line in Coconut source)
                        _one_liner(_nil_beside(g, _reduce(hsep(ds) if g else hcat(ds)))),  #487 (line in Coconut source)
                        _Later(_coconut_implicit_lambda(lambda _=None: _nil_above_nest(False, k, _reduce(vcat(ds))))))  #488 (line in Coconut source)

            if not _coconut_match_check_10:  #490 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #490 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #490 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #490 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #490 (line in Coconut source)
                    _coconut_match_temp_134 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #490 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #490 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_132  #490 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_133  #490 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_134  #490 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_135  #490 (line in Coconut source)
                    if not _coconut_match_kwargs:  #490 (line in Coconut source)
                        _coconut_match_check_10 = True  #490 (line in Coconut source)
                if _coconut_match_check_10:  #490 (line in Coconut source)
                    g = _coconut_match_set_name_g  #490 (line in Coconut source)
                    p = _coconut_match_set_name_p  #490 (line in Coconut source)
                    k = _coconut_match_set_name_k  #490 (line in Coconut source)
                    ds = _coconut_match_set_name_ds  #490 (line in Coconut source)

                    return _coconut_tail_call_of(_sep1)(g, p, k, ds)  #490 (line in Coconut source)



            if _coconut_match_check_10 is False:  #482 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _sep_nb:', _coconut_match_args, _coconut_match_kwargs)  #482 (line in Coconut source)
            return None  #482 (line in Coconut source)

    _coconut_recursive_func_4 = _sep_nb  #482 (line in Coconut source)



@_coconut_tco  #493 (line in Coconut source)
def _fill(g: bool, ds: _Docs) -> Doc:  #493 (line in Coconut source)
    if ds:  #494 (line in Coconut source)
        return _coconut_tail_call_of(_fill1)(g, _reduce(ds[0]), 0, ds[1:])  #494 (line in Coconut source)
    return empty  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill)  #493 (line in Coconut source)


def _fill_later(g: bool, ds: _Docs) -> _Later:  #497 (line in Coconut source)
    return _Later(_coconut_implicit_lambda(lambda _=None: _fill(g, ds)))  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill_later)  #497 (line in Coconut source)


if TYPE_CHECKING:  #500 (line in Coconut source)
    @_coconut_tco  #500 (line in Coconut source)
    def _fill1(g: bool, p: Doc, k: int, ds: _Docs) -> Doc:  #500 (line in Coconut source)
        """fsep (or fcat) of p and nest(k, d) for every d in ds."""  #500 (line in Coconut source)

        if _coconut.isinstance(p, _NoDoc):  #503 (line in Coconut source)
            _coconut_case_p_20 = p  #503 (line in Coconut source)
            return _coconut_case_p_20  #503 (line in Coconut source)
        if _coconut.isinstance(p, _Union):  #504 (line in Coconut source)
            _coconut_case_p_21 = p.wide  #504 (line in Coconut source)
            q = p.narrow  #504 (line in Coconut source)
            return _Union(  #504 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _fill1(g, _force(_coconut_case_p_21), k, ds))), _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(q), False, k, _fill_later(g, ds)))))  #505 (line in Coconut source)
        if _coconut.isinstance(p, _Empty):  #507 (line in Coconut source)
            return _mk_nest(k, _fill(g, ds))  #507 (line in Coconut source)
        if _coconut.isinstance(p, _Nest):  #508 (line in Coconut source)
            n = p.k  #508 (line in Coconut source)
            _coconut_case_p_22 = p.nested  #508 (line in Coconut source)
            return _Nest(n, _Later(_coconut_implicit_lambda(lambda _=None: _fill1(g, _force(_coconut_case_p_22), k - n, ds))))  #508 (line in Coconut source)
        if _coconut.isinstance(p, _NilAbove):  #509 (line in Coconut source)
            _coconut_case_p_23 = p.below  #509 (line in Coconut source)
            return _NilAbove(_Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(_coconut_case_p_23), False, k, _fill_later(g, ds)))))  #509 (line in Coconut source)
        if _coconut.isinstance(p, _TextBeside):  #510 (line in Coconut source)
            s = p.details  #510 (line in Coconut source)
            size = p.size  #510 (line in Coconut source)
            _coconut_case_p_24 = p.rest  #510 (line in Coconut source)
            return _TextBeside(s, size, _Later(_coconut_implicit_lambda(lambda _=None: _fill_nb(g, _force(_coconut_case_p_24), k - size, ds))))  #510 (line in Coconut source)
        if _coconut.bool():  #511 (line in Coconut source)
            _coconut_case_p_25 = _coconut_sentinel  #511 (line in Coconut source)
            return _fill1(g, _reduce(_coconut_case_p_25), k, ds)  #511 (line in Coconut source)


        raise _coconut.NotImplementedError  #500 (line in Coconut source)
else:  #500 (line in Coconut source)
    @_coconut_tco  #500 (line in Coconut source)
    @_coconut_match_params('0 g, p, k, ds', {"g": 'bool', "p": 'Doc', "k": 'int', "ds": '_Docs', "return": 'Doc'})  #501 (line in Coconut source)
    def _fill1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #500 (line in Coconut source)
        """fsep (or fcat) of p and nest(k, d) for every d in ds."""  #500 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #500 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #500 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #500 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #500 (line in Coconut source)
        if not _coconut_match_check_11:  #503 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("p" not in _coconut_match_kwargs):  #503 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], _NoDoc):  #503 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[1]  #503 (line in Coconut source)
                    if not _coconut_match_kwargs:  #503 (line in Coconut source)
                        _coconut_match_check_11 = True  #503 (line in Coconut source)
            if _coconut_match_check_11:  #503 (line in Coconut source)
                p = _coconut_match_set_name_p  #503 (line in Coconut source)

                return p  #503 (line in Coconut source)

        if not _coconut_match_check_11:  #504 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #504 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #504 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #504 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[1]  #504 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #504 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #504 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_136, _Union):  #504 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_temp_136 if _coconut_type(_coconut_match_temp_136) is _Union and _coconut.len(_coconut_match_temp_136) == 2 else _coconut_match_data_fields(_coconut_match_temp_136, _Union, '_Union', 2)  #504 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_137  #504 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_138  #504 (line in Coconut source)
                    if _coconut_match_temp_139 is not None:  #504 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_139[0]  #504 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_139[1]  #504 (line in Coconut source)
                        if not _coconut_match_kwargs:  #504 (line in Coconut source)
                            _coconut_match_check_11 = True  #504 (line in Coconut source)
            if _coconut_match_check_11:  #504 (line in Coconut source)
                g = _coconut_match_set_name_g  #504 (line in Coconut source)
                p = _coconut_match_set_name_p  #504 (line in Coconut source)
                q = _coconut_match_set_name_q  #504 (line in Coconut source)
                k = _coconut_match_set_name_k  #504 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #504 (line in Coconut source)

                return _Union(  #504 (line in Coconut source)
                    _Later(_coconut_implicit_lambda(lambda _=None: _fill1(g, _force(p), k, ds))), _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(q), False, k, _fill_later(g, ds)))))  #505 (line in Coconut source)

        if not _coconut_match_check_11:  #507 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #507 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #507 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #507 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[1]  #507 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #507 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #507 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_140, _Empty):  #507 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_match_temp_140 if _coconut_type(_coconut_match_temp_140) is _Empty and _coconut.len(_coconut_match_temp_140) == 0 else _coconut_match_data_fields(_coconut_match_temp_140, _Empty, '_Empty', 0)  #507 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_141  #507 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_142  #507 (line in Coconut source)
                    if _coconut_match_temp_143 is not None:  #507 (line in Coconut source)
                        if not _coconut_match_kwargs:  #507 (line in Coconut source)
                            _coconut_match_check_11 = True  #507 (line in Coconut source)
            if _coconut_match_check_11:  #507 (line in Coconut source)
                g = _coconut_match_set_name_g  #507 (line in Coconut source)
                k = _coconut_match_set_name_k  #507 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #507 (line in Coconut source)

                return _coconut_tail_call_of(_mk_nest)(k, _fill(g, ds))  #507 (line in Coconut source)

        if not _coconut_match_check_11:  #508 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #508 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #508 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #508 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_match_args[1]  #508 (line in Coconut source)
                _coconut_match_temp_145 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #508 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #508 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_144, _Nest):  #508 (line in Coconut source)
                    _coconut_match_temp_147 = _coconut_match_temp_144 if _coconut_type(_coconut_match_temp_144) is _Nest and _coconut.len(_coconut_match_temp_144) == 2 else _coconut_match_data_fields(_coconut_match_temp_144, _Nest, '_Nest', 2)  #508 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_145  #508 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_146  #508 (line in Coconut source)
                    if _coconut_match_temp_147 is not None:  #508 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_147[0]  #508 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_147[1]  #508 (line in Coconut source)
                        if not _coconut_match_kwargs:  #508 (line in Coconut source)
                            _coconut_match_check_11 = True  #508 (line in Coconut source)
            if _coconut_match_check_11:  #508 (line in Coconut source)
                g = _coconut_match_set_name_g  #508 (line in Coconut source)
                n = _coconut_match_set_name_n  #508 (line in Coconut source)
                p = _coconut_match_set_name_p  #508 (line in Coconut source)
                k = _coconut_match_set_name_k  #508 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #508 (line in Coconut source)

                return _Nest(n, _Later(_coconut_implicit_lambda(lambda _=None: _fill1(g, _force(p), k - n, ds))))  #508 (line in Coconut source)

        if not _coconut_match_check_11:  #509 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #509 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #509 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #509 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[1]  #509 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #509 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #509 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_148, _NilAbove):  #509 (line in Coconut source)
                    _coconut_match_temp_151 = _coconut_match_temp_148 if _coconut_type(_coconut_match_temp_148) is _NilAbove and _coconut.len(_coconut_match_temp_148) == 1 else _coconut_match_data_fields(_coconut_match_temp_148, _NilAbove, '_NilAbove', 1)  #509 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_149  #509 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_150  #509 (line in Coconut source)
                    if _coconut_match_temp_151 is not None:  #509 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_151[0]  #509 (line in Coconut source)
                        if not _coconut_match_kwargs:  #509 (line in Coconut source)
                            _coconut_match_check_11 = True  #509 (line in Coconut source)
            if _coconut_match_check_11:  #509 (line in Coconut source)
                g = _coconut_match_set_name_g  #509 (line in Coconut source)
                p = _coconut_match_set_name_p  #509 (line in Coconut source)
                k = _coconut_match_set_name_k  #509 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #509 (line in Coconut source)

                return _NilAbove(_Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(p), False, k, _fill_later(g, ds)))))  #509 (line in Coconut source)

        if not _coconut_match_check_11:  #510 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #510 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #510 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #510 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[1]  #510 (line in Coconut source)
                _coconut_match_temp_153 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #510 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #510 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_152, _TextBeside):  #510 (line in Coconut source)
                    _coconut_match_temp_155 = _coconut_match_temp_152 if _coconut_type(_coconut_match_temp_152) is _TextBeside and _coconut.len(_coconut_match_temp_152) == 3 else _coconut_match_data_fields(_coconut_match_temp_152, _TextBeside, '_TextBeside', 3)  #510 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_153  #510 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_154  #510 (line in Coconut source)
                    if _coconut_match_temp_155 is not None:  #510 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_155[0]  #510 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_155[1]  #510 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_155[2]  #510 (line in Coconut source)
                        if not _coconut_match_kwargs:  #510 (line in Coconut source)
                            _coconut_match_check_11 = True  #510 (line in Coconut source)
            if _coconut_match_check_11:  #510 (line in Coconut source)
                g = _coconut_match_set_name_g  #510 (line in Coconut source)
                s = _coconut_match_set_name_s  #510 (line in Coconut source)
                size = _coconut_match_set_name_size  #510 (line in Coconut source)
                p = _coconut_match_set_name_p  #510 (line in Coconut source)
                k = _coconut_match_set_name_k  #510 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #510 (line in Coconut source)

                return _TextBeside(s, size, _Later(_coconut_implicit_lambda(lambda _=None: _fill_nb(g, _force(p), k - size, ds))))  #510 (line in Coconut source)

        if not _coconut_match_check_11:  #511 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #511 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #511 (line in Coconut source)
                _coconut_match_temp_156 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #511 (line in Coconut source)
                _coconut_match_temp_157 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #511 (line in Coconut source)
                _coconut_match_temp_158 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #511 (line in Coconut source)
                _coconut_match_temp_159 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #511 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_156  #511 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_158  #511 (line in Coconut source)
                _coconut_match_set_name_ds = _coconut_match_temp_159  #511 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_157, (_Beside, _Above)):  #511 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_157  #511 (line in Coconut source)
                    if not _coconut_match_kwargs:  #511 (line in Coconut source)
                        _coconut_match_check_11 = True  #511 (line in Coconut source)
            if _coconut_match_check_11:  #511 (line in Coconut source)
                g = _coconut_match_set_name_g  #511 (line in Coconut source)
                p = _coconut_match_set_name_p  #511 (line in Coconut source)
                k = _coconut_match_set_name_k  #511 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #511 (line in Coconut source)

                return _coconut_tail_call_of(_fill1)(g, _reduce(p), k, ds)  #511 (line in Coconut source)



        if _coconut_match_check_11 is False:  #500 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fill1:', _coconut_match_args, _coconut_match_kwargs)  #500 (line in Coconut source)




if TYPE_CHECKING:  #514 (line in Coconut source)
    @_coconut_tco  #514 (line in Coconut source)
    def _fill_nb(g: bool, p: Doc, k: int, ds: _Docs) -> Doc:  #514 (line in Coconut source)
        """_fill1, after some text."""  #514 (line in Coconut source)

        if _coconut.isinstance(p, _Nest):  #517 (line in Coconut source)
            _coconut_case_p_26 = p.nested  #517 (line in Coconut source)
            return _fill_nb(g, _force(_coconut_case_p_26), k, ds)  #517 (line in Coconut source)
        _coconut_case_item_0 = ds  #518 (line in Coconut source)
        if _coconut.isinstance(p, _Empty) and _coconut.bool():  #518 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #518 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 0  #518 (line in Coconut source)
            _coconut_case_p_27 = p  #518 (line in Coconut source)
            return _coconut_case_p_27  #518 (line in Coconut source)
        _coconut_case_item_1 = ds  #519 (line in Coconut source)
        if _coconut.isinstance(p, _Empty) and _coconut.bool():  #519 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #519 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #519 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #519 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _Empty)  #519 (line in Coconut source)
            _coconut_case_p_28 = p  #519 (line in Coconut source)
            _coconut_case_ds_0 = _coconut.tuple(_coconut_case_item_1)[1:]  #519 (line in Coconut source)
            return _fill_nb(g, _coconut_case_p_28, k, _coconut_case_ds_0)  #519 (line in Coconut source)
        if _coconut.isinstance(p, _Empty):  #520 (line in Coconut source)
            _coconut_case_ds_1 = _coconut_sentinel  #520 (line in Coconut source)
            return _mk_union(  #520 (line in Coconut source)
                _nil_beside(g, _fill1(g, _elide_nest(_one_liner(_reduce(_coconut_case_ds_1[0]))), k - 1 if g else k, _coconut_case_ds_1[1:])),  #521 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _nil_above_nest(False, k, _fill(g, _coconut_case_ds_1)))))  #522 (line in Coconut source)
        _coconut_case_p_29 = _coconut_case_ds_2 = _coconut_sentinel  #524 (line in Coconut source)
        return _fill1(g, _coconut_case_p_29, k, _coconut_case_ds_2)  #524 (line in Coconut source)


else:  #514 (line in Coconut source)
    @_coconut_tco  #514 (line in Coconut source)
    @_coconut_match_params('0 g, p, k, ds', {"g": 'bool', "p": 'Doc', "k": 'int', "ds": '_Docs', "return": 'Doc'})  #515 (line in Coconut source)
    def _fill_nb(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #514 (line in Coconut source)
        """_fill1, after some text."""  #514 (line in Coconut source)
        def _coconut_mock_4(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #514 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #514 (line in Coconut source)
        while True:  #514 (line in Coconut source)

            _coconut_match_check_12 = False  # type: _coconut.bool  #514 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #514 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #514 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #514 (line in Coconut source)
            if not _coconut_match_check_12:  #517 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #517 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #517 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #517 (line in Coconut source)
                    _coconut_match_temp_160 = _coconut_match_args[1]  #517 (line in Coconut source)
                    _coconut_match_temp_161 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #517 (line in Coconut source)
                    _coconut_match_temp_162 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #517 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_160, _Nest):  #517 (line in Coconut source)
                        _coconut_match_temp_163 = _coconut_match_temp_160 if _coconut_type(_coconut_match_temp_160) is _Nest and _coconut.len(_coconut_match_temp_160) == 2 else _coconut_match_data_fields(_coconut_match_temp_160, _Nest, '_Nest', 2)  #517 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_161  #517 (line in Coconut source)
                        _coconut_match_set_name_ds = _coconut_match_temp_162  #517 (line in Coconut source)
                        if _coconut_match_temp_163 is not None:  #517 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_163[1]  #517 (line in Coconut source)
                            if not _coconut_match_kwargs:  #517 (line in Coconut source)
                                _coconut_match_check_12 = True  #517 (line in Coconut source)
                if _coconut_match_check_12:  #517 (line in Coconut source)
                    g = _coconut_match_set_name_g  #517 (line in Coconut source)
                    p = _coconut_match_set_name_p  #517 (line in Coconut source)
                    k = _coconut_match_set_name_k  #517 (line in Coconut source)
                    ds = _coconut_match_set_name_ds  #517 (line in Coconut source)

                    try:  #517 (line in Coconut source)
                        _coconut_tre_check_0 = _fill_nb is _coconut_recursive_func_5  #517 (line in Coconut source)
                    except _coconut.NameError:  #517 (line in Coconut source)
                        _coconut_tre_check_0 = False  #517 (line in Coconut source)
                    if _coconut_tre_check_0:  #517 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4(g, _force(p), k, ds)  #517 (line in Coconut source)
                        continue  #517 (line in Coconut source)
                    else:  #517 (line in Coconut source)
                        return _coconut_tail_call_of(_fill_nb)(g, _force(p), k, ds)  #517 (line in Coconut source)


            if not _coconut_match_check_12:  #518 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #518 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("p" not in _coconut_match_kwargs):  #518 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[1], _Empty):  #518 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_args[1]  #518 (line in Coconut source)
                        _coconut_match_temp_164 = _coconut_match_args[3]  #518 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_164, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_164, _coconut.list) or _coconut.isinstance(_coconut_match_temp_164, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_164) == 0):  #518 (line in Coconut source)
                            if not _coconut_match_kwargs:  #518 (line in Coconut source)
                                _coconut_match_check_12 = True  #518 (line in Coconut source)
                if _coconut_match_check_12:  #518 (line in Coconut source)
                    p = _coconut_match_set_name_p  #518 (line in Coconut source)
                    if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_164, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_164, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_164, _coconut.str_like_types)):  #518 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _fill_nb:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #518 (line in Coconut source)

                    return p  #518 (line in Coconut source)

            if not _coconut_match_check_12:  #519 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #519 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("g" not in _coconut_match_kwargs) and ("p" not in _coconut_match_kwargs) and ("k" not in _coconut_match_kwargs):  #519 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #519 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_args[2]  #519 (line in Coconut source)
                    _coconut_match_temp_165 = _coconut_match_args[3]  #519 (line in Coconut source)
                    if ((isinstance)(_coconut_match_args[1], _Empty)) and ((_coconut.isinstance(_coconut_match_temp_165, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_165, _coconut.list) or _coconut.isinstance(_coconut_match_temp_165, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_165) >= 1):  #519 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_args[1]  #519 (line in Coconut source)
                        _coconut_match_temp_166 = _coconut_match_temp_165[0]  #519 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_166, _Empty):  #519 (line in Coconut source)
                            _coconut_match_temp_167 = _coconut_match_temp_166 if _coconut_type(_coconut_match_temp_166) is _Empty and _coconut.len(_coconut_match_temp_166) == 0 else _coconut_match_data_fields(_coconut_match_temp_166, _Empty, '_Empty', 0)  #519 (line in Coconut source)
                            _coconut_match_temp_168 = _coconut.tuple(_coconut_match_temp_165)[1:]  #519 (line in Coconut source)
                            if _coconut_match_temp_167 is not None:  #519 (line in Coconut source)
                                _coconut_match_set_name_ds = _coconut_match_temp_168  #519 (line in Coconut source)
                                if not _coconut_match_kwargs:  #519 (line in Coconut source)
                                    _coconut_match_check_12 = True  #519 (line in Coconut source)
                if _coconut_match_check_12:  #519 (line in Coconut source)
                    g = _coconut_match_set_name_g  #519 (line in Coconut source)
                    p = _coconut_match_set_name_p  #519 (line in Coconut source)
                    k = _coconut_match_set_name_k  #519 (line in Coconut source)
                    ds = _coconut_match_set_name_ds  #519 (line in Coconut source)
                    if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_165, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_165, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_165, _coconut.str_like_types)):  #519 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _fill_nb:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #519 (line in Coconut source)

                    try:  #519 (line in Coconut source)
                        _coconut_tre_check_0 = _fill_nb is _coconut_recursive_func_5  #519 (line in Coconut source)
                    except _coconut.NameError:  #519 (line in Coconut source)
                        _coconut_tre_check_0 = False  #519 (line in Coconut source)
                    if _coconut_tre_check_0:  #519 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4(g, p, k, ds)  #519 (line in Coconut source)
                        continue  #519 (line in Coconut source)
                    else:  #519 (line in Coconut source)
                        return _coconut_tail_call_of(_fill_nb)(g, p, k, ds)  #519 (line in Coconut source)


            if not _coconut_match_check_12:  #520 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #520 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #520 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #520 (line in Coconut source)
                    _coconut_match_temp_169 = _coconut_match_args[1]  #520 (line in Coconut source)
                    _coconut_match_temp_170 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #520 (line in Coconut source)
                    _coconut_match_temp_171 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #520 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_169, _Empty):  #520 (line in Coconut source)
                        _coconut_match_temp_172 = _coconut_match_temp_169 if _coconut_type(_coconut_match_temp_169) is _Empty and _coconut.len(_coconut_match_temp_169) == 0 else _coconut_match_data_fields(_coconut_match_temp_169, _Empty, '_Empty', 0)  #520 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_170  #520 (line in Coconut source)
                        _coconut_match_set_name_ds = _coconut_match_temp_171  #520 (line in Coconut source)
                        if _coconut_match_temp_172 is not None:  #520 (line in Coconut source)
                            if not _coconut_match_kwargs:  #520 (line in Coconut source)
                                _coconut_match_check_12 = True  #520 (line in Coconut source)
                if _coconut_match_check_12:  #520 (line in Coconut source)
                    g = _coconut_match_set_name_g  #520 (line in Coconut source)
                    k = _coconut_match_set_name_k  #520 (line in Coconut source)
                    ds = _coconut_match_set_name_ds  #520 (line in Coconut source)

                    return _coconut_tail_call_of(_mk_union)(  #520 (line in Coconut source)
                        _nil_beside(g, _fill1(g, _elide_nest(_one_liner(_reduce(ds[0]))), k - 1 if g else k, ds[1:])),  #521 (line in Coconut source)
                        _Later(_coconut_implicit_lambda(lambda _=None: _nil_above_nest(False, k, _fill(g, ds)))))  #522 (line in Coconut source)

            if not _coconut_match_check_12:  #524 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #524 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #524 (line in Coconut source)
                    _coconut_match_temp_173 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #524 (line in Coconut source)
                    _coconut_match_temp_174 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #524 (line in Coconut source)
                    _coconut_match_temp_175 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #524 (line in Coconut source)
                    _coconut_match_temp_176 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #524 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_173  #524 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_174  #524 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_175  #524 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_176  #524 (line in Coconut source)
                    if not _coconut_match_kwargs:  #524 (line in Coconut source)
                        _coconut_match_check_12 = True  #524 (line in Coconut source)
                if _coconut_match_check_12:  #524 (line in Coconut source)
                    g = _coconut_match_set_name_g  #524 (line in Coconut source)
                    p = _coconut_match_set_name_p  #524 (line in Coconut source)
                    k = _coconut_match_set_name_k  #524 (line in Coconut source)
                    ds = _coconut_match_set_name_ds  #524 (line in Coconut source)

                    return _coconut_tail_call_of(_fill1)(g, p, k, ds)  #524 (line in Coconut source)



            if _coconut_match_check_12 is False:  #514 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _fill_nb:', _coconut_match_args, _coconut_match_kwargs)  #514 (line in Coconut source)
            return None  #514 (line in Coconut source)

    _coconut_recursive_func_5 = _fill_nb  #514 (line in Coconut source)



if TYPE_CHECKING:  #527 (line in Coconut source)
    @_coconut_tco  #527 (line in Coconut source)
    def _elide_nest(d: Doc) -> Doc:  #527 (line in Coconut source)

        if _coconut.isinstance(d, _Nest):  #529 (line in Coconut source)
            _coconut_case_d_0 = d.nested  #529 (line in Coconut source)
            return _force(_coconut_case_d_0)  #529 (line in Coconut source)
        return d  #530 (line in Coconut source)


else:  #527 (line in Coconut source)
    @_coconut_tco  #527 (line in Coconut source)
    @_coconut_match_params('0 d', {"d": 'Doc', "return": 'Doc'})  #528 (line in Coconut source)
    def _elide_nest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #527 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #527 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #527 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #527 (line in Coconut source)
        if not _coconut_match_check_13:  #529 (line in Coconut source)
            if _coconut_match_args_len == 1:  #529 (line in Coconut source)
                _coconut_match_temp_177 = _coconut_match_args[0]  #529 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_177, _Nest):  #529 (line in Coconut source)
                    _coconut_match_temp_178 = _coconut_match_temp_177 if _coconut_type(_coconut_match_temp_177) is _Nest and _coconut.len(_coconut_match_temp_177) == 2 else _coconut_match_data_fields(_coconut_match_temp_177, _Nest, '_Nest', 2)  #529 (line in Coconut source)
                    if _coconut_match_temp_178 is not None:  #529 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_178[1]  #529 (line in Coconut source)
                        if not _coconut_match_kwargs:  #529 (line in Coconut source)
                            _coconut_match_check_13 = True  #529 (line in Coconut source)
            if _coconut_match_check_13:  #529 (line in Coconut source)
                d = _coconut_match_set_name_d  #529 (line in Coconut source)

                return _coconut_tail_call_of(_force)(d)  #529 (line in Coconut source)

        if not _coconut_match_check_13:  #530 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)):  #530 (line in Coconut source)
                _coconut_match_temp_179 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #530 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_179  #530 (line in Coconut source)
                if not _coconut_match_kwargs:  #530 (line in Coconut source)
                    _coconut_match_check_13 = True  #530 (line in Coconut source)
            if _coconut_match_check_13:  #530 (line in Coconut source)
                d = _coconut_match_set_name_d  #530 (line in Coconut source)

                return d  #530 (line in Coconut source)



        if _coconut_match_check_13 is False:  #527 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _elide_nest:', _coconut_match_args, _coconut_match_kwargs)  #527 (line in Coconut source)




if TYPE_CHECKING:  #533 (line in Coconut source)
    @_coconut_tco  #533 (line in Coconut source)
    def _one_liner(d: Doc) -> Doc:  #533 (line in Coconut source)
        """Only the layouts of a document that are on one line."""  #533 (line in Coconut source)

        if _coconut.isinstance(d, _NilAbove):  #536 (line in Coconut source)
            return _NoDoc()  #536 (line in Coconut source)
        if _coconut.isinstance(d, _TextBeside):  #537 (line in Coconut source)
            s = d.details  #537 (line in Coconut source)
            size = d.size  #537 (line in Coconut source)
            _coconut_case_p_30 = d.rest  #537 (line in Coconut source)
            return _TextBeside(s, size, _Later(_coconut_implicit_lambda(lambda _=None: _one_liner(_force(_coconut_case_p_30)))))  #537 (line in Coconut source)
        if _coconut.isinstance(d, _Nest):  #538 (line in Coconut source)
            k = d.k  #538 (line in Coconut source)
            _coconut_case_p_31 = d.nested  #538 (line in Coconut source)
            return _Nest(k, _Later(_coconut_implicit_lambda(lambda _=None: _one_liner(_force(_coconut_case_p_31)))))  #538 (line in Coconut source)
        if _coconut.isinstance(d, _Union):  #539 (line in Coconut source)
            _coconut_case_p_32 = d.wide  #539 (line in Coconut source)
            return _one_liner(_force(_coconut_case_p_32))  #539 (line in Coconut source)
        return d  #540 (line in Coconut source)


# Choosing a layout. _best gets rid of the _Unions, by picking the first
#  layout if its first line fits. width is how much space is left, and used is
#  how much of it the text on this line so far takes up (or None at the start
#  of a line).


else:  #533 (line in Coconut source)
    @_coconut_tco  #533 (line in Coconut source)
    @_coconut_match_params('0 d', {"d": 'Doc', "return": 'Doc'})  #534 (line in Coconut source)
    def _one_liner(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #533 (line in Coconut source)
        """Only the layouts of a document that are on one line."""  #533 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #533 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #533 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #533 (line in Coconut source)
        if not _coconut_match_check_14:  #536 (line in Coconut source)
            if _coconut_match_args_len == 1:  #536 (line in Coconut source)
                _coconut_match_temp_180 = _coconut_match_args[0]  #536 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_180, _NilAbove):  #536 (line in Coconut source)
                    _coconut_match_temp_181 = _coconut_match_temp_180 if _coconut_type(_coconut_match_temp_180) is _NilAbove and _coconut.len(_coconut_match_temp_180) == 1 else _coconut_match_data_fields(_coconut_match_temp_180, _NilAbove, '_NilAbove', 1)  #536 (line in Coconut source)
                    if _coconut_match_temp_181 is not None:  #536 (line in Coconut source)
                        if not _coconut_match_kwargs:  #536 (line in Coconut source)
                            _coconut_match_check_14 = True  #536 (line in Coconut source)
            if _coconut_match_check_14:  #536 (line in Coconut source)

                return _NoDoc()  #536 (line in Coconut source)

        if not _coconut_match_check_14:  #537 (line in Coconut source)
            if _coconut_match_args_len == 1:  #537 (line in Coconut source)
                _coconut_match_temp_182 = _coconut_match_args[0]  #537 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_182, _TextBeside):  #537 (line in Coconut source)
                    _coconut_match_temp_183 = _coconut_match_temp_182 if _coconut_type(_coconut_match_temp_182) is _TextBeside and _coconut.len(_coconut_match_temp_182) == 3 else _coconut_match_data_fields(_coconut_match_temp_182, _TextBeside, '_TextBeside', 3)  #537 (line in Coconut source)
                    if _coconut_match_temp_183 is not None:  #537 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_183[0]  #537 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_183[1]  #537 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_183[2]  #537 (line in Coconut source)
                        if not _coconut_match_kwargs:  #537 (line in Coconut source)
                            _coconut_match_check_14 = True  #537 (line in Coconut source)
            if _coconut_match_check_14:  #537 (line in Coconut source)
                s = _coconut_match_set_name_s  #537 (line in Coconut source)
                size = _coconut_match_set_name_size  #537 (line in Coconut source)
                p = _coconut_match_set_name_p  #537 (line in Coconut source)

                return _TextBeside(s, size, _Later(_coconut_implicit_lambda(lambda _=None: _one_liner(_force(p)))))  #537 (line in Coconut source)

        if not _coconut_match_check_14:  #538 (line in Coconut source)
            if _coconut_match_args_len == 1:  #538 (line in Coconut source)
                _coconut_match_temp_184 = _coconut_match_args[0]  #538 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_184, _Nest):  #538 (line in Coconut source)
                    _coconut_match_temp_185 = _coconut_match_temp_184 if _coconut_type(_coconut_match_temp_184) is _Nest and _coconut.len(_coconut_match_temp_184) == 2 else _coconut_match_data_fields(_coconut_match_temp_184, _Nest, '_Nest', 2)  #538 (line in Coconut source)
                    if _coconut_match_temp_185 is not None:  #538 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_185[0]  #538 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_185[1]  #538 (line in Coconut source)
                        if not _coconut_match_kwargs:  #538 (line in Coconut source)
                            _coconut_match_check_14 = True  #538 (line in Coconut source)
            if _coconut_match_check_14:  #538 (line in Coconut source)
                k = _coconut_match_set_name_k  #538 (line in Coconut source)
                p = _coconut_match_set_name_p  #538 (line in Coconut source)

                return _Nest(k, _Later(_coconut_implicit_lambda(lambda _=None: _one_liner(_force(p)))))  #538 (line in Coconut source)

        if not _coconut_match_check_14:  #539 (line in Coconut source)
            if _coconut_match_args_len == 1:  #539 (line in Coconut source)
                _coconut_match_temp_186 = _coconut_match_args[0]  #539 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_186, _Union):  #539 (line in Coconut source)
                    _coconut_match_temp_187 = _coconut_match_temp_186 if _coconut_type(_coconut_match_temp_186) is _Union and _coconut.len(_coconut_match_temp_186) == 2 else _coconut_match_data_fields(_coconut_match_temp_186, _Union, '_Union', 2)  #539 (line in Coconut source)
                    if _coconut_match_temp_187 is not None:  #539 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_187[0]  #539 (line in Coconut source)
                        if not _coconut_match_kwargs:  #539 (line in Coconut source)
                            _coconut_match_check_14 = True  #539 (line in Coconut source)
            if _coconut_match_check_14:  #539 (line in Coconut source)
                p = _coconut_match_set_name_p  #539 (line in Coconut source)

                return _coconut_tail_call_of(_one_liner)(_force(p))  #539 (line in Coconut source)

        if not _coconut_match_check_14:  #540 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)):  #540 (line in Coconut source)
                _coconut_match_temp_188 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #540 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_188  #540 (line in Coconut source)
                if not _coconut_match_kwargs:  #540 (line in Coconut source)
                    _coconut_match_check_14 = True  #540 (line in Coconut source)
            if _coconut_match_check_14:  #540 (line in Coconut source)
                d = _coconut_match_set_name_d  #540 (line in Coconut source)

                return d  #540 (line in Coconut source)









        if _coconut_match_check_14 is False:  #533 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _one_liner:', _coconut_match_args, _coconut_match_kwargs)  #533 (line in Coconut source)




if TYPE_CHECKING:  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    def _best(ribbon: int, width: float, used: _coconut.typing.Optional[int], d: Doc) -> Doc:  #549 (line in Coconut source)

        if _coconut.isinstance(d, _NilAbove):  #551 (line in Coconut source)
            _coconut_case_p_33 = d.below  #551 (line in Coconut source)
            _coconut_case_r_0 = ribbon  #551 (line in Coconut source)
            _coconut_case_w_0 = width  #551 (line in Coconut source)
            return _NilAbove(_Later(_coconut_implicit_lambda(lambda _=None: _best(_coconut_case_r_0, _coconut_case_w_0 - ((0 if used is None else used)), None, _force(_coconut_case_p_33)))))  #551 (line in Coconut source)
        if _coconut.isinstance(d, _TextBeside):  #552 (line in Coconut source)
            s = d.details  #552 (line in Coconut source)
            size = d.size  #552 (line in Coconut source)
            _coconut_case_p_34 = d.rest  #552 (line in Coconut source)
            _coconut_case_r_1 = ribbon  #552 (line in Coconut source)
            _coconut_case_w_1 = width  #552 (line in Coconut source)
            return _TextBeside(s, size, _Later(_coconut_implicit_lambda(lambda _=None: _best(_coconut_case_r_1, _coconut_case_w_1, ((0 if used is None else used)) + size, _force(_coconut_case_p_34)))))  #553 (line in Coconut source)
        if used is None and _coconut.isinstance(d, _Nest):  #554 (line in Coconut source)
            k = d.k  #554 (line in Coconut source)
            _coconut_case_p_35 = d.nested  #554 (line in Coconut source)
            _coconut_case_r_2 = ribbon  #554 (line in Coconut source)
            _coconut_case_w_2 = width  #554 (line in Coconut source)
            return _Nest(k, _Later(_coconut_implicit_lambda(lambda _=None: _best(_coconut_case_r_2, _coconut_case_w_2 - k, None, _force(_coconut_case_p_35)))))  #554 (line in Coconut source)
        if _coconut.isinstance(d, _Nest):  #555 (line in Coconut source)
            _coconut_case_used_0 = _coconut_sentinel  #555 (line in Coconut source)
            _coconut_case_p_36 = d.nested  #555 (line in Coconut source)
            _coconut_case_r_3 = ribbon  #555 (line in Coconut source)
            _coconut_case_w_3 = width  #555 (line in Coconut source)
            return _best(_coconut_case_r_3, _coconut_case_w_3, _coconut_case_used_0, _force(_coconut_case_p_36))  #555 (line in Coconut source)
        if _coconut.isinstance(d, _Union):  #556 (line in Coconut source)
            _coconut_case_p_37 = d.wide  #556 (line in Coconut source)
            q = d.narrow  #556 (line in Coconut source)
            _coconut_case_r_4 = ribbon  #556 (line in Coconut source)
            _coconut_case_w_4 = width  #556 (line in Coconut source)
            _coconut_where_wide_0 = _best(_coconut_case_r_4, _coconut_case_w_4, used, _force(_coconut_case_p_37))  #558 (line in Coconut source)
            return _coconut_where_wide_0 if _fits(min(_coconut_case_w_4, _coconut_case_r_4) - ((0 if used is None else used)), _coconut_where_wide_0) else _best(_coconut_case_r_4, _coconut_case_w_4, used, _force(q))  #557 (line in Coconut source)

        return d  #559 (line in Coconut source)


else:  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    @_coconut_match_params('2 ribbon, width, used, d', {"ribbon": 'int', "width": 'float', "used": '_coconut.typing.Optional[int]', "d": 'Doc', "return": 'Doc'})  #550 (line in Coconut source)
    def _best(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #549 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #549 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #549 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #549 (line in Coconut source)
        if not _coconut_match_check_15:  #551 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("r" not in _coconut_match_kwargs) and ("w" not in _coconut_match_kwargs) and ("used" not in _coconut_match_kwargs):  #551 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_args[0]  #551 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[1]  #551 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_args[2]  #551 (line in Coconut source)
                _coconut_match_temp_189 = _coconut_match_args[3]  #551 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_189, _NilAbove):  #551 (line in Coconut source)
                    _coconut_match_temp_190 = _coconut_match_temp_189 if _coconut_type(_coconut_match_temp_189) is _NilAbove and _coconut.len(_coconut_match_temp_189) == 1 else _coconut_match_data_fields(_coconut_match_temp_189, _NilAbove, '_NilAbove', 1)  #551 (line in Coconut source)
                    if _coconut_match_temp_190 is not None:  #551 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_190[0]  #551 (line in Coconut source)
                        if not _coconut_match_kwargs:  #551 (line in Coconut source)
                            _coconut_match_check_15 = True  #551 (line in Coconut source)
            if _coconut_match_check_15:  #551 (line in Coconut source)
                r = _coconut_match_set_name_r  #551 (line in Coconut source)
                w = _coconut_match_set_name_w  #551 (line in Coconut source)
                used = _coconut_match_set_name_used  #551 (line in Coconut source)
                p = _coconut_match_set_name_p  #551 (line in Coconut source)

                return _NilAbove(_Later(_coconut_implicit_lambda(lambda _=None: _best(r, w - ((0 if used is None else used)), None, _force(p)))))  #551 (line in Coconut source)

        if not _coconut_match_check_15:  #552 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("r" not in _coconut_match_kwargs) and ("w" not in _coconut_match_kwargs) and ("used" not in _coconut_match_kwargs):  #552 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_args[0]  #552 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[1]  #552 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_args[2]  #552 (line in Coconut source)
                _coconut_match_temp_191 = _coconut_match_args[3]  #552 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_191, _TextBeside):  #552 (line in Coconut source)
                    _coconut_match_temp_192 = _coconut_match_temp_191 if _coconut_type(_coconut_match_temp_191) is _TextBeside and _coconut.len(_coconut_match_temp_191) == 3 else _coconut_match_data_fields(_coconut_match_temp_191, _TextBeside, '_TextBeside', 3)  #552 (line in Coconut source)
                    if _coconut_match_temp_192 is not None:  #552 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_192[0]  #552 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_192[1]  #552 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_192[2]  #552 (line in Coconut source)
                        if not _coconut_match_kwargs:  #552 (line in Coconut source)
                            _coconut_match_check_15 = True  #552 (line in Coconut source)
            if _coconut_match_check_15:  #552 (line in Coconut source)
                r = _coconut_match_set_name_r  #552 (line in Coconut source)
                w = _coconut_match_set_name_w  #552 (line in Coconut source)
                used = _coconut_match_set_name_used  #552 (line in Coconut source)
                s = _coconut_match_set_name_s  #552 (line in Coconut source)
                size = _coconut_match_set_name_size  #552 (line in Coconut source)
                p = _coconut_match_set_name_p  #552 (line in Coconut source)

                return _TextBeside(s, size, _Later(_coconut_implicit_lambda(lambda _=None: _best(r, w, ((0 if used is None else used)) + size, _force(p)))))  #553 (line in Coconut source)

        if not _coconut_match_check_15:  #554 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("r" not in _coconut_match_kwargs) and ("w" not in _coconut_match_kwargs):  #554 (line in Coconut source)
                if _coconut_match_args[2] is None:  #554 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_args[0]  #554 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_args[1]  #554 (line in Coconut source)
                    _coconut_match_temp_193 = _coconut_match_args[3]  #554 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_193, _Nest):  #554 (line in Coconut source)
                        _coconut_match_temp_194 = _coconut_match_temp_193 if _coconut_type(_coconut_match_temp_193) is _Nest and _coconut.len(_coconut_match_temp_193) == 2 else _coconut_match_data_fields(_coconut_match_temp_193, _Nest, '_Nest', 2)  #554 (line in Coconut source)
                        if _coconut_match_temp_194 is not None:  #554 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_194[0]  #554 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_194[1]  #554 (line in Coconut source)
                            if not _coconut_match_kwargs:  #554 (line in Coconut source)
                                _coconut_match_check_15 = True  #554 (line in Coconut source)
            if _coconut_match_check_15:  #554 (line in Coconut source)
                r = _coconut_match_set_name_r  #554 (line in Coconut source)
                w = _coconut_match_set_name_w  #554 (line in Coconut source)
                k = _coconut_match_set_name_k  #554 (line in Coconut source)
                p = _coconut_match_set_name_p  #554 (line in Coconut source)

                return _Nest(k, _Later(_coconut_implicit_lambda(lambda _=None: _best(r, w - k, None, _force(p)))))  #554 (line in Coconut source)

        if not _coconut_match_check_15:  #555 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("r" not in _coconut_match_kwargs) and ("w" not in _coconut_match_kwargs) and ("used" not in _coconut_match_kwargs):  #555 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_args[0]  #555 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[1]  #555 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_args[2]  #555 (line in Coconut source)
                _coconut_match_temp_195 = _coconut_match_args[3]  #555 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_195, _Nest):  #555 (line in Coconut source)
                    _coconut_match_temp_196 = _coconut_match_temp_195 if _coconut_type(_coconut_match_temp_195) is _Nest and _coconut.len(_coconut_match_temp_195) == 2 else _coconut_match_data_fields(_coconut_match_temp_195, _Nest, '_Nest', 2)  #555 (line in Coconut source)
                    if _coconut_match_temp_196 is not None:  #555 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_196[1]  #555 (line in Coconut source)
                        if not _coconut_match_kwargs:  #555 (line in Coconut source)
                            _coconut_match_check_15 = True  #555 (line in Coconut source)
            if _coconut_match_check_15:  #555 (line in Coconut source)
                r = _coconut_match_set_name_r  #555 (line in Coconut source)
                w = _coconut_match_set_name_w  #555 (line in Coconut source)
                used = _coconut_match_set_name_used  #555 (line in Coconut source)
                p = _coconut_match_set_name_p  #555 (line in Coconut source)

                return _coconut_tail_call_of(_best)(r, w, used, _force(p))  #555 (line in Coconut source)

        if not _coconut_match_check_15:  #556 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("r" not in _coconut_match_kwargs) and ("w" not in _coconut_match_kwargs) and ("used" not in _coconut_match_kwargs):  #556 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_args[0]  #556 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[1]  #556 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_args[2]  #556 (line in Coconut source)
                _coconut_match_temp_197 = _coconut_match_args[3]  #556 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_197, _Union):  #556 (line in Coconut source)
                    _coconut_match_temp_198 = _coconut_match_temp_197 if _coconut_type(_coconut_match_temp_197) is _Union and _coconut.len(_coconut_match_temp_197) == 2 else _coconut_match_data_fields(_coconut_match_temp_197, _Union, '_Union', 2)  #556 (line in Coconut source)
                    if _coconut_match_temp_198 is not None:  #556 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_198[0]  #556 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_198[1]  #556 (line in Coconut source)
                        if not _coconut_match_kwargs:  #556 (line in Coconut source)
                            _coconut_match_check_15 = True  #556 (line in Coconut source)
            if _coconut_match_check_15:  #556 (line in Coconut source)
                r = _coconut_match_set_name_r  #556 (line in Coconut source)
                w = _coconut_match_set_name_w  #556 (line in Coconut source)
                used = _coconut_match_set_name_used  #556 (line in Coconut source)
                p = _coconut_match_set_name_p  #556 (line in Coconut source)
                q = _coconut_match_set_name_q  #556 (line in Coconut source)

                _coconut_where_wide_0 = _best(r, w, used, _force(p))  #558 (line in Coconut source)
                if _fits(min(w, r) - ((0 if used is None else used)), _coconut_where_wide_0):  #557 (line in Coconut source)
                    return _coconut_where_wide_0  #557 (line in Coconut source)
                return _coconut_tail_call_of(_best)(r, w, used, _force(q))  #557 (line in Coconut source)


        if not _coconut_match_check_15:  #559 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("d" in _coconut_match_kwargs)):  #559 (line in Coconut source)
                _coconut_match_temp_199 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("d")  #559 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_199  #559 (line in Coconut source)
                if not _coconut_match_kwargs:  #559 (line in Coconut source)
                    _coconut_match_check_15 = True  #559 (line in Coconut source)
            if _coconut_match_check_15:  #559 (line in Coconut source)
                d = _coconut_match_set_name_d  #559 (line in Coconut source)

                return d  #559 (line in Coconut source)



        if _coconut_match_check_15 is False:  #549 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _best:', _coconut_match_args, _coconut_match_kwargs)  #549 (line in Coconut source)




if TYPE_CHECKING:  #562 (line in Coconut source)
    @_coconut_tco  #562 (line in Coconut source)
    def _fits(n: float, d: Doc) -> bool:  #562 (line in Coconut source)
        """Whether the first line of a document fits in n characters."""  #562 (line in Coconut source)

        if n < 0 or (isinstance)(d, _NoDoc):  #565 (line in Coconut source)
            return False  #565 (line in Coconut source)
        if _coconut.isinstance(d, _TextBeside):  #566 (line in Coconut source)
            size = d.size  #566 (line in Coconut source)
            p = d.rest  #566 (line in Coconut source)
            return _fits(n - size, _force(p))  #566 (line in Coconut source)
        return True  #567 (line in Coconut source)


else:  #562 (line in Coconut source)
    @_coconut_tco  #562 (line in Coconut source)
    @_coconut_match_params('0 n, d', {"n": 'float', "d": 'Doc', "return": 'bool'})  #563 (line in Coconut source)
    def _fits(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #562 (line in Coconut source)
        """Whether the first line of a document fits in n characters."""  #562 (line in Coconut source)
        def _coconut_mock_5(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #562 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #562 (line in Coconut source)
        while True:  #562 (line in Coconut source)

            _coconut_match_check_16 = False  # type: _coconut.bool  #562 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #562 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #562 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #562 (line in Coconut source)
            if not _coconut_match_check_16:  #565 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #565 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #565 (line in Coconut source)
                    _coconut_match_temp_200 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #565 (line in Coconut source)
                    _coconut_match_temp_201 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #565 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_200  #565 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_201  #565 (line in Coconut source)
                    if not _coconut_match_kwargs:  #565 (line in Coconut source)
                        _coconut_match_check_16 = True  #565 (line in Coconut source)
                if _coconut_match_check_16:  #565 (line in Coconut source)
                    n = _coconut_match_set_name_n  #565 (line in Coconut source)
                    d = _coconut_match_set_name_d  #565 (line in Coconut source)
                    if n < 0 or (isinstance)(d, _NoDoc):  #565 (line in Coconut source)

                        return False  #565 (line in Coconut source)
                    else:  #565 (line in Coconut source)
                        _coconut_match_check_16 = False  #565 (line in Coconut source)

            if not _coconut_match_check_16:  #566 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #566 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #566 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[0]  #566 (line in Coconut source)
                    _coconut_match_temp_202 = _coconut_match_args[1]  #566 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_202, _TextBeside):  #566 (line in Coconut source)
                        _coconut_match_temp_203 = _coconut_match_temp_202 if _coconut_type(_coconut_match_temp_202) is _TextBeside and _coconut.len(_coconut_match_temp_202) == 3 else _coconut_match_data_fields(_coconut_match_temp_202, _TextBeside, '_TextBeside', 3)  #566 (line in Coconut source)
                        if _coconut_match_temp_203 is not None:  #566 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_203[1]  #566 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_203[2]  #566 (line in Coconut source)
                            if not _coconut_match_kwargs:  #566 (line in Coconut source)
                                _coconut_match_check_16 = True  #566 (line in Coconut source)
                if _coconut_match_check_16:  #566 (line in Coconut source)
                    n = _coconut_match_set_name_n  #566 (line in Coconut source)
                    size = _coconut_match_set_name_size  #566 (line in Coconut source)
                    p = _coconut_match_set_name_p  #566 (line in Coconut source)

                    try:  #566 (line in Coconut source)
                        _coconut_tre_check_0 = _fits is _coconut_recursive_func_6  #566 (line in Coconut source)
                    except _coconut.NameError:  #566 (line in Coconut source)
                        _coconut_tre_check_0 = False  #566 (line in Coconut source)
                    if _coconut_tre_check_0:  #566 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_5(n - size, _force(p))  #566 (line in Coconut source)
                        continue  #566 (line in Coconut source)
                    else:  #566 (line in Coconut source)
                        return _coconut_tail_call_of(_fits)(n - size, _force(p))  #566 (line in Coconut source)


            if not _coconut_match_check_16:  #567 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #567 (line in Coconut source)
                if _coconut_match_args_len == 2:  #567 (line in Coconut source)
                    if not _coconut_match_kwargs:  #567 (line in Coconut source)
                        _coconut_match_check_16 = True  #567 (line in Coconut source)
                if _coconut_match_check_16:  #567 (line in Coconut source)

                    return True  #567 (line in Coconut source)



            if _coconut_match_check_16 is False:  #562 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _fits:', _coconut_match_args, _coconut_match_kwargs)  #562 (line in Coconut source)
            return None  #562 (line in Coconut source)

    _coconut_recursive_func_6 = _fits  #562 (line in Coconut source)



if TYPE_CHECKING:  #570 (line in Coconut source)
    @_coconut_tco  #570 (line in Coconut source)
    def _non_empty_set(d: Doc) -> bool:  #570 (line in Coconut source)
        """Whether a document has any layouts."""  #570 (line in Coconut source)

        if _coconut.isinstance(d, _NoDoc):  #573 (line in Coconut source)
            return False  #573 (line in Coconut source)
        if _coconut.isinstance(d, _TextBeside):  #574 (line in Coconut source)
            _coconut_case_p_38 = d.rest  #574 (line in Coconut source)
            return _non_empty_set(_force(_coconut_case_p_38))  #574 (line in Coconut source)
        if _coconut.isinstance(d, _Nest):  #575 (line in Coconut source)
            _coconut_case_p_39 = d.nested  #575 (line in Coconut source)
            return _non_empty_set(_force(_coconut_case_p_39))  #575 (line in Coconut source)
        return True  #576 (line in Coconut source)


# Rendering:


else:  #570 (line in Coconut source)
    @_coconut_tco  #570 (line in Coconut source)
    @_coconut_match_params('1 d', {"d": 'Doc', "return": 'bool'})  #571 (line in Coconut source)
    def _non_empty_set(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #570 (line in Coconut source)
        """Whether a document has any layouts."""  #570 (line in Coconut source)
        def _coconut_mock_6(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #570 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #570 (line in Coconut source)
        while True:  #570 (line in Coconut source)

            _coconut_match_check_17 = False  # type: _coconut.bool  #570 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #570 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #570 (line in Coconut source)
            if not _coconut_match_check_17:  #573 (line in Coconut source)
                if _coconut_match_args_len == 1:  #573 (line in Coconut source)
                    _coconut_match_temp_204 = _coconut_match_args[0]  #573 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_204, _NoDoc):  #573 (line in Coconut source)
                        _coconut_match_temp_205 = _coconut_match_temp_204 if _coconut_type(_coconut_match_temp_204) is _NoDoc and _coconut.len(_coconut_match_temp_204) == 0 else _coconut_match_data_fields(_coconut_match_temp_204, _NoDoc, '_NoDoc', 0)  #573 (line in Coconut source)
                        if _coconut_match_temp_205 is not None:  #573 (line in Coconut source)
                            if not _coconut_match_kwargs:  #573 (line in Coconut source)
                                _coconut_match_check_17 = True  #573 (line in Coconut source)
                if _coconut_match_check_17:  #573 (line in Coconut source)

                    return False  #573 (line in Coconut source)

            if not _coconut_match_check_17:  #574 (line in Coconut source)
                if _coconut_match_args_len == 1:  #574 (line in Coconut source)
                    _coconut_match_temp_206 = _coconut_match_args[0]  #574 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_206, _TextBeside):  #574 (line in Coconut source)
                        _coconut_match_temp_207 = _coconut_match_temp_206 if _coconut_type(_coconut_match_temp_206) is _TextBeside and _coconut.len(_coconut_match_temp_206) == 3 else _coconut_match_data_fields(_coconut_match_temp_206, _TextBeside, '_TextBeside', 3)  #574 (line in Coconut source)
                        if _coconut_match_temp_207 is not None:  #574 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_207[2]  #574 (line in Coconut source)
                            if not _coconut_match_kwargs:  #574 (line in Coconut source)
                                _coconut_match_check_17 = True  #574 (line in Coconut source)
                if _coconut_match_check_17:  #574 (line in Coconut source)
                    p = _coconut_match_set_name_p  #574 (line in Coconut source)

                    try:  #574 (line in Coconut source)
                        _coconut_tre_check_0 = _non_empty_set is _coconut_recursive_func_7  #574 (line in Coconut source)
                    except _coconut.NameError:  #574 (line in Coconut source)
                        _coconut_tre_check_0 = False  #574 (line in Coconut source)
                    if _coconut_tre_check_0:  #574 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_6(_force(p))  #574 (line in Coconut source)
                        continue  #574 (line in Coconut source)
                    else:  #574 (line in Coconut source)
                        return _coconut_tail_call_of(_non_empty_set)(_force(p))  #574 (line in Coconut source)


            if not _coconut_match_check_17:  #575 (line in Coconut source)
                if _coconut_match_args_len == 1:  #575 (line in Coconut source)
                    _coconut_match_temp_208 = _coconut_match_args[0]  #575 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_208, _Nest):  #575 (line in Coconut source)
                        _coconut_match_temp_209 = _coconut_match_temp_208 if _coconut_type(_coconut_match_temp_208) is _Nest and _coconut.len(_coconut_match_temp_208) == 2 else _coconut_match_data_fields(_coconut_match_temp_208, _Nest, '_Nest', 2)  #575 (line in Coconut source)
                        if _coconut_match_temp_209 is not None:  #575 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_209[1]  #575 (line in Coconut source)
                            if not _coconut_match_kwargs:  #575 (line in Coconut source)
                                _coconut_match_check_17 = True  #575 (line in Coconut source)
                if _coconut_match_check_17:  #575 (line in Coconut source)
                    p = _coconut_match_set_name_p  #575 (line in Coconut source)

                    try:  #575 (line in Coconut source)
                        _coconut_tre_check_0 = _non_empty_set is _coconut_recursive_func_7  #575 (line in Coconut source)
                    except _coconut.NameError:  #575 (line in Coconut source)
                        _coconut_tre_check_0 = False  #575 (line in Coconut source)
                    if _coconut_tre_check_0:  #575 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_6(_force(p))  #575 (line in Coconut source)
                        continue  #575 (line in Coconut source)
                    else:  #575 (line in Coconut source)
                        return _coconut_tail_call_of(_non_empty_set)(_force(p))  #575 (line in Coconut source)


            if not _coconut_match_check_17:  #576 (line in Coconut source)
                if _coconut_match_args_len == 1:  #576 (line in Coconut source)
                    if not _coconut_match_kwargs:  #576 (line in Coconut source)
                        _coconut_match_check_17 = True  #576 (line in Coconut source)
                if _coconut_match_check_17:  #576 (line in Coconut source)

                    return True  #576 (line in Coconut source)






            if _coconut_match_check_17 is False:  #570 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _non_empty_set:', _coconut_match_args, _coconut_match_kwargs)  #570 (line in Coconut source)
            return None  #570 (line in Coconut source)

    _coconut_recursive_func_7 = _non_empty_set  #570 (line in Coconut source)



class _coconut_union_Mode(_coconut.union_base):  #582 (line in Coconut source)
    """
    data Mode = PageMode | ZigZagMode | LeftMode | OneLineMode
    -- how to lay out a document: PageMode is the normal way, ZigZagMode moves
    --  text that's indented too far back to the left, between lines of
    --  slashes, LeftMode leaves out all indentation, and OneLineMode puts
    --  everything on one line
    """  #589 (line in Coconut source)
    __slots__ = ()  #582 (line in Coconut source)
    if TYPE_CHECKING:  #582 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PageMode], _coconut.typing.Type[ZigZagMode], _coconut.typing.Type[LeftMode], _coconut.typing.Type[OneLineMode]], ...]]'  #582 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Mode]]'  #582 (line in Coconut source)
    else:  #582 (line in Coconut source)
        _coconut_union_variants = ('PageMode', 'ZigZagMode', 'LeftMode', 'OneLineMode')  #582 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Mode'))(_coconut_union_Mode)  #582 (line in Coconut source)
class PageMode(_coconut_union_Mode, _coconut.collections.namedtuple("PageMode", ()), _coconut.union_variant):  #590 (line in Coconut source)
    __slots__ = ()  #590 (line in Coconut source)
    _coconut_is_data = True  #590 (line in Coconut source)
    __match_args__ = ()  #590 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #590 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #590 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #590 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #590 (line in Coconut source)
    def __eq__(self, other):  #590 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #590 (line in Coconut source)
    def __hash__(self):  #590 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #590 (line in Coconut source)
    if not TYPE_CHECKING:  #590 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #590 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #590 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #590 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #590 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #590 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #590 (line in Coconut source)

class ZigZagMode(_coconut_union_Mode, _coconut.collections.namedtuple("ZigZagMode", ()), _coconut.union_variant):  #591 (line in Coconut source)
    __slots__ = ()  #591 (line in Coconut source)
    _coconut_is_data = True  #591 (line in Coconut source)
    __match_args__ = ()  #591 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #591 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #591 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #591 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #591 (line in Coconut source)
    def __eq__(self, other):  #591 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #591 (line in Coconut source)
    def __hash__(self):  #591 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #591 (line in Coconut source)
    if not TYPE_CHECKING:  #591 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #591 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #591 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #591 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #591 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #591 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #591 (line in Coconut source)

class LeftMode(_coconut_union_Mode, _coconut.collections.namedtuple("LeftMode", ()), _coconut.union_variant):  #592 (line in Coconut source)
    __slots__ = ()  #592 (line in Coconut source)
    _coconut_is_data = True  #592 (line in Coconut source)
    __match_args__ = ()  #592 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #592 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #592 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #592 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #592 (line in Coconut source)
    def __eq__(self, other):  #592 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #592 (line in Coconut source)
    def __hash__(self):  #592 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #592 (line in Coconut source)
    if not TYPE_CHECKING:  #592 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #592 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #592 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #592 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #592 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #592 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #592 (line in Coconut source)

class OneLineMode(_coconut_union_Mode, _coconut.collections.namedtuple("OneLineMode", ()), _coconut.union_variant):  #593 (line in Coconut source)
    __slots__ = ()  #593 (line in Coconut source)
    _coconut_is_data = True  #593 (line in Coconut source)
    __match_args__ = ()  #593 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #593 (line in Coconut source)
    def __eq__(self, other):  #593 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #593 (line in Coconut source)
    def __hash__(self):  #593 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #593 (line in Coconut source)
    if not TYPE_CHECKING:  #593 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #593 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #593 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #593 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #593 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #593 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #593 (line in Coconut source)



if TYPE_CHECKING:  #582 (line in Coconut source)
    Mode = PageMode | ZigZagMode | LeftMode | OneLineMode  #582 (line in Coconut source)
else:  #582 (line in Coconut source)
    _coconut_union_Mode.__union_variants__ = (PageMode, ZigZagMode, LeftMode, OneLineMode)  #582 (line in Coconut source)
    _coconut_union_Mode.__union__ = _coconut_union_Mode  #582 (line in Coconut source)
    Mode = _coconut_union_Mode  #582 (line in Coconut source)

deriving("Enum", "Bounded", "Read")(Mode)  #596 (line in Coconut source)


class Style(_coconut.typing.NamedTuple("Style", [("mode", 'Mode'), ("lineLength", 'int'), ("ribbonsPerLine", 'float')])):  #599 (line in Coconut source)
    """
    data Style = Style {mode :: Mode, lineLength :: Int, ribbonsPerLine :: Float}
    -- ribbonsPerLine is the ratio of lineLength to how much of it can be text
    --  rather than indentation
    """  #604 (line in Coconut source)


    __slots__ = ()  #599 (line in Coconut source)
    _coconut_is_data = True  #599 (line in Coconut source)
    __match_args__ = ('mode', 'lineLength', 'ribbonsPerLine')  #599 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #599 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #599 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #599 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #599 (line in Coconut source)
    def __eq__(self, other):  #599 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #599 (line in Coconut source)
    def __hash__(self):  #599 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #599 (line in Coconut source)
    if not TYPE_CHECKING:  #599 (line in Coconut source)
        mode: Mode  #599 (line in Coconut source)
        lineLength: int  #599 (line in Coconut source)
        ribbonsPerLine: float  #599 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #599 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #599 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #599 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #599 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #599 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mode, lineLength, ribbonsPerLine,) = _coconut.data_field_getters(3)  #599 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #599 (line in Coconut source)
    def __new__(cls, mode: Mode=PageMode(), lineLength: int=100, ribbonsPerLine: float=1.5):  #599 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (mode, lineLength, ribbonsPerLine))  #599 (line in Coconut source)
    if not TYPE_CHECKING:  #599 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #599 (line in Coconut source)
        _field_defaults = {"mode": __new__.__defaults__[0], "lineLength": __new__.__defaults__[1], "ribbonsPerLine": __new__.__defaults__[2]}  #599 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mode', 'lineLength', 'ribbonsPerLine'))  #599 (line in Coconut source)

mode = ((lambda _coconut_obj: _coconut_obj.mode) if TYPE_CHECKING else _coconut.operator.attrgetter("mode"))  #607 (line in Coconut source)
lineLength = ((lambda _coconut_obj: _coconut_obj.lineLength) if TYPE_CHECKING else _coconut.operator.attrgetter("lineLength"))  #608 (line in Coconut source)
ribbonsPerLine = ((lambda _coconut_obj: _coconut_obj.ribbonsPerLine) if TYPE_CHECKING else _coconut.operator.attrgetter("ribbonsPerLine"))  #609 (line in Coconut source)

#: style :: Style
#: -- PageMode, with lines of 100 characters and 1.5 ribbons on each
style: Style = Style()  #613 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #613 (line in Coconut source)


if TYPE_CHECKING:  # a linked list, (last piece, the ones before it) or None  #616 (line in Coconut source)
    _Pieces = _coconut.TypeAliasType("_Pieces", 'T.Any')  # type: _coconut.typing.TypeAlias  # a linked list, (last piece, the ones before it) or None  #616 (line in Coconut source)
else:  # a linked list, (last piece, the ones before it) or None  #616 (line in Coconut source)
    _Pieces = _coconut_type_alias('_Pieces', 'T.Any', _coconut.globals())  # a linked list, (last piece, the ones before it) or None  #616 (line in Coconut source)



@_coconut_tco  #619 (line in Coconut source)
def _lay_easily(newline: TextDetails, one_line: bool, d: Doc, done: _Pieces) -> _Pieces:  #619 (line in Coconut source)
    """Adds the pieces of a document's simplest layout, without any indentation, to done."""  #620 (line in Coconut source)
    while True:  #619 (line in Coconut source)
        _coconut_case_match_to_0 = d  #620 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #622 (line in Coconut source)
        if TYPE_CHECKING:  #622 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #622 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #622 (line in Coconut source)
            _coconut_match_set_name_q = _coconut_sentinel  #622 (line in Coconut source)
            p = _coconut_sentinel  #622 (line in Coconut source)
            q = _coconut_sentinel  #622 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Union):  #622 (line in Coconut source)
            _coconut_match_temp_210 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Union and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Union, '_Union', 2)  #622 (line in Coconut source)
            if _coconut_match_temp_210 is not None:  #622 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_210[0]  #622 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_210[1]  #622 (line in Coconut source)
                _coconut_case_match_check_0 = True  #622 (line in Coconut source)
        if _coconut_case_match_check_0:  #622 (line in Coconut source)
            p = _coconut_match_set_name_p  #622 (line in Coconut source)
            q = _coconut_match_set_name_q  #622 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #622 (line in Coconut source)
            choice = q if one_line or not _non_empty_set(_force(p)) else p  #624 (line in Coconut source)
            try:  #625 (line in Coconut source)
                _coconut_tre_check_0 = _lay_easily is _coconut_recursive_func_8  #625 (line in Coconut source)
            except _coconut.NameError:  #625 (line in Coconut source)
                _coconut_tre_check_0 = False  #625 (line in Coconut source)
            if _coconut_tre_check_0:  #625 (line in Coconut source)
                (newline, one_line, d, done,) = (newline, one_line, _force(choice), done,)  #625 (line in Coconut source)
                continue  #625 (line in Coconut source)
            else:  #625 (line in Coconut source)
                return _coconut_tail_call_of(_lay_easily)(newline, one_line, _force(choice), done)  #625 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #626 (line in Coconut source)
            if TYPE_CHECKING:  #626 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #626 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #626 (line in Coconut source)
                p = _coconut_sentinel  #626 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Nest):  #626 (line in Coconut source)
                _coconut_match_temp_211 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Nest and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Nest, '_Nest', 2)  #626 (line in Coconut source)
                if _coconut_match_temp_211 is not None:  #626 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_211[1]  #626 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #626 (line in Coconut source)
            if _coconut_case_match_check_0:  #626 (line in Coconut source)
                p = _coconut_match_set_name_p  #626 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #626 (line in Coconut source)
                try:  #627 (line in Coconut source)
                    _coconut_tre_check_0 = _lay_easily is _coconut_recursive_func_8  #627 (line in Coconut source)
                except _coconut.NameError:  #627 (line in Coconut source)
                    _coconut_tre_check_0 = False  #627 (line in Coconut source)
                if _coconut_tre_check_0:  #627 (line in Coconut source)
                    (newline, one_line, d, done,) = (newline, one_line, _force(p), done,)  #627 (line in Coconut source)
                    continue  #627 (line in Coconut source)
                else:  #627 (line in Coconut source)
                    return _coconut_tail_call_of(_lay_easily)(newline, one_line, _force(p), done)  #627 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #628 (line in Coconut source)
            if TYPE_CHECKING:  #628 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #628 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #628 (line in Coconut source)
                p = _coconut_sentinel  #628 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _NilAbove):  #628 (line in Coconut source)
                _coconut_match_temp_212 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _NilAbove and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _NilAbove, '_NilAbove', 1)  #628 (line in Coconut source)
                if _coconut_match_temp_212 is not None:  #628 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_212[0]  #628 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #628 (line in Coconut source)
            if _coconut_case_match_check_0:  #628 (line in Coconut source)
                p = _coconut_match_set_name_p  #628 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #628 (line in Coconut source)
                try:  #629 (line in Coconut source)
                    _coconut_tre_check_0 = _lay_easily is _coconut_recursive_func_8  #629 (line in Coconut source)
                except _coconut.NameError:  #629 (line in Coconut source)
                    _coconut_tre_check_0 = False  #629 (line in Coconut source)
                if _coconut_tre_check_0:  #629 (line in Coconut source)
                    (newline, one_line, d, done,) = (newline, one_line, _force(p), (newline, done),)  #629 (line in Coconut source)
                    continue  #629 (line in Coconut source)
                else:  #629 (line in Coconut source)
                    return _coconut_tail_call_of(_lay_easily)(newline, one_line, _force(p), (newline, done))  #629 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #630 (line in Coconut source)
            if TYPE_CHECKING:  #630 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #630 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #630 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #630 (line in Coconut source)
                s = _coconut_sentinel  #630 (line in Coconut source)
                p = _coconut_sentinel  #630 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _TextBeside):  #630 (line in Coconut source)
                _coconut_match_temp_213 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _TextBeside and _coconut.len(_coconut_case_match_to_0) == 3 else _coconut_match_data_fields(_coconut_case_match_to_0, _TextBeside, '_TextBeside', 3)  #630 (line in Coconut source)
                if _coconut_match_temp_213 is not None:  #630 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_213[0]  #630 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_213[2]  #630 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #630 (line in Coconut source)
            if _coconut_case_match_check_0:  #630 (line in Coconut source)
                s = _coconut_match_set_name_s  #630 (line in Coconut source)
                p = _coconut_match_set_name_p  #630 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #630 (line in Coconut source)
                try:  #631 (line in Coconut source)
                    _coconut_tre_check_0 = _lay_easily is _coconut_recursive_func_8  #631 (line in Coconut source)
                except _coconut.NameError:  #631 (line in Coconut source)
                    _coconut_tre_check_0 = False  #631 (line in Coconut source)
                if _coconut_tre_check_0:  #631 (line in Coconut source)
                    (newline, one_line, d, done,) = (newline, one_line, _force(p), (s, done),)  #631 (line in Coconut source)
                    continue  #631 (line in Coconut source)
                else:  #631 (line in Coconut source)
                    return _coconut_tail_call_of(_lay_easily)(newline, one_line, _force(p), (s, done))  #631 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #632 (line in Coconut source)
            return done  #633 (line in Coconut source)
        return None  #619 (line in Coconut source)

_coconut_recursive_func_8 = _lay_easily  #619 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lay_easily)  #619 (line in Coconut source)


_newline = Chr("\n")  #636 (line in Coconut source)


@_coconut_tco  #639 (line in Coconut source)
def _lay(zigzag: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])], k: int, starting: bool, d: Doc, done: _Pieces) -> _Pieces:  #639 (line in Coconut source)
    """
    Adds the pieces of a document that _best has chosen a layout for to
    done. k is the indentation at the start of a line, and otherwise the
    column. zigzag is when to shift the text to the left, and how far.
    """  #644 (line in Coconut source)
    while True:  #639 (line in Coconut source)
        _coconut_case_match_to_1 = d  #644 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #646 (line in Coconut source)
        if TYPE_CHECKING:  #646 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #646 (line in Coconut source)
            _coconut_match_set_name_k1 = _coconut_sentinel  #646 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #646 (line in Coconut source)
            k1 = _coconut_sentinel  #646 (line in Coconut source)
            p = _coconut_sentinel  #646 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Nest):  #646 (line in Coconut source)
            _coconut_match_temp_214 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Nest and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Nest, '_Nest', 2)  #646 (line in Coconut source)
            if _coconut_match_temp_214 is not None:  #646 (line in Coconut source)
                _coconut_match_set_name_k1 = _coconut_match_temp_214[0]  #646 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_214[1]  #646 (line in Coconut source)
                _coconut_case_match_check_1 = True  #646 (line in Coconut source)
        if _coconut_case_match_check_1:  #646 (line in Coconut source)
            k1 = _coconut_match_set_name_k1  #646 (line in Coconut source)
            p = _coconut_match_set_name_p  #646 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #646 (line in Coconut source)
            try:  #647 (line in Coconut source)
                _coconut_tre_check_0 = _lay is _coconut_recursive_func_9  #647 (line in Coconut source)
            except _coconut.NameError:  #647 (line in Coconut source)
                _coconut_tre_check_0 = False  #647 (line in Coconut source)
            if _coconut_tre_check_0:  #647 (line in Coconut source)
                (zigzag, k, starting, d, done,) = (zigzag, k + k1 if starting else k, starting, _force(p), done,)  #647 (line in Coconut source)
                continue  #647 (line in Coconut source)
            else:  #647 (line in Coconut source)
                return _coconut_tail_call_of(_lay)(zigzag, k + k1 if starting else k, starting, _force(p), done)  #647 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #648 (line in Coconut source)
            if TYPE_CHECKING:  #648 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #648 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #648 (line in Coconut source)
                p = _coconut_sentinel  #648 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _NilAbove):  #648 (line in Coconut source)
                _coconut_match_temp_215 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _NilAbove and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _NilAbove, '_NilAbove', 1)  #648 (line in Coconut source)
                if _coconut_match_temp_215 is not None:  #648 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_215[0]  #648 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #648 (line in Coconut source)
            if _coconut_case_match_check_1:  #648 (line in Coconut source)
                p = _coconut_match_set_name_p  #648 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #648 (line in Coconut source)
                try:  #649 (line in Coconut source)
                    _coconut_tre_check_0 = _lay is _coconut_recursive_func_9  #649 (line in Coconut source)
                except _coconut.NameError:  #649 (line in Coconut source)
                    _coconut_tre_check_0 = False  #649 (line in Coconut source)
                if _coconut_tre_check_0:  #649 (line in Coconut source)
                    (zigzag, k, starting, d, done,) = (zigzag, k, True, _force(p), (_newline, done),)  #649 (line in Coconut source)
                    continue  #649 (line in Coconut source)
                else:  #649 (line in Coconut source)
                    return _coconut_tail_call_of(_lay)(zigzag, k, True, _force(p), (_newline, done))  #649 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #650 (line in Coconut source)
            if TYPE_CHECKING:  #650 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #650 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #650 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #650 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #650 (line in Coconut source)
                s = _coconut_sentinel  #650 (line in Coconut source)
                size = _coconut_sentinel  #650 (line in Coconut source)
                p = _coconut_sentinel  #650 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _TextBeside):  #650 (line in Coconut source)
                _coconut_match_temp_216 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _TextBeside and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _TextBeside, '_TextBeside', 3)  #650 (line in Coconut source)
                if _coconut_match_temp_216 is not None:  #650 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_216[0]  #650 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_216[1]  #650 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_216[2]  #650 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #650 (line in Coconut source)
            if _coconut_case_match_check_1:  #650 (line in Coconut source)
                s = _coconut_match_set_name_s  #650 (line in Coconut source)
                size = _coconut_match_set_name_size  #650 (line in Coconut source)
                p = _coconut_match_set_name_p  #650 (line in Coconut source)
            if _coconut_case_match_check_1 and not (not starting):  #650 (line in Coconut source)
                _coconut_case_match_check_1 = False  #650 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #650 (line in Coconut source)
                if TYPE_CHECKING:  #650 (line in Coconut source)
                    assert not starting  #650 (line in Coconut source)
                try:  #651 (line in Coconut source)
                    _coconut_tre_check_0 = _lay is _coconut_recursive_func_9  #651 (line in Coconut source)
                except _coconut.NameError:  #651 (line in Coconut source)
                    _coconut_tre_check_0 = False  #651 (line in Coconut source)
                if _coconut_tre_check_0:  #651 (line in Coconut source)
                    (zigzag, k, starting, d, done,) = (zigzag, k + size, False, _force(p), (s, done),)  #651 (line in Coconut source)
                    continue  #651 (line in Coconut source)
                else:  #651 (line in Coconut source)
                    return _coconut_tail_call_of(_lay)(zigzag, k + size, False, _force(p), (s, done))  #651 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #652 (line in Coconut source)
            if TYPE_CHECKING:  #652 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #652 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #652 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #652 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #652 (line in Coconut source)
                s = _coconut_sentinel  #652 (line in Coconut source)
                size = _coconut_sentinel  #652 (line in Coconut source)
                p = _coconut_sentinel  #652 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _TextBeside):  #652 (line in Coconut source)
                _coconut_match_temp_217 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _TextBeside and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _TextBeside, '_TextBeside', 3)  #652 (line in Coconut source)
                if _coconut_match_temp_217 is not None:  #652 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_217[0]  #652 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_217[1]  #652 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_217[2]  #652 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #652 (line in Coconut source)
            if _coconut_case_match_check_1:  #652 (line in Coconut source)
                s = _coconut_match_set_name_s  #652 (line in Coconut source)
                size = _coconut_match_set_name_size  #652 (line in Coconut source)
                p = _coconut_match_set_name_p  #652 (line in Coconut source)
            if _coconut_case_match_check_1 and not (zigzag is not None and k >= zigzag[0]):  #652 (line in Coconut source)
                _coconut_case_match_check_1 = False  #652 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #652 (line in Coconut source)
                if TYPE_CHECKING:  #652 (line in Coconut source)
                    assert zigzag is not None and k >= zigzag[0]  #652 (line in Coconut source)
                try:  #653 (line in Coconut source)
                    _coconut_tre_check_0 = _lay is _coconut_recursive_func_9  #653 (line in Coconut source)
                except _coconut.NameError:  #653 (line in Coconut source)
                    _coconut_tre_check_0 = False  #653 (line in Coconut source)
                if _coconut_tre_check_0:  #653 (line in Coconut source)
                    (zigzag, k, starting, d, done,) = (  #653 (line in Coconut source)
                        zigzag, k - zigzag[1] + size, False, _force(p), _zigzag("/", zigzag[1], k - zigzag[1], s, done),)  #654 (line in Coconut source)
                    continue  #653 (line in Coconut source)
                else:  #653 (line in Coconut source)
                    return _coconut_tail_call_of(_lay)(  #653 (line in Coconut source)
                        zigzag, k - zigzag[1] + size, False, _force(p), _zigzag("/", zigzag[1], k - zigzag[1], s, done))  #654 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #656 (line in Coconut source)
            if TYPE_CHECKING:  #656 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #656 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #656 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #656 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #656 (line in Coconut source)
                s = _coconut_sentinel  #656 (line in Coconut source)
                size = _coconut_sentinel  #656 (line in Coconut source)
                p = _coconut_sentinel  #656 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _TextBeside):  #656 (line in Coconut source)
                _coconut_match_temp_218 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _TextBeside and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _TextBeside, '_TextBeside', 3)  #656 (line in Coconut source)
                if _coconut_match_temp_218 is not None:  #656 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_218[0]  #656 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_218[1]  #656 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_218[2]  #656 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #656 (line in Coconut source)
            if _coconut_case_match_check_1:  #656 (line in Coconut source)
                s = _coconut_match_set_name_s  #656 (line in Coconut source)
                size = _coconut_match_set_name_size  #656 (line in Coconut source)
                p = _coconut_match_set_name_p  #656 (line in Coconut source)
            if _coconut_case_match_check_1 and not (zigzag is not None and k < 0):  #656 (line in Coconut source)
                _coconut_case_match_check_1 = False  #656 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #656 (line in Coconut source)
                if TYPE_CHECKING:  #656 (line in Coconut source)
                    assert zigzag is not None and k < 0  #656 (line in Coconut source)
                try:  #657 (line in Coconut source)
                    _coconut_tre_check_0 = _lay is _coconut_recursive_func_9  #657 (line in Coconut source)
                except _coconut.NameError:  #657 (line in Coconut source)
                    _coconut_tre_check_0 = False  #657 (line in Coconut source)
                if _coconut_tre_check_0:  #657 (line in Coconut source)
                    (zigzag, k, starting, d, done,) = (  #657 (line in Coconut source)
                        zigzag, k + zigzag[1] + size, False, _force(p), _zigzag("\\", zigzag[1], k + zigzag[1], s, done),)  #658 (line in Coconut source)
                    continue  #657 (line in Coconut source)
                else:  #657 (line in Coconut source)
                    return _coconut_tail_call_of(_lay)(  #657 (line in Coconut source)
                        zigzag, k + zigzag[1] + size, False, _force(p), _zigzag("\\", zigzag[1], k + zigzag[1], s, done))  #658 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #660 (line in Coconut source)
            if TYPE_CHECKING:  #660 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #660 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #660 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #660 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #660 (line in Coconut source)
                s = _coconut_sentinel  #660 (line in Coconut source)
                size = _coconut_sentinel  #660 (line in Coconut source)
                p = _coconut_sentinel  #660 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _TextBeside):  #660 (line in Coconut source)
                _coconut_match_temp_219 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _TextBeside and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _TextBeside, '_TextBeside', 3)  #660 (line in Coconut source)
                if _coconut_match_temp_219 is not None:  #660 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_219[0]  #660 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_219[1]  #660 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_219[2]  #660 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #660 (line in Coconut source)
            if _coconut_case_match_check_1:  #660 (line in Coconut source)
                s = _coconut_match_set_name_s  #660 (line in Coconut source)
                size = _coconut_match_set_name_size  #660 (line in Coconut source)
                p = _coconut_match_set_name_p  #660 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #660 (line in Coconut source)
                try:  #661 (line in Coconut source)
                    _coconut_tre_check_0 = _lay is _coconut_recursive_func_9  #661 (line in Coconut source)
                except _coconut.NameError:  #661 (line in Coconut source)
                    _coconut_tre_check_0 = False  #661 (line in Coconut source)
                if _coconut_tre_check_0:  #661 (line in Coconut source)
                    (zigzag, k, starting, d, done,) = (zigzag, k + size, False, _force(p), (s, (Str(" " * k), done)),)  #661 (line in Coconut source)
                    continue  #661 (line in Coconut source)
                else:  #661 (line in Coconut source)
                    return _coconut_tail_call_of(_lay)(zigzag, k + size, False, _force(p), (s, (Str(" " * k), done)))  #661 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #662 (line in Coconut source)
            return done  #663 (line in Coconut source)
        return None  #639 (line in Coconut source)

_coconut_recursive_func_9 = _lay  #639 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lay)  #639 (line in Coconut source)


def _zigzag(slash: str, shift: int, k: int, s: TextDetails, done: _Pieces) -> _Pieces:  #666 (line in Coconut source)
    return (s, (Str(" " * k), (_newline, (Str(slash * shift), (_newline, done)))))  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zigzag)  #666 (line in Coconut source)


if TYPE_CHECKING:  #670 (line in Coconut source)
    @_coconut_tco  #670 (line in Coconut source)
    def _pieces(m: Mode, line: int, ribbons: float, d: Doc) -> _Pieces:  #670 (line in Coconut source)
        """The pieces of a document's layout, last to first."""  #670 (line in Coconut source)

        if _coconut.isinstance(m, OneLineMode):  #673 (line in Coconut source)
            return _lay_easily(Chr(" "), True, _reduce(d), None)  #673 (line in Coconut source)
        if _coconut.isinstance(m, LeftMode):  #674 (line in Coconut source)
            return _lay_easily(_newline, False, _reduce(d), None)  #674 (line in Coconut source)
        _coconut_where_ribbon_0 = round(line / ribbons)  #676 (line in Coconut source)
        _coconut_where_zigzag_0 = (line - _coconut_where_ribbon_0, (line - _coconut_where_ribbon_0) // 2) if (isinstance)(m, ZigZagMode) else None  #677 (line in Coconut source)
        _coconut_where_width_0 = line if _coconut_where_zigzag_0 is None else float("inf")  #678 (line in Coconut source)


        return _lay(_coconut_where_zigzag_0, 0, True, _best(_coconut_where_ribbon_0, _coconut_where_width_0, None, _reduce(d)), None)  #675 (line in Coconut source)

else:  #670 (line in Coconut source)
    @_coconut_tco  #670 (line in Coconut source)
    @_coconut_match_params('0 m, line, ribbons, d', {"m": 'Mode', "line": 'int', "ribbons": 'float', "d": 'Doc', "return": '_Pieces'})  #671 (line in Coconut source)
    def _pieces(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #670 (line in Coconut source)
        """The pieces of a document's layout, last to first."""  #670 (line in Coconut source)

        _coconut_match_check_18 = False  # type: _coconut.bool  #670 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #670 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #670 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #670 (line in Coconut source)
        if not _coconut_match_check_18:  #673 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #673 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("d" in _coconut_match_kwargs)):  #673 (line in Coconut source)
                _coconut_match_temp_220 = _coconut_match_args[0]  #673 (line in Coconut source)
                _coconut_match_temp_221 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("d")  #673 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_220, OneLineMode):  #673 (line in Coconut source)
                    _coconut_match_temp_222 = _coconut_match_temp_220 if _coconut_type(_coconut_match_temp_220) is OneLineMode and _coconut.len(_coconut_match_temp_220) == 0 else _coconut_match_data_fields(_coconut_match_temp_220, OneLineMode, 'OneLineMode', 0)  #673 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_221  #673 (line in Coconut source)
                    if _coconut_match_temp_222 is not None:  #673 (line in Coconut source)
                        if not _coconut_match_kwargs:  #673 (line in Coconut source)
                            _coconut_match_check_18 = True  #673 (line in Coconut source)
            if _coconut_match_check_18:  #673 (line in Coconut source)
                d = _coconut_match_set_name_d  #673 (line in Coconut source)

                return _coconut_tail_call_of(_lay_easily)(Chr(" "), True, _reduce(d), None)  #673 (line in Coconut source)

        if not _coconut_match_check_18:  #674 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #674 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("d" in _coconut_match_kwargs)):  #674 (line in Coconut source)
                _coconut_match_temp_223 = _coconut_match_args[0]  #674 (line in Coconut source)
                _coconut_match_temp_224 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("d")  #674 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_223, LeftMode):  #674 (line in Coconut source)
                    _coconut_match_temp_225 = _coconut_match_temp_223 if _coconut_type(_coconut_match_temp_223) is LeftMode and _coconut.len(_coconut_match_temp_223) == 0 else _coconut_match_data_fields(_coconut_match_temp_223, LeftMode, 'LeftMode', 0)  #674 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_224  #674 (line in Coconut source)
                    if _coconut_match_temp_225 is not None:  #674 (line in Coconut source)
                        if not _coconut_match_kwargs:  #674 (line in Coconut source)
                            _coconut_match_check_18 = True  #674 (line in Coconut source)
            if _coconut_match_check_18:  #674 (line in Coconut source)
                d = _coconut_match_set_name_d  #674 (line in Coconut source)

                return _coconut_tail_call_of(_lay_easily)(_newline, False, _reduce(d), None)  #674 (line in Coconut source)

        if not _coconut_match_check_18:  #675 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #675 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ribbons" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("d" in _coconut_match_kwargs)):  #675 (line in Coconut source)
                _coconut_match_temp_226 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #675 (line in Coconut source)
                _coconut_match_temp_227 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #675 (line in Coconut source)
                _coconut_match_temp_228 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ribbons")  #675 (line in Coconut source)
                _coconut_match_temp_229 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("d")  #675 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_226  #675 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_227  #675 (line in Coconut source)
                _coconut_match_set_name_ribbons = _coconut_match_temp_228  #675 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_229  #675 (line in Coconut source)
                if not _coconut_match_kwargs:  #675 (line in Coconut source)
                    _coconut_match_check_18 = True  #675 (line in Coconut source)
            if _coconut_match_check_18:  #675 (line in Coconut source)
                m = _coconut_match_set_name_m  #675 (line in Coconut source)
                line = _coconut_match_set_name_line  #675 (line in Coconut source)
                ribbons = _coconut_match_set_name_ribbons  #675 (line in Coconut source)
                d = _coconut_match_set_name_d  #675 (line in Coconut source)

                _coconut_where_ribbon_0 = round(line / ribbons)  #676 (line in Coconut source)
                _coconut_where_zigzag_0 = (line - _coconut_where_ribbon_0, (line - _coconut_where_ribbon_0) // 2) if (isinstance)(m, ZigZagMode) else None  #677 (line in Coconut source)
                _coconut_where_width_0 = line if _coconut_where_zigzag_0 is None else float("inf")  #678 (line in Coconut source)


                return _coconut_tail_call_of(_lay)(_coconut_where_zigzag_0, 0, True, _best(_coconut_where_ribbon_0, _coconut_where_width_0, None, _reduce(d)), None)  #675 (line in Coconut source)


        if _coconut_match_check_18 is False:  #670 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pieces:', _coconut_match_args, _coconut_match_kwargs)  #670 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #676 (line in Coconut source)

def fullRender(  #681 (line in Coconut source)
    mode: Mode, lineLength: int, ribbonsPerLine: float, txt: _coconut.typing.Callable[[TextDetails, _coconut_typevar_A_0], _coconut_typevar_A_0], end: _coconut_typevar_A_0, d: Doc  #682 (line in Coconut source)
    ) -> _coconut_typevar_A_0:  #683 (line in Coconut source)
    """
    fullRender :: Mode -> Int -> Float -> (TextDetails -> a -> a) -> a -> Doc -> a
    -- a right fold with txt over the pieces of the output, starting from end
    """  #687 (line in Coconut source)
    return reduce(lambda acc, piece: txt(piece, acc), unfold(ident, _pieces(mode, lineLength, ribbonsPerLine, d)), end)  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullRender)  #681 (line in Coconut source)


def renderStyle(style: Style, d: Doc) -> str:  #691 (line in Coconut source)
    """
    renderStyle :: Style -> Doc -> String
    """  #694 (line in Coconut source)
    _coconut_where_pieces_0 = _pieces(style.mode, style.lineLength, style.ribbonsPerLine, d)  #696 (line in Coconut source)


    return "".join((piece[0] for piece in list(unfold(ident, _coconut_where_pieces_0))[::-1]))  #695 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderStyle)  #691 (line in Coconut source)


@_coconut_tco  #699 (line in Coconut source)
def render(d: Doc) -> str:  #699 (line in Coconut source)
    """
    render :: Doc -> String
    -- renderStyle(style, d)
    """  #703 (line in Coconut source)
    return _coconut_tail_call_of(renderStyle)(style, d)  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(render)  #699 (line in Coconut source)


def first(p: Doc, q: Doc) -> Doc:  #707 (line in Coconut source)
    """
    first :: Doc -> Doc -> Doc
    -- p, if it has any layouts, or else q
    """  #711 (line in Coconut source)
    return p if _non_empty_set(_reduce(p)) else q  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(first)  #707 (line in Coconut source)


__all__ = [  #715 (line in Coconut source)
    "Doc",  #716 (line in Coconut source)
    "TextDetails",  #717 (line in Coconut source)
    "Chr",  #718 (line in Coconut source)
    "Str",  #719 (line in Coconut source)
    "PStr",  #720 (line in Coconut source)
    "char",  #721 (line in Coconut source)
    "text",  #722 (line in Coconut source)
    "ptext",  #723 (line in Coconut source)
    "sizedText",  #724 (line in Coconut source)
    "zeroWidthText",  #725 (line in Coconut source)
    "int_",  #726 (line in Coconut source)
    "integer",  #727 (line in Coconut source)
    "float_",  #728 (line in Coconut source)
    "double",  #729 (line in Coconut source)
    "rational",  #730 (line in Coconut source)
    "semi",  #731 (line in Coconut source)
    "comma",  #732 (line in Coconut source)
    "colon",  #733 (line in Coconut source)
    "space",  #734 (line in Coconut source)
    "equals",  #735 (line in Coconut source)
    "lparen",  #736 (line in Coconut source)
    "rparen",  #737 (line in Coconut source)
    "lbrack",  #738 (line in Coconut source)
    "rbrack",  #739 (line in Coconut source)
    "lbrace",  #740 (line in Coconut source)
    "rbrace",  #741 (line in Coconut source)
    "parens",  #742 (line in Coconut source)
    "brackets",  #743 (line in Coconut source)
    "braces",  #744 (line in Coconut source)
    "quotes",  #745 (line in Coconut source)
    "doubleQuotes",  #746 (line in Coconut source)
    "maybeParens",  #747 (line in Coconut source)
    "maybeBrackets",  #748 (line in Coconut source)
    "maybeBraces",  #749 (line in Coconut source)
    "maybeQuotes",  #750 (line in Coconut source)
    "maybeDoubleQuotes",  #751 (line in Coconut source)
    "empty", "_coconut_op_U3c_U3e", "_coconut_op_U3c_U2b_U3e",  #752 (line in Coconut source)
    "hcat",  #755 (line in Coconut source)
    "hsep", "_coconut_op_U24_U24", "_coconut_op_U24_U2b_U24",  #756 (line in Coconut source)
    "vcat",  #759 (line in Coconut source)
    "sep",  #760 (line in Coconut source)
    "cat",  #761 (line in Coconut source)
    "fsep",  #762 (line in Coconut source)
    "fcat",  #763 (line in Coconut source)
    "nest",  #764 (line in Coconut source)
    "hang",  #765 (line in Coconut source)
    "punctuate",  #766 (line in Coconut source)
    "isEmpty",  #767 (line in Coconut source)
    "first",  #768 (line in Coconut source)
    "reduceDoc",  #769 (line in Coconut source)
    "render",  #770 (line in Coconut source)
    "Style",  #771 (line in Coconut source)
    "mode",  #772 (line in Coconut source)
    "lineLength",  #773 (line in Coconut source)
    "ribbonsPerLine",  #774 (line in Coconut source)
    "style",  #775 (line in Coconut source)
    "renderStyle",  #776 (line in Coconut source)
    "Mode",  #777 (line in Coconut source)
    "PageMode",  #778 (line in Coconut source)
    "ZigZagMode",  #779 (line in Coconut source)
    "LeftMode",  #780 (line in Coconut source)
    "OneLineMode",  #781 (line in Coconut source)
    "fullRender"]  #782 (line in Coconut source)
