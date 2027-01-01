#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf195b9a3

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)
from fractions import Fraction as _Fraction  #23 (line in Coconut source)
from functools import cached_property as _cached_property  #24 (line in Coconut source)

from prelude.base.deriving import Bounded  #26 (line in Coconut source)
from prelude.base.deriving import deriving  #26 (line in Coconut source)
from prelude.base.deriving import Enum  #26 (line in Coconut source)
from prelude.base.deriving import Read  #26 (line in Coconut source)
from prelude.base.show import show  #27 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #28 (line in Coconut source)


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
if not TYPE_CHECKING: _coconut_union_TextDetails = _coconut.class_named(_coconut_py_str('TextDetails'))(_coconut_union_TextDetails)  #31 (line in Coconut source)
class Chr(_coconut_union_TextDetails, _coconut.NamedTuple("Chr", [("c", 'str')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('c',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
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
class Str(_coconut_union_TextDetails, _coconut.NamedTuple("Str", [("s", 'str')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('s',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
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
class PStr(_coconut_union_TextDetails, _coconut.NamedTuple("PStr", [("p", 'str')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('p',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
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
    TextDetails: _coconut.typing.TypeAlias = Chr | Str | PStr  #31 (line in Coconut source)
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
        return ((_coconut.isinstance)(other, Doc) and render(self) == render(other))  #68 (line in Coconut source)


    def __ne__(self: Doc, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)
        return not self == other  #71 (line in Coconut source)


    def __hash__(self: Doc) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
        return hash(render(self))  #73 (line in Coconut source)


    #: empty :: Doc
    #: -- the identity of <>, <+>, $$, and $+$, which takes up no space at all

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #41 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Doc = _coconut.class_named(_coconut_py_str('Doc'))(_coconut_union_Doc)  #41 (line in Coconut source)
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

class _NilAbove(_coconut_union_Doc, _coconut.NamedTuple("_NilAbove", [("below", 'T.Any')]), _coconut.union_variant):  # a new line, and then below  #47 (line in Coconut source)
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
class _TextBeside(_coconut_union_Doc, _coconut.NamedTuple("_TextBeside", [("details", 'TextDetails'), ("size", 'int'), ("rest", 'T.Any')]), _coconut.union_variant):  #48 (line in Coconut source)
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
class _Nest(_coconut_union_Doc, _coconut.NamedTuple("_Nest", [("k", 'int'), ("nested", 'T.Any')]), _coconut.union_variant):  #49 (line in Coconut source)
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
class _Union(_coconut_union_Doc, _coconut.NamedTuple("_Union", [("wide", 'T.Any'), ("narrow", 'T.Any')]), _coconut.union_variant):  # the same text, laid out in two ways  #50 (line in Coconut source)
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

class _Beside(_coconut_union_Doc, _coconut.NamedTuple("_Beside", [("left", 'T.Any'), ("spaced", 'bool'), ("right", 'T.Any')]), _coconut.union_variant):  #52 (line in Coconut source)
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
class _Above(_coconut_union_Doc, _coconut.NamedTuple("_Above", [("upper", 'T.Any'), ("no_overlap", 'bool'), ("lower", 'T.Any')]), _coconut.union_variant):  #53 (line in Coconut source)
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
    Doc: _coconut.typing.TypeAlias = _Empty | _NilAbove | _TextBeside | _Nest | _Union | _NoDoc | _Beside | _Above  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _coconut_union_Doc.__union_variants__ = (_Empty, _NilAbove, _TextBeside, _Nest, _Union, _NoDoc, _Beside, _Above)  #41 (line in Coconut source)
    _coconut_union_Doc.__union__ = _coconut_union_Doc  #41 (line in Coconut source)
    Doc = _coconut_union_Doc  #41 (line in Coconut source)

empty: Doc = _Empty()  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


# Haskell's version relies on laziness to lay out only as much of each
#  alternative as it needs to, so the fields of a reduced document (one
#  without _Beside or _Above, which is what everything below works on) are
#  _Laters. _force gets the document that one stands for.


class _Later():  #87 (line in Coconut source)
    """A document that isn't computed until it's needed, and then only once."""  #88 (line in Coconut source)

    def __init__(self, thunk: _coconut.typing.Callable[[], T.Any]) -> None:  #90 (line in Coconut source)
        self.thunk = thunk  # NOQA (initialization)  #91 (line in Coconut source)


    @_cached_property  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    @_coconut_lazy_annotated_method  #94 (line in Coconut source)
    def value(self) -> T.Any:  #94 (line in Coconut source)
        return _coconut_tail_call_of(self.thunk)()  #94 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def _force(d: T.Any) -> Doc:  #97 (line in Coconut source)
    while True:  #97 (line in Coconut source)
        if (_coconut.isinstance)(d, _Later):  #97 (line in Coconut source)
            try:  #97 (line in Coconut source)
                _coconut_tre_check_0 = _force is _coconut_recursive_func_0  #97 (line in Coconut source)
            except _coconut.NameError:  #97 (line in Coconut source)
                _coconut_tre_check_0 = False  #97 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #97 (line in Coconut source)
                (d,) = (d.value,)  #97 (line in Coconut source)
                continue  #97 (line in Coconut source)
            else:  #97 (line in Coconut source)
                return _coconut_tail_call_of(_force)(d.value)  #97 (line in Coconut source)
        return d  #97 (line in Coconut source)
        return None  #97 (line in Coconut source)





_coconut_recursive_func_0 = _force  #97 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_force)  #97 (line in Coconut source)


# Building documents:
def isEmpty(d: Doc) -> bool:  #103 (line in Coconut source)
    """
    isEmpty :: Doc -> Bool
    """  #106 (line in Coconut source)
    return (_coconut.isinstance)(d, _Empty)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #103 (line in Coconut source)


def sizedText(size: int, s: str) -> Doc:  #110 (line in Coconut source)
    """
    sizedText :: Int -> String -> Doc
    -- text that counts as size characters wide
    """  #114 (line in Coconut source)
    return _TextBeside(Str(s), size, empty)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizedText)  #110 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def text(s: str) -> Doc:  #118 (line in Coconut source)
    """
    text :: String -> Doc
    -- s should be on one line
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(sizedText)(len(s), s)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #118 (line in Coconut source)


def ptext(s: str) -> Doc:  #126 (line in Coconut source)
    """
    ptext :: String -> Doc
    """  #129 (line in Coconut source)
    return _TextBeside(PStr(s), len(s), empty)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ptext)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def zeroWidthText(s: str) -> Doc:  #133 (line in Coconut source)
    """
    zeroWidthText :: String -> Doc
    -- text that doesn't count towards the width, like an HTML tag
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(sizedText)(0, s)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zeroWidthText)  #133 (line in Coconut source)


def char(c: str) -> Doc:  #141 (line in Coconut source)
    """
    char :: Char -> Doc
    """  #144 (line in Coconut source)
    return _TextBeside(Chr(c), 1, empty)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #141 (line in Coconut source)


semi: Doc = char(";")  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)
comma: Doc = char(",")  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)
colon: Doc = char(":")  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)
space: Doc = char(" ")  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)
equals: Doc = char("=")  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)
lparen: Doc = char("(")  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)
rparen: Doc = char(")")  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)
lbrack: Doc = char("[")  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)
rbrack: Doc = char("]")  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)
lbrace: Doc = char("{")  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)
rbrace: Doc = char("}")  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def integer(n: int) -> Doc:  #161 (line in Coconut source)
    """
    integer :: Integer -> Doc
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(text)(str(n))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integer)  #161 (line in Coconut source)


int_ = integer  #168 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def double(x: float) -> Doc:  #171 (line in Coconut source)
    """
    double :: Double -> Doc
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(text)(show(float(x)))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(double)  #171 (line in Coconut source)


float_ = double  #178 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def rational(r: _Fraction) -> Doc:  #181 (line in Coconut source)
    """
    rational :: Rational -> Doc
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(text)(show(r))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rational)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def parens(d: Doc) -> Doc:  #188 (line in Coconut source)
    """
    parens :: Doc -> Doc
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)(lparen, d), rparen)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens)  #188 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def brackets(d: Doc) -> Doc:  #195 (line in Coconut source)
    """
    brackets :: Doc -> Doc
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)(lbrack, d), rbrack)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brackets)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def braces(d: Doc) -> Doc:  #202 (line in Coconut source)
    """
    braces :: Doc -> Doc
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)(lbrace, d), rbrace)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(braces)  #202 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def quotes(d: Doc) -> Doc:  #209 (line in Coconut source)
    """
    quotes :: Doc -> Doc
    -- in single quotes
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)(char("'"), d), char("'"))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quotes)  #209 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def doubleQuotes(d: Doc) -> Doc:  #217 (line in Coconut source)
    """
    doubleQuotes :: Doc -> Doc
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)(char('"'), d), char('"'))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubleQuotes)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _maybe_wrap(wrap: _coconut.typing.Callable[[Doc], Doc], cond: bool, d: Doc) -> Doc:  #224 (line in Coconut source)
    if cond:  #225 (line in Coconut source)
        return _coconut_tail_call_of(wrap)(d)  #225 (line in Coconut source)
    return d  #225 (line in Coconut source)


#: maybeParens :: Bool -> Doc -> Doc
#: -- parens, if the condition is true
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_wrap)  #224 (line in Coconut source)


maybeParens: _coconut.typing.Callable[[bool, Doc], Doc] = _coconut_partial(_maybe_wrap, parens)  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #230 (line in Coconut source)
maybeBrackets: _coconut.typing.Callable[[bool, Doc], Doc] = _coconut_partial(_maybe_wrap, brackets)  #231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #231 (line in Coconut source)
maybeBraces: _coconut.typing.Callable[[bool, Doc], Doc] = _coconut_partial(_maybe_wrap, braces)  #232 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)
maybeQuotes: _coconut.typing.Callable[[bool, Doc], Doc] = _coconut_partial(_maybe_wrap, quotes)  #233 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #233 (line in Coconut source)
maybeDoubleQuotes: _coconut.typing.Callable[[bool, Doc], Doc] = _coconut_partial(_maybe_wrap, doubleQuotes)  #234 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #234 (line in Coconut source)


# Combining documents:


def _beside_(p: Doc, spaced: bool, q: Doc) -> Doc:  #240 (line in Coconut source)
    return p if isEmpty(q) else q if isEmpty(p) else _Beside(p, spaced, q)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beside_)  #240 (line in Coconut source)


def _above_(p: Doc, no_overlap: bool, q: Doc) -> Doc:  #244 (line in Coconut source)
    return p if isEmpty(q) else q if isEmpty(p) else _Above(p, no_overlap, q)  #245 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_above_)  #244 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(p: Doc, q: Doc) -> Doc:  #253 (line in Coconut source)
    """
    (<+>) :: Doc -> Doc -> Doc
    -- side by side, with a space between them if neither is empty
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(_beside_)(p, True, q)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U3e)  #253 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _coconut_op_U24_U24(p: Doc, q: Doc) -> Doc:  #261 (line in Coconut source)
    """
    ($$) :: Doc -> Doc -> Doc
    -- p above q, except that q goes on p's last line if it's indented past the
    --  end of it: text("hi") $$ nest(5, text("there")) is "hi   there"
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(_above_)(p, False, q)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U24)  #261 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def _coconut_op_U24_U2b_U24(p: Doc, q: Doc) -> Doc:  #270 (line in Coconut source)
    """
    ($+$) :: Doc -> Doc -> Doc
    -- p above q, which always starts on a new line
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(_above_)(p, True, q)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U2b_U24)  #270 (line in Coconut source)


def _fold(join: _coconut.typing.Callable[[Doc, bool, Doc], Doc], flag: bool, ds: _coconut.typing.Iterable[Doc]) -> Doc:  #278 (line in Coconut source)
    return reduce(lambda acc, d: join(d, flag, acc), reversed(list(ds)), empty)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold)  #278 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def hcat(ds: _coconut.typing.Iterable[Doc]) -> Doc:  #282 (line in Coconut source)
    """
    hcat :: [Doc] -> Doc
    -- a list version of <>
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(_fold)(_beside_, False, ds)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcat)  #282 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def hsep(ds: _coconut.typing.Iterable[Doc]) -> Doc:  #290 (line in Coconut source)
    """
    hsep :: [Doc] -> Doc
    -- a list version of <+>
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(_fold)(_beside_, True, ds)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsep)  #290 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def vcat(ds: _coconut.typing.Iterable[Doc]) -> Doc:  #298 (line in Coconut source)
    """
    vcat :: [Doc] -> Doc
    -- a list version of $$
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(_fold)(_above_, False, ds)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcat)  #298 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def nest(k: int, d: Doc) -> Doc:  #306 (line in Coconut source)
    """
    nest :: Int -> Doc -> Doc
    -- indents d by k more spaces (which can be negative)
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(_mk_nest)(k, _reduce(d))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nest)  #306 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def hang(d1: Doc, n: int, d2: Doc) -> Doc:  #314 (line in Coconut source)
    """
    hang :: Doc -> Int -> Doc -> Doc
    -- d1, and d2 beside it or, if that doesn't fit, below it, indented by n
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(sep)([d1, nest(n, d2)])  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hang)  #314 (line in Coconut source)


def punctuate(p: Doc, ds: _coconut.typing.Iterable[Doc]) -> T.List[Doc]:  #322 (line in Coconut source)
    """
    punctuate :: Doc -> [Doc] -> [Doc]
    -- adds p after every document except for the last one
    """  #326 (line in Coconut source)
    _coconut_where_docs_0 = list(ds)  #328 (line in Coconut source)


    return [(_coconut_op_U3c_U3e)(d, p) for d in _coconut_where_docs_0[:-1]] + _coconut_where_docs_0[-1:]  #327 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(punctuate)  #322 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def sep(ds: _coconut.typing.Iterable[Doc]) -> Doc:  #331 (line in Coconut source)
    """
    sep :: [Doc] -> Doc
    -- hsep if it fits, or else vcat
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(_sep_x)(True, tuple(ds))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sep)  #331 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def cat(ds: _coconut.typing.Iterable[Doc]) -> Doc:  #339 (line in Coconut source)
    """
    cat :: [Doc] -> Doc
    -- hcat if it fits, or else vcat
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(_sep_x)(False, tuple(ds))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cat)  #339 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def fsep(ds: _coconut.typing.Iterable[Doc]) -> Doc:  #347 (line in Coconut source)
    """
    fsep :: [Doc] -> Doc
    -- as many documents as fit on each line, like words in a paragraph
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(_fill)(True, tuple(ds))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fsep)  #347 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def fcat(ds: _coconut.typing.Iterable[Doc]) -> Doc:  #355 (line in Coconut source)
    """
    fcat :: [Doc] -> Doc
    -- fsep, without the spaces
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(_fill)(False, tuple(ds))  #360 (line in Coconut source)


# Reducing documents, so that they start with either _Empty, _NoDoc, or the
#  first line's text (perhaps inside a _Nest or a _Union). These follow the
#  Haskell source, where the invariants that they rely on are written down.
#  An argument that's annotated as a Doc has been forced.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fcat)  #355 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def _reduce(d: T.Any) -> Doc:  #369 (line in Coconut source)
    """reduceDoc: gets rid of the _Beside or _Above at the start of a document."""  #370 (line in Coconut source)
    return _coconut_tail_call_of(_reduced)(_force(d))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reduce)  #369 (line in Coconut source)


if TYPE_CHECKING:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def _reduced(d: Doc) -> Doc:  #374 (line in Coconut source)

        if _coconut.isinstance(d, _Beside):  #376 (line in Coconut source)
            _coconut_case_p_0 = d.left  #376 (line in Coconut source)
            _coconut_case_g_0 = d.spaced  #376 (line in Coconut source)
            _coconut_case_q_0 = d.right  #376 (line in Coconut source)
            return _beside(_coconut_case_p_0, _coconut_case_g_0, _Later(_coconut_implicit_lambda(lambda _=None: _reduce(_coconut_case_q_0))))  #376 (line in Coconut source)
        if _coconut.isinstance(d, _Above):  #377 (line in Coconut source)
            _coconut_case_p_1 = d.upper  #377 (line in Coconut source)
            _coconut_case_g_1 = d.no_overlap  #377 (line in Coconut source)
            _coconut_case_q_1 = d.lower  #377 (line in Coconut source)
            return _above(_coconut_case_p_1, _coconut_case_g_1, _Later(_coconut_implicit_lambda(lambda _=None: _reduce(_coconut_case_q_1))))  #377 (line in Coconut source)
        return d  #378 (line in Coconut source)


else:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    @_coconut_match_params('0 d', {"d": 'Doc', "return": 'Doc'})  #374 (line in Coconut source)
    def _reduced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #374 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #374 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
        if not _coconut_match_check_0:  #376 (line in Coconut source)
            if _coconut_match_args_len == 1:  #376 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #376 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Beside):  #376 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Beside and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, _Beside, '_Beside', 3)  #376 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #376 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_1[0]  #376 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_1[1]  #376 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_1[2]  #376 (line in Coconut source)
                        if not _coconut_match_kwargs:  #376 (line in Coconut source)
                            _coconut_match_check_0 = True  #376 (line in Coconut source)
            if _coconut_match_check_0:  #376 (line in Coconut source)
                p = _coconut_match_set_name_p  #376 (line in Coconut source)
                g = _coconut_match_set_name_g  #376 (line in Coconut source)
                q = _coconut_match_set_name_q  #376 (line in Coconut source)

                return _coconut_tail_call_of(_beside)(p, g, _Later(_coconut_implicit_lambda(lambda _=None: _reduce(q))))  #376 (line in Coconut source)

        if not _coconut_match_check_0:  #377 (line in Coconut source)
            if _coconut_match_args_len == 1:  #377 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #377 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _Above):  #377 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Above and _coconut.len(_coconut_match_temp_2) == 3 else _coconut_match_data_fields(_coconut_match_temp_2, _Above, '_Above', 3)  #377 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #377 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_3[0]  #377 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_3[1]  #377 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_3[2]  #377 (line in Coconut source)
                        if not _coconut_match_kwargs:  #377 (line in Coconut source)
                            _coconut_match_check_0 = True  #377 (line in Coconut source)
            if _coconut_match_check_0:  #377 (line in Coconut source)
                p = _coconut_match_set_name_p  #377 (line in Coconut source)
                g = _coconut_match_set_name_g  #377 (line in Coconut source)
                q = _coconut_match_set_name_q  #377 (line in Coconut source)

                return _coconut_tail_call_of(_above)(p, g, _Later(_coconut_implicit_lambda(lambda _=None: _reduce(q))))  #377 (line in Coconut source)

        if not _coconut_match_check_0:  #378 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)):  #378 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #378 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_4  #378 (line in Coconut source)
                if not _coconut_match_kwargs:  #378 (line in Coconut source)
                    _coconut_match_check_0 = True  #378 (line in Coconut source)
            if _coconut_match_check_0:  #378 (line in Coconut source)
                d = _coconut_match_set_name_d  #378 (line in Coconut source)

                return d  #378 (line in Coconut source)



        if _coconut_match_check_0 is False:  #374 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reduced', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)




reduceDoc = _reduce  #381 (line in Coconut source)


if TYPE_CHECKING:  #384 (line in Coconut source)
    @_coconut_tco  #384 (line in Coconut source)
    def _mk_nest(k: int, d: Doc) -> Doc:  #384 (line in Coconut source)

        if _coconut.isinstance(d, _Nest):  #386 (line in Coconut source)
            k1 = d.k  #386 (line in Coconut source)
            p = d.nested  #386 (line in Coconut source)
            return _mk_nest(k + k1, _force(p))  #386 (line in Coconut source)
        if (_coconut.isinstance)(d, (_NoDoc, _Empty)):  #387 (line in Coconut source)
            return d  #387 (line in Coconut source)
        if k == 0:  #388 (line in Coconut source)
            return d  #388 (line in Coconut source)
        return _Nest(k, d)  #389 (line in Coconut source)


else:  #384 (line in Coconut source)
    @_coconut_tco  #384 (line in Coconut source)
    @_coconut_match_params('0 k, d', {"k": 'int', "d": 'Doc', "return": 'Doc'})  #384 (line in Coconut source)
    def _mk_nest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #384 (line in Coconut source)

        while True:  #384 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #384 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #384 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #384 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #384 (line in Coconut source)
            if not _coconut_match_check_1:  #386 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("k" not in _coconut_match_kwargs):  #386 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_args[0]  #386 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #386 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, _Nest):  #386 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Nest and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, _Nest, '_Nest', 2)  #386 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #386 (line in Coconut source)
                            _coconut_match_set_name_k1 = _coconut_match_temp_6[0]  #386 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_6[1]  #386 (line in Coconut source)
                            if not _coconut_match_kwargs:  #386 (line in Coconut source)
                                _coconut_match_check_1 = True  #386 (line in Coconut source)
                if _coconut_match_check_1:  #386 (line in Coconut source)
                    k = _coconut_match_set_name_k  #386 (line in Coconut source)
                    k1 = _coconut_match_set_name_k1  #386 (line in Coconut source)
                    p = _coconut_match_set_name_p  #386 (line in Coconut source)

                    try:  #386 (line in Coconut source)
                        _coconut_tre_check_0 = _mk_nest is _coconut_recursive_func_1  #386 (line in Coconut source)
                    except _coconut.NameError:  #386 (line in Coconut source)
                        _coconut_tre_check_0 = False  #386 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #386 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (k + k1, _force(p),), {}  #386 (line in Coconut source)
                        continue  #386 (line in Coconut source)
                    else:  #386 (line in Coconut source)
                        return _coconut_tail_call_of(_mk_nest)(k + k1, _force(p))  #386 (line in Coconut source)


            if not _coconut_match_check_1:  #387 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #387 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #387 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_7  #387 (line in Coconut source)
                    if not _coconut_match_kwargs:  #387 (line in Coconut source)
                        _coconut_match_check_1 = True  #387 (line in Coconut source)
                if _coconut_match_check_1:  #387 (line in Coconut source)
                    d = _coconut_match_set_name_d  #387 (line in Coconut source)
                    if (_coconut.isinstance)(d, (_NoDoc, _Empty)):  #387 (line in Coconut source)

                        return d  #387 (line in Coconut source)
                    else:  #387 (line in Coconut source)
                        _coconut_match_check_1 = False  #387 (line in Coconut source)

            if not _coconut_match_check_1:  #388 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #388 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #388 (line in Coconut source)
                    if _coconut_match_args[0] == 0:  #388 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #388 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_8  #388 (line in Coconut source)
                        if not _coconut_match_kwargs:  #388 (line in Coconut source)
                            _coconut_match_check_1 = True  #388 (line in Coconut source)
                if _coconut_match_check_1:  #388 (line in Coconut source)
                    d = _coconut_match_set_name_d  #388 (line in Coconut source)

                    return d  #388 (line in Coconut source)

            if not _coconut_match_check_1:  #389 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #389 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #389 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #389 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #389 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_9  #389 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_10  #389 (line in Coconut source)
                    if not _coconut_match_kwargs:  #389 (line in Coconut source)
                        _coconut_match_check_1 = True  #389 (line in Coconut source)
                if _coconut_match_check_1:  #389 (line in Coconut source)
                    k = _coconut_match_set_name_k  #389 (line in Coconut source)
                    d = _coconut_match_set_name_d  #389 (line in Coconut source)

                    return _Nest(k, d)  #389 (line in Coconut source)



            if _coconut_match_check_1 is False:  #384 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _mk_nest', _coconut_match_args, _coconut_match_kwargs)  #384 (line in Coconut source)
            return None  #384 (line in Coconut source)

    _coconut_recursive_func_1 = _mk_nest  #384 (line in Coconut source)



def _mk_union(p: Doc, q: T.Any) -> Doc:  #392 (line in Coconut source)
    return p if isEmpty(p) else _Union(p, q)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mk_union)  #392 (line in Coconut source)


if TYPE_CHECKING:  #396 (line in Coconut source)
    @_coconut_tco  #396 (line in Coconut source)
    def _above(p: Doc, g: bool, q: T.Any) -> Doc:  #396 (line in Coconut source)
        """p above q (which is reduced, but maybe not forced)."""  #396 (line in Coconut source)

        if _coconut.isinstance(p, _Above):  #399 (line in Coconut source)
            _coconut_case_p_2 = p.upper  #399 (line in Coconut source)
            g1 = p.no_overlap  #399 (line in Coconut source)
            q1 = p.lower  #399 (line in Coconut source)
            g2 = g  #399 (line in Coconut source)
            q2 = q  #399 (line in Coconut source)
            return _above(_coconut_case_p_2, g1, _Later(_coconut_implicit_lambda(lambda _=None: _above(q1, g2, q2))))  #399 (line in Coconut source)
        return _above_nest(_reduce(p), g, 0, q)  #400 (line in Coconut source)


else:  #396 (line in Coconut source)
    @_coconut_tco  #396 (line in Coconut source)
    @_coconut_match_params('0 p, g, q', {"p": 'Doc', "g": 'bool', "q": 'T.Any', "return": 'Doc'})  #396 (line in Coconut source)
    def _above(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #396 (line in Coconut source)
        """p above q (which is reduced, but maybe not forced)."""  #396 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #396 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #396 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #396 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #396 (line in Coconut source)
        if not _coconut_match_check_2:  #399 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #399 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q2" in _coconut_match_kwargs)):  #399 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #399 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g2")  #399 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q2")  #399 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, _Above):  #399 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Above and _coconut.len(_coconut_match_temp_11) == 3 else _coconut_match_data_fields(_coconut_match_temp_11, _Above, '_Above', 3)  #399 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_match_temp_12  #399 (line in Coconut source)
                    _coconut_match_set_name_q2 = _coconut_match_temp_13  #399 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #399 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_14[0]  #399 (line in Coconut source)
                        _coconut_match_set_name_g1 = _coconut_match_temp_14[1]  #399 (line in Coconut source)
                        _coconut_match_set_name_q1 = _coconut_match_temp_14[2]  #399 (line in Coconut source)
                        if not _coconut_match_kwargs:  #399 (line in Coconut source)
                            _coconut_match_check_2 = True  #399 (line in Coconut source)
            if _coconut_match_check_2:  #399 (line in Coconut source)
                p = _coconut_match_set_name_p  #399 (line in Coconut source)
                g1 = _coconut_match_set_name_g1  #399 (line in Coconut source)
                q1 = _coconut_match_set_name_q1  #399 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #399 (line in Coconut source)
                q2 = _coconut_match_set_name_q2  #399 (line in Coconut source)

                return _coconut_tail_call_of(_above)(p, g1, _Later(_coconut_implicit_lambda(lambda _=None: _above(q1, g2, q2))))  #399 (line in Coconut source)

        if not _coconut_match_check_2:  #400 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #400 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #400 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #400 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #400 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #400 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_15  #400 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_16  #400 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_17  #400 (line in Coconut source)
                if not _coconut_match_kwargs:  #400 (line in Coconut source)
                    _coconut_match_check_2 = True  #400 (line in Coconut source)
            if _coconut_match_check_2:  #400 (line in Coconut source)
                p = _coconut_match_set_name_p  #400 (line in Coconut source)
                g = _coconut_match_set_name_g  #400 (line in Coconut source)
                q = _coconut_match_set_name_q  #400 (line in Coconut source)

                return _coconut_tail_call_of(_above_nest)(_reduce(p), g, 0, q)  #400 (line in Coconut source)



        if _coconut_match_check_2 is False:  #396 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _above', _coconut_match_args, _coconut_match_kwargs)  #396 (line in Coconut source)




if TYPE_CHECKING:  #403 (line in Coconut source)
    @_coconut_tco  #403 (line in Coconut source)
    def _above_nest(p: Doc, g: bool, k: int, q: T.Any) -> Doc:  #403 (line in Coconut source)
        """p above nest(k, q)."""  #403 (line in Coconut source)

        if _coconut.isinstance(p, _NoDoc):  #406 (line in Coconut source)
            _coconut_case_p_3 = p  #406 (line in Coconut source)
            return _coconut_case_p_3  #406 (line in Coconut source)
        if _coconut.isinstance(p, _Union):  #407 (line in Coconut source)
            p1 = p.wide  #407 (line in Coconut source)
            p2 = p.narrow  #407 (line in Coconut source)
            return _Union(  #407 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(p1), g, k, q))),  #408 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(p2), g, k, q))))  #409 (line in Coconut source)
        if _coconut.isinstance(p, _Empty):  #411 (line in Coconut source)
            return _mk_nest(k, _force(q))  #411 (line in Coconut source)
        if _coconut.isinstance(p, _Nest):  #412 (line in Coconut source)
            k1 = p.k  #412 (line in Coconut source)
            _coconut_case_p_4 = p.nested  #412 (line in Coconut source)
            return _Nest(  #412 (line in Coconut source)
                k1, _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(_coconut_case_p_4), g, k - k1, q))))  #413 (line in Coconut source)
        if _coconut.isinstance(p, _NilAbove):  #415 (line in Coconut source)
            _coconut_case_p_5 = p.below  #415 (line in Coconut source)
            return _NilAbove(_Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(_coconut_case_p_5), g, k, q))))  #415 (line in Coconut source)
        if _coconut.isinstance(p, _TextBeside):  #416 (line in Coconut source)
            s = p.details  #416 (line in Coconut source)
            size = p.size  #416 (line in Coconut source)
            _coconut_case_p_6 = p.rest  #416 (line in Coconut source)
            return _TextBeside(  #416 (line in Coconut source)
                s, size, _Later(_coconut_implicit_lambda(lambda _=None: _above_rest(_force(_coconut_case_p_6), g, k - size, q))))  #417 (line in Coconut source)
        if _coconut.bool():  #419 (line in Coconut source)
            _coconut_case_p_7 = _coconut_sentinel  #419 (line in Coconut source)
            return _above_nest(_reduce(_coconut_case_p_7), g, k, q)  #419 (line in Coconut source)


        raise _coconut.NotImplementedError  #403 (line in Coconut source)
else:  #403 (line in Coconut source)
    @_coconut_tco  #403 (line in Coconut source)
    @_coconut_match_params('0 p, g, k, q', {"p": 'Doc', "g": 'bool', "k": 'int', "q": 'T.Any', "return": 'Doc'})  #403 (line in Coconut source)
    def _above_nest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #403 (line in Coconut source)
        """p above nest(k, q)."""  #403 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #403 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #403 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #403 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #403 (line in Coconut source)
        if not _coconut_match_check_3:  #406 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("p" not in _coconut_match_kwargs):  #406 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], _NoDoc):  #406 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[0]  #406 (line in Coconut source)
                    if not _coconut_match_kwargs:  #406 (line in Coconut source)
                        _coconut_match_check_3 = True  #406 (line in Coconut source)
            if _coconut_match_check_3:  #406 (line in Coconut source)
                p = _coconut_match_set_name_p  #406 (line in Coconut source)

                return p  #406 (line in Coconut source)

        if not _coconut_match_check_3:  #407 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #407 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #407 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #407 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #407 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #407 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #407 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, _Union):  #407 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Union and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, _Union, '_Union', 2)  #407 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_19  #407 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_20  #407 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_21  #407 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #407 (line in Coconut source)
                        _coconut_match_set_name_p1 = _coconut_match_temp_22[0]  #407 (line in Coconut source)
                        _coconut_match_set_name_p2 = _coconut_match_temp_22[1]  #407 (line in Coconut source)
                        if not _coconut_match_kwargs:  #407 (line in Coconut source)
                            _coconut_match_check_3 = True  #407 (line in Coconut source)
            if _coconut_match_check_3:  #407 (line in Coconut source)
                p1 = _coconut_match_set_name_p1  #407 (line in Coconut source)
                p2 = _coconut_match_set_name_p2  #407 (line in Coconut source)
                g = _coconut_match_set_name_g  #407 (line in Coconut source)
                k = _coconut_match_set_name_k  #407 (line in Coconut source)
                q = _coconut_match_set_name_q  #407 (line in Coconut source)

                return _Union(  #407 (line in Coconut source)
                    _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(p1), g, k, q))),  #408 (line in Coconut source)
                    _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(p2), g, k, q))))  #409 (line in Coconut source)

        if not _coconut_match_check_3:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #411 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #411 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #411 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #411 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #411 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, _Empty):  #411 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Empty and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, _Empty, '_Empty', 0)  #411 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_24  #411 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_25  #411 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #411 (line in Coconut source)
                        if not _coconut_match_kwargs:  #411 (line in Coconut source)
                            _coconut_match_check_3 = True  #411 (line in Coconut source)
            if _coconut_match_check_3:  #411 (line in Coconut source)
                k = _coconut_match_set_name_k  #411 (line in Coconut source)
                q = _coconut_match_set_name_q  #411 (line in Coconut source)

                return _coconut_tail_call_of(_mk_nest)(k, _force(q))  #411 (line in Coconut source)

        if not _coconut_match_check_3:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #412 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #412 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #412 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #412 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #412 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #412 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, _Nest):  #412 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is _Nest and _coconut.len(_coconut_match_temp_27) == 2 else _coconut_match_data_fields(_coconut_match_temp_27, _Nest, '_Nest', 2)  #412 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_28  #412 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_29  #412 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_30  #412 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #412 (line in Coconut source)
                        _coconut_match_set_name_k1 = _coconut_match_temp_31[0]  #412 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_31[1]  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_3 = True  #412 (line in Coconut source)
            if _coconut_match_check_3:  #412 (line in Coconut source)
                k1 = _coconut_match_set_name_k1  #412 (line in Coconut source)
                p = _coconut_match_set_name_p  #412 (line in Coconut source)
                g = _coconut_match_set_name_g  #412 (line in Coconut source)
                k = _coconut_match_set_name_k  #412 (line in Coconut source)
                q = _coconut_match_set_name_q  #412 (line in Coconut source)

                return _Nest(  #412 (line in Coconut source)
                    k1, _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(p), g, k - k1, q))))  #413 (line in Coconut source)

        if not _coconut_match_check_3:  #415 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #415 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #415 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #415 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #415 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #415 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #415 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, _NilAbove):  #415 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _NilAbove and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, _NilAbove, '_NilAbove', 1)  #415 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_33  #415 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_34  #415 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_35  #415 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #415 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_36[0]  #415 (line in Coconut source)
                        if not _coconut_match_kwargs:  #415 (line in Coconut source)
                            _coconut_match_check_3 = True  #415 (line in Coconut source)
            if _coconut_match_check_3:  #415 (line in Coconut source)
                p = _coconut_match_set_name_p  #415 (line in Coconut source)
                g = _coconut_match_set_name_g  #415 (line in Coconut source)
                k = _coconut_match_set_name_k  #415 (line in Coconut source)
                q = _coconut_match_set_name_q  #415 (line in Coconut source)

                return _NilAbove(_Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(p), g, k, q))))  #415 (line in Coconut source)

        if not _coconut_match_check_3:  #416 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #416 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #416 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #416 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #416 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #416 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #416 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, _TextBeside):  #416 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is _TextBeside and _coconut.len(_coconut_match_temp_37) == 3 else _coconut_match_data_fields(_coconut_match_temp_37, _TextBeside, '_TextBeside', 3)  #416 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_38  #416 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_39  #416 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_40  #416 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #416 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_41[0]  #416 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_41[1]  #416 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_41[2]  #416 (line in Coconut source)
                        if not _coconut_match_kwargs:  #416 (line in Coconut source)
                            _coconut_match_check_3 = True  #416 (line in Coconut source)
            if _coconut_match_check_3:  #416 (line in Coconut source)
                s = _coconut_match_set_name_s  #416 (line in Coconut source)
                size = _coconut_match_set_name_size  #416 (line in Coconut source)
                p = _coconut_match_set_name_p  #416 (line in Coconut source)
                g = _coconut_match_set_name_g  #416 (line in Coconut source)
                k = _coconut_match_set_name_k  #416 (line in Coconut source)
                q = _coconut_match_set_name_q  #416 (line in Coconut source)

                return _TextBeside(  #416 (line in Coconut source)
                    s, size, _Later(_coconut_implicit_lambda(lambda _=None: _above_rest(_force(p), g, k - size, q))))  #417 (line in Coconut source)

        if not _coconut_match_check_3:  #419 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #419 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #419 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #419 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #419 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #419 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #419 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_42, (_Beside, _Above)):  #419 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_42  #419 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_43  #419 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_44  #419 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_45  #419 (line in Coconut source)
                    if not _coconut_match_kwargs:  #419 (line in Coconut source)
                        _coconut_match_check_3 = True  #419 (line in Coconut source)
            if _coconut_match_check_3:  #419 (line in Coconut source)
                p = _coconut_match_set_name_p  #419 (line in Coconut source)
                g = _coconut_match_set_name_g  #419 (line in Coconut source)
                k = _coconut_match_set_name_k  #419 (line in Coconut source)
                q = _coconut_match_set_name_q  #419 (line in Coconut source)

                return _coconut_tail_call_of(_above_nest)(_reduce(p), g, k, q)  #419 (line in Coconut source)



        if _coconut_match_check_3 is False:  #403 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _above_nest', _coconut_match_args, _coconut_match_kwargs)  #403 (line in Coconut source)




if TYPE_CHECKING:  #422 (line in Coconut source)
    @_coconut_tco  #422 (line in Coconut source)
    def _above_rest(p: Doc, g: bool, k: int, q: T.Any) -> Doc:  #422 (line in Coconut source)

        if _coconut.isinstance(p, _Empty):  #424 (line in Coconut source)
            return _nil_above_nest(g, k, _force(q))  #424 (line in Coconut source)
        return _above_nest(p, g, k, q)  #425 (line in Coconut source)


else:  #422 (line in Coconut source)
    @_coconut_tco  #422 (line in Coconut source)
    @_coconut_match_params('0 p, g, k, q', {"p": 'Doc', "g": 'bool', "k": 'int', "q": 'T.Any', "return": 'Doc'})  #422 (line in Coconut source)
    def _above_rest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #422 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #422 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #422 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #422 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #422 (line in Coconut source)
        if not _coconut_match_check_4:  #424 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #424 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #424 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #424 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #424 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #424 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #424 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, _Empty):  #424 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is _Empty and _coconut.len(_coconut_match_temp_46) == 0 else _coconut_match_data_fields(_coconut_match_temp_46, _Empty, '_Empty', 0)  #424 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_47  #424 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_48  #424 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_49  #424 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #424 (line in Coconut source)
                        if not _coconut_match_kwargs:  #424 (line in Coconut source)
                            _coconut_match_check_4 = True  #424 (line in Coconut source)
            if _coconut_match_check_4:  #424 (line in Coconut source)
                g = _coconut_match_set_name_g  #424 (line in Coconut source)
                k = _coconut_match_set_name_k  #424 (line in Coconut source)
                q = _coconut_match_set_name_q  #424 (line in Coconut source)

                return _coconut_tail_call_of(_nil_above_nest)(g, k, _force(q))  #424 (line in Coconut source)

        if not _coconut_match_check_4:  #425 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #425 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("q" in _coconut_match_kwargs)):  #425 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #425 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #425 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #425 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("q")  #425 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_51  #425 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_52  #425 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_53  #425 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_54  #425 (line in Coconut source)
                if not _coconut_match_kwargs:  #425 (line in Coconut source)
                    _coconut_match_check_4 = True  #425 (line in Coconut source)
            if _coconut_match_check_4:  #425 (line in Coconut source)
                p = _coconut_match_set_name_p  #425 (line in Coconut source)
                g = _coconut_match_set_name_g  #425 (line in Coconut source)
                k = _coconut_match_set_name_k  #425 (line in Coconut source)
                q = _coconut_match_set_name_q  #425 (line in Coconut source)

                return _coconut_tail_call_of(_above_nest)(p, g, k, q)  #425 (line in Coconut source)



        if _coconut_match_check_4 is False:  #422 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _above_rest', _coconut_match_args, _coconut_match_kwargs)  #422 (line in Coconut source)




if TYPE_CHECKING:  #428 (line in Coconut source)
    @_coconut_tco  #428 (line in Coconut source)
    def _nil_above_nest(g: bool, k: int, q: Doc) -> Doc:  #428 (line in Coconut source)
        """nest(k, q), after the end of a line (which it can go on, if it's to the right of it and not g)."""  #428 (line in Coconut source)

        if _coconut.isinstance(q, _Empty):  #431 (line in Coconut source)
            _coconut_case_q_2 = q  #431 (line in Coconut source)
            return _coconut_case_q_2  #431 (line in Coconut source)
        if _coconut.isinstance(q, _Nest):  #432 (line in Coconut source)
            k1 = q.k  #432 (line in Coconut source)
            _coconut_case_q_3 = q.nested  #432 (line in Coconut source)
            return _nil_above_nest(g, k + k1, _force(_coconut_case_q_3))  #432 (line in Coconut source)
        if _coconut.isinstance(g, _coconut.bool) and g is False:  #433 (line in Coconut source)
            if k > 0:  #433 (line in Coconut source)
                return _TextBeside(Str(" " * k), k, q)  #433 (line in Coconut source)
        return _NilAbove(_mk_nest(k, q))  #434 (line in Coconut source)


else:  #428 (line in Coconut source)
    @_coconut_tco  #428 (line in Coconut source)
    @_coconut_match_params('0 g, k, q', {"g": 'bool', "k": 'int', "q": 'Doc', "return": 'Doc'})  #428 (line in Coconut source)
    def _nil_above_nest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #428 (line in Coconut source)
        """nest(k, q), after the end of a line (which it can go on, if it's to the right of it and not g)."""  #428 (line in Coconut source)
        while True:  #428 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #428 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #428 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #428 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #428 (line in Coconut source)
            if not _coconut_match_check_5:  #431 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #431 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #431 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #431 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_55, _Empty):  #431 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_55  #431 (line in Coconut source)
                        if not _coconut_match_kwargs:  #431 (line in Coconut source)
                            _coconut_match_check_5 = True  #431 (line in Coconut source)
                if _coconut_match_check_5:  #431 (line in Coconut source)
                    q = _coconut_match_set_name_q  #431 (line in Coconut source)

                    return q  #431 (line in Coconut source)

            if not _coconut_match_check_5:  #432 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #432 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("g" not in _coconut_match_kwargs) and ("k" not in _coconut_match_kwargs):  #432 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #432 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_args[1]  #432 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[2]  #432 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, _Nest):  #432 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is _Nest and _coconut.len(_coconut_match_temp_56) == 2 else _coconut_match_data_fields(_coconut_match_temp_56, _Nest, '_Nest', 2)  #432 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #432 (line in Coconut source)
                            _coconut_match_set_name_k1 = _coconut_match_temp_57[0]  #432 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_57[1]  #432 (line in Coconut source)
                            if not _coconut_match_kwargs:  #432 (line in Coconut source)
                                _coconut_match_check_5 = True  #432 (line in Coconut source)
                if _coconut_match_check_5:  #432 (line in Coconut source)
                    g = _coconut_match_set_name_g  #432 (line in Coconut source)
                    k = _coconut_match_set_name_k  #432 (line in Coconut source)
                    k1 = _coconut_match_set_name_k1  #432 (line in Coconut source)
                    q = _coconut_match_set_name_q  #432 (line in Coconut source)

                    try:  #432 (line in Coconut source)
                        _coconut_tre_check_0 = _nil_above_nest is _coconut_recursive_func_2  #432 (line in Coconut source)
                    except _coconut.NameError:  #432 (line in Coconut source)
                        _coconut_tre_check_0 = False  #432 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #432 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (g, k + k1, _force(q),), {}  #432 (line in Coconut source)
                        continue  #432 (line in Coconut source)
                    else:  #432 (line in Coconut source)
                        return _coconut_tail_call_of(_nil_above_nest)(g, k + k1, _force(q))  #432 (line in Coconut source)


            if not _coconut_match_check_5:  #433 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #433 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #433 (line in Coconut source)
                    if _coconut_match_args[0] is False:  #433 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #433 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #433 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_58  #433 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_59  #433 (line in Coconut source)
                        if not _coconut_match_kwargs:  #433 (line in Coconut source)
                            _coconut_match_check_5 = True  #433 (line in Coconut source)
                if _coconut_match_check_5:  #433 (line in Coconut source)
                    k = _coconut_match_set_name_k  #433 (line in Coconut source)
                    q = _coconut_match_set_name_q  #433 (line in Coconut source)
                    if k > 0:  #433 (line in Coconut source)

                        return _TextBeside(Str(" " * k), k, q)  #433 (line in Coconut source)
                    else:  #433 (line in Coconut source)
                        _coconut_match_check_5 = False  #433 (line in Coconut source)

            if not _coconut_match_check_5:  #434 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #434 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #434 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #434 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #434 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_60  #434 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_61  #434 (line in Coconut source)
                    if not _coconut_match_kwargs:  #434 (line in Coconut source)
                        _coconut_match_check_5 = True  #434 (line in Coconut source)
                if _coconut_match_check_5:  #434 (line in Coconut source)
                    k = _coconut_match_set_name_k  #434 (line in Coconut source)
                    q = _coconut_match_set_name_q  #434 (line in Coconut source)

                    return _NilAbove(_mk_nest(k, q))  #434 (line in Coconut source)



            if _coconut_match_check_5 is False:  #428 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _nil_above_nest', _coconut_match_args, _coconut_match_kwargs)  #428 (line in Coconut source)
            return None  #428 (line in Coconut source)

    _coconut_recursive_func_2 = _nil_above_nest  #428 (line in Coconut source)



if TYPE_CHECKING:  #437 (line in Coconut source)
    @_coconut_tco  #437 (line in Coconut source)
    def _beside(p: Doc, g: bool, q: T.Any) -> Doc:  #437 (line in Coconut source)
        """p beside q (which is reduced, but maybe not forced), with a space between them if g."""  #437 (line in Coconut source)

        if _coconut.isinstance(p, _NoDoc):  #440 (line in Coconut source)
            _coconut_case_p_8 = p  #440 (line in Coconut source)
            return _coconut_case_p_8  #440 (line in Coconut source)
        if _coconut.isinstance(p, _Union):  #441 (line in Coconut source)
            _coconut_case_p1_0 = p.wide  #441 (line in Coconut source)
            p2 = p.narrow  #441 (line in Coconut source)
            return _Union(  #441 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(_coconut_case_p1_0), g, q))), _Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(p2), g, q))))  #442 (line in Coconut source)
        if _coconut.isinstance(p, _Empty):  #444 (line in Coconut source)
            return _force(q)  #444 (line in Coconut source)
        if _coconut.isinstance(p, _Nest):  #445 (line in Coconut source)
            k = p.k  #445 (line in Coconut source)
            _coconut_case_p_9 = p.nested  #445 (line in Coconut source)
            return _Nest(k, _Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(_coconut_case_p_9), g, q))))  #445 (line in Coconut source)
        if _coconut.isinstance(p, _Beside):  #446 (line in Coconut source)
            _coconut_case_p1_1 = p.left  #446 (line in Coconut source)
            g1 = p.spaced  #446 (line in Coconut source)
            q1 = p.right  #446 (line in Coconut source)
            q2 = q  #446 (line in Coconut source)
            if g1 == g:  #446 (line in Coconut source)
                g2 = g  #446 (line in Coconut source)
                return _beside(  #446 (line in Coconut source)
                    _coconut_case_p1_1, g1, _Later(_coconut_implicit_lambda(lambda _=None: _beside(q1, g2, q2))))  #447 (line in Coconut source)
        if _coconut.isinstance(p, _NilAbove):  #449 (line in Coconut source)
            _coconut_case_p_10 = p.below  #449 (line in Coconut source)
            return _NilAbove(_Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(_coconut_case_p_10), g, q))))  #449 (line in Coconut source)
        if _coconut.isinstance(p, _TextBeside):  #450 (line in Coconut source)
            s = p.details  #450 (line in Coconut source)
            size = p.size  #450 (line in Coconut source)
            _coconut_case_p_11 = p.rest  #450 (line in Coconut source)
            return _TextBeside(  #450 (line in Coconut source)
                s, size, _Later(_coconut_implicit_lambda(lambda _=None: _beside_rest(_force(_coconut_case_p_11), g, q))))  #451 (line in Coconut source)
        if _coconut.bool():  #453 (line in Coconut source)
            _coconut_case_p_12 = _coconut_sentinel  #453 (line in Coconut source)
            return _beside(_reduce(_coconut_case_p_12), g, q)  #453 (line in Coconut source)


        raise _coconut.NotImplementedError  #437 (line in Coconut source)
else:  #437 (line in Coconut source)
    @_coconut_tco  #437 (line in Coconut source)
    @_coconut_match_params('0 p, g, q', {"p": 'Doc', "g": 'bool', "q": 'T.Any', "return": 'Doc'})  #437 (line in Coconut source)
    def _beside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #437 (line in Coconut source)
        """p beside q (which is reduced, but maybe not forced), with a space between them if g."""  #437 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #437 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #437 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #437 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #437 (line in Coconut source)
        if not _coconut_match_check_6:  #440 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("p" not in _coconut_match_kwargs):  #440 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], _NoDoc):  #440 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[0]  #440 (line in Coconut source)
                    if not _coconut_match_kwargs:  #440 (line in Coconut source)
                        _coconut_match_check_6 = True  #440 (line in Coconut source)
            if _coconut_match_check_6:  #440 (line in Coconut source)
                p = _coconut_match_set_name_p  #440 (line in Coconut source)

                return p  #440 (line in Coconut source)

        if not _coconut_match_check_6:  #441 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #441 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #441 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #441 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #441 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #441 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, _Union):  #441 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is _Union and _coconut.len(_coconut_match_temp_62) == 2 else _coconut_match_data_fields(_coconut_match_temp_62, _Union, '_Union', 2)  #441 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_63  #441 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_64  #441 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #441 (line in Coconut source)
                        _coconut_match_set_name_p1 = _coconut_match_temp_65[0]  #441 (line in Coconut source)
                        _coconut_match_set_name_p2 = _coconut_match_temp_65[1]  #441 (line in Coconut source)
                        if not _coconut_match_kwargs:  #441 (line in Coconut source)
                            _coconut_match_check_6 = True  #441 (line in Coconut source)
            if _coconut_match_check_6:  #441 (line in Coconut source)
                p1 = _coconut_match_set_name_p1  #441 (line in Coconut source)
                p2 = _coconut_match_set_name_p2  #441 (line in Coconut source)
                g = _coconut_match_set_name_g  #441 (line in Coconut source)
                q = _coconut_match_set_name_q  #441 (line in Coconut source)

                return _Union(  #441 (line in Coconut source)
                    _Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(p1), g, q))), _Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(p2), g, q))))  #442 (line in Coconut source)

        if not _coconut_match_check_6:  #444 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #444 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #444 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #444 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #444 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, _Empty):  #444 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is _Empty and _coconut.len(_coconut_match_temp_66) == 0 else _coconut_match_data_fields(_coconut_match_temp_66, _Empty, '_Empty', 0)  #444 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_67  #444 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #444 (line in Coconut source)
                        if not _coconut_match_kwargs:  #444 (line in Coconut source)
                            _coconut_match_check_6 = True  #444 (line in Coconut source)
            if _coconut_match_check_6:  #444 (line in Coconut source)
                q = _coconut_match_set_name_q  #444 (line in Coconut source)

                return _coconut_tail_call_of(_force)(q)  #444 (line in Coconut source)

        if not _coconut_match_check_6:  #445 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #445 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #445 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #445 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #445 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #445 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_69, _Nest):  #445 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_temp_69 if _coconut_type(_coconut_match_temp_69) is _Nest and _coconut.len(_coconut_match_temp_69) == 2 else _coconut_match_data_fields(_coconut_match_temp_69, _Nest, '_Nest', 2)  #445 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_70  #445 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_71  #445 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #445 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_72[0]  #445 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_72[1]  #445 (line in Coconut source)
                        if not _coconut_match_kwargs:  #445 (line in Coconut source)
                            _coconut_match_check_6 = True  #445 (line in Coconut source)
            if _coconut_match_check_6:  #445 (line in Coconut source)
                k = _coconut_match_set_name_k  #445 (line in Coconut source)
                p = _coconut_match_set_name_p  #445 (line in Coconut source)
                g = _coconut_match_set_name_g  #445 (line in Coconut source)
                q = _coconut_match_set_name_q  #445 (line in Coconut source)

                return _Nest(k, _Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(p), g, q))))  #445 (line in Coconut source)

        if not _coconut_match_check_6:  #446 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #446 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q2" in _coconut_match_kwargs)):  #446 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0]  #446 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g2")  #446 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q2")  #446 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_73, _Beside):  #446 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is _Beside and _coconut.len(_coconut_match_temp_73) == 3 else _coconut_match_data_fields(_coconut_match_temp_73, _Beside, '_Beside', 3)  #446 (line in Coconut source)
                    _coconut_match_set_name_g2 = _coconut_match_temp_74  #446 (line in Coconut source)
                    _coconut_match_set_name_q2 = _coconut_match_temp_75  #446 (line in Coconut source)
                    if _coconut_match_temp_76 is not None:  #446 (line in Coconut source)
                        _coconut_match_set_name_p1 = _coconut_match_temp_76[0]  #446 (line in Coconut source)
                        _coconut_match_set_name_g1 = _coconut_match_temp_76[1]  #446 (line in Coconut source)
                        _coconut_match_set_name_q1 = _coconut_match_temp_76[2]  #446 (line in Coconut source)
                        if not _coconut_match_kwargs:  #446 (line in Coconut source)
                            _coconut_match_check_6 = True  #446 (line in Coconut source)
            if _coconut_match_check_6:  #446 (line in Coconut source)
                p1 = _coconut_match_set_name_p1  #446 (line in Coconut source)
                g1 = _coconut_match_set_name_g1  #446 (line in Coconut source)
                q1 = _coconut_match_set_name_q1  #446 (line in Coconut source)
                g2 = _coconut_match_set_name_g2  #446 (line in Coconut source)
                q2 = _coconut_match_set_name_q2  #446 (line in Coconut source)
                if g1 == g2:  #446 (line in Coconut source)

                    return _coconut_tail_call_of(_beside)(  #446 (line in Coconut source)
                        p1, g1, _Later(_coconut_implicit_lambda(lambda _=None: _beside(q1, g2, q2))))  #447 (line in Coconut source)
                else:  #446 (line in Coconut source)
                    _coconut_match_check_6 = False  #446 (line in Coconut source)

        if not _coconut_match_check_6:  #449 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #449 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #449 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #449 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #449 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #449 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, _NilAbove):  #449 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_temp_77 if _coconut_type(_coconut_match_temp_77) is _NilAbove and _coconut.len(_coconut_match_temp_77) == 1 else _coconut_match_data_fields(_coconut_match_temp_77, _NilAbove, '_NilAbove', 1)  #449 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_78  #449 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_79  #449 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #449 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_80[0]  #449 (line in Coconut source)
                        if not _coconut_match_kwargs:  #449 (line in Coconut source)
                            _coconut_match_check_6 = True  #449 (line in Coconut source)
            if _coconut_match_check_6:  #449 (line in Coconut source)
                p = _coconut_match_set_name_p  #449 (line in Coconut source)
                g = _coconut_match_set_name_g  #449 (line in Coconut source)
                q = _coconut_match_set_name_q  #449 (line in Coconut source)

                return _NilAbove(_Later(_coconut_implicit_lambda(lambda _=None: _beside(_force(p), g, q))))  #449 (line in Coconut source)

        if not _coconut_match_check_6:  #450 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #450 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #450 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0]  #450 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #450 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #450 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, _TextBeside):  #450 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_temp_81 if _coconut_type(_coconut_match_temp_81) is _TextBeside and _coconut.len(_coconut_match_temp_81) == 3 else _coconut_match_data_fields(_coconut_match_temp_81, _TextBeside, '_TextBeside', 3)  #450 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_82  #450 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_83  #450 (line in Coconut source)
                    if _coconut_match_temp_84 is not None:  #450 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_84[0]  #450 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_84[1]  #450 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_84[2]  #450 (line in Coconut source)
                        if not _coconut_match_kwargs:  #450 (line in Coconut source)
                            _coconut_match_check_6 = True  #450 (line in Coconut source)
            if _coconut_match_check_6:  #450 (line in Coconut source)
                s = _coconut_match_set_name_s  #450 (line in Coconut source)
                size = _coconut_match_set_name_size  #450 (line in Coconut source)
                p = _coconut_match_set_name_p  #450 (line in Coconut source)
                g = _coconut_match_set_name_g  #450 (line in Coconut source)
                q = _coconut_match_set_name_q  #450 (line in Coconut source)

                return _TextBeside(  #450 (line in Coconut source)
                    s, size, _Later(_coconut_implicit_lambda(lambda _=None: _beside_rest(_force(p), g, q))))  #451 (line in Coconut source)

        if not _coconut_match_check_6:  #453 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #453 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #453 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #453 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #453 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #453 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_85, (_Beside, _Above)):  #453 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_85  #453 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_86  #453 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_87  #453 (line in Coconut source)
                    if not _coconut_match_kwargs:  #453 (line in Coconut source)
                        _coconut_match_check_6 = True  #453 (line in Coconut source)
            if _coconut_match_check_6:  #453 (line in Coconut source)
                p = _coconut_match_set_name_p  #453 (line in Coconut source)
                g = _coconut_match_set_name_g  #453 (line in Coconut source)
                q = _coconut_match_set_name_q  #453 (line in Coconut source)

                return _coconut_tail_call_of(_beside)(_reduce(p), g, q)  #453 (line in Coconut source)



        if _coconut_match_check_6 is False:  #437 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _beside', _coconut_match_args, _coconut_match_kwargs)  #437 (line in Coconut source)




if TYPE_CHECKING:  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    def _beside_rest(p: Doc, g: bool, q: T.Any) -> Doc:  #456 (line in Coconut source)

        if _coconut.isinstance(p, _Empty):  #458 (line in Coconut source)
            return _nil_beside(g, _force(q))  #458 (line in Coconut source)
        return _beside(p, g, q)  #459 (line in Coconut source)


else:  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    @_coconut_match_params('0 p, g, q', {"p": 'Doc', "g": 'bool', "q": 'T.Any', "return": 'Doc'})  #456 (line in Coconut source)
    def _beside_rest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #456 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #456 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #456 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #456 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #456 (line in Coconut source)
        if not _coconut_match_check_7:  #458 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #458 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #458 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0]  #458 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #458 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #458 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, _Empty):  #458 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is _Empty and _coconut.len(_coconut_match_temp_88) == 0 else _coconut_match_data_fields(_coconut_match_temp_88, _Empty, '_Empty', 0)  #458 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_89  #458 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_90  #458 (line in Coconut source)
                    if _coconut_match_temp_91 is not None:  #458 (line in Coconut source)
                        if not _coconut_match_kwargs:  #458 (line in Coconut source)
                            _coconut_match_check_7 = True  #458 (line in Coconut source)
            if _coconut_match_check_7:  #458 (line in Coconut source)
                g = _coconut_match_set_name_g  #458 (line in Coconut source)
                q = _coconut_match_set_name_q  #458 (line in Coconut source)

                return _coconut_tail_call_of(_nil_beside)(g, _force(q))  #458 (line in Coconut source)

        if not _coconut_match_check_7:  #459 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #459 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("q" in _coconut_match_kwargs)):  #459 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #459 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #459 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("q")  #459 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_92  #459 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_93  #459 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_94  #459 (line in Coconut source)
                if not _coconut_match_kwargs:  #459 (line in Coconut source)
                    _coconut_match_check_7 = True  #459 (line in Coconut source)
            if _coconut_match_check_7:  #459 (line in Coconut source)
                p = _coconut_match_set_name_p  #459 (line in Coconut source)
                g = _coconut_match_set_name_g  #459 (line in Coconut source)
                q = _coconut_match_set_name_q  #459 (line in Coconut source)

                return _coconut_tail_call_of(_beside)(p, g, q)  #459 (line in Coconut source)



        if _coconut_match_check_7 is False:  #456 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _beside_rest', _coconut_match_args, _coconut_match_kwargs)  #456 (line in Coconut source)




if TYPE_CHECKING:  #462 (line in Coconut source)
    @_coconut_tco  #462 (line in Coconut source)
    def _nil_beside(g: bool, q: Doc) -> Doc:  #462 (line in Coconut source)
        """q, after some text on the same line."""  #462 (line in Coconut source)

        if _coconut.isinstance(q, _Empty):  #465 (line in Coconut source)
            _coconut_case_q_4 = q  #465 (line in Coconut source)
            return _coconut_case_q_4  #465 (line in Coconut source)
        if _coconut.isinstance(q, _Nest):  #466 (line in Coconut source)
            _coconut_case_q_5 = q.nested  #466 (line in Coconut source)
            return _nil_beside(g, _force(_coconut_case_q_5))  #466 (line in Coconut source)
        if _coconut.isinstance(g, _coconut.bool) and g is True:  #467 (line in Coconut source)
            return _TextBeside(Chr(" "), 1, q)  #467 (line in Coconut source)
        return q  #468 (line in Coconut source)


else:  #462 (line in Coconut source)
    @_coconut_tco  #462 (line in Coconut source)
    @_coconut_match_params('0 g, q', {"g": 'bool', "q": 'Doc', "return": 'Doc'})  #462 (line in Coconut source)
    def _nil_beside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #462 (line in Coconut source)
        """q, after some text on the same line."""  #462 (line in Coconut source)
        while True:  #462 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #462 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #462 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #462 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #462 (line in Coconut source)
            if not _coconut_match_check_8:  #465 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #465 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #465 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #465 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_95, _Empty):  #465 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_95  #465 (line in Coconut source)
                        if not _coconut_match_kwargs:  #465 (line in Coconut source)
                            _coconut_match_check_8 = True  #465 (line in Coconut source)
                if _coconut_match_check_8:  #465 (line in Coconut source)
                    q = _coconut_match_set_name_q  #465 (line in Coconut source)

                    return q  #465 (line in Coconut source)

            if not _coconut_match_check_8:  #466 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #466 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("g" not in _coconut_match_kwargs):  #466 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #466 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[1]  #466 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_96, _Nest):  #466 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut_match_temp_96 if _coconut_type(_coconut_match_temp_96) is _Nest and _coconut.len(_coconut_match_temp_96) == 2 else _coconut_match_data_fields(_coconut_match_temp_96, _Nest, '_Nest', 2)  #466 (line in Coconut source)
                        if _coconut_match_temp_97 is not None:  #466 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_97[1]  #466 (line in Coconut source)
                            if not _coconut_match_kwargs:  #466 (line in Coconut source)
                                _coconut_match_check_8 = True  #466 (line in Coconut source)
                if _coconut_match_check_8:  #466 (line in Coconut source)
                    g = _coconut_match_set_name_g  #466 (line in Coconut source)
                    q = _coconut_match_set_name_q  #466 (line in Coconut source)

                    try:  #466 (line in Coconut source)
                        _coconut_tre_check_0 = _nil_beside is _coconut_recursive_func_3  #466 (line in Coconut source)
                    except _coconut.NameError:  #466 (line in Coconut source)
                        _coconut_tre_check_0 = False  #466 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #466 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (g, _force(q),), {}  #466 (line in Coconut source)
                        continue  #466 (line in Coconut source)
                    else:  #466 (line in Coconut source)
                        return _coconut_tail_call_of(_nil_beside)(g, _force(q))  #466 (line in Coconut source)


            if not _coconut_match_check_8:  #467 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #467 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #467 (line in Coconut source)
                    if _coconut_match_args[0] is True:  #467 (line in Coconut source)
                        _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #467 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_98  #467 (line in Coconut source)
                        if not _coconut_match_kwargs:  #467 (line in Coconut source)
                            _coconut_match_check_8 = True  #467 (line in Coconut source)
                if _coconut_match_check_8:  #467 (line in Coconut source)
                    q = _coconut_match_set_name_q  #467 (line in Coconut source)

                    return _TextBeside(Chr(" "), 1, q)  #467 (line in Coconut source)

            if not _coconut_match_check_8:  #468 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #468 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #468 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #468 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_99  #468 (line in Coconut source)
                    if not _coconut_match_kwargs:  #468 (line in Coconut source)
                        _coconut_match_check_8 = True  #468 (line in Coconut source)
                if _coconut_match_check_8:  #468 (line in Coconut source)
                    q = _coconut_match_set_name_q  #468 (line in Coconut source)

                    return q  #468 (line in Coconut source)



            if _coconut_match_check_8 is False:  #462 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _nil_beside', _coconut_match_args, _coconut_match_kwargs)  #462 (line in Coconut source)
            return None  #462 (line in Coconut source)

    _coconut_recursive_func_3 = _nil_beside  #462 (line in Coconut source)



if TYPE_CHECKING:  #471 (line in Coconut source)
    _Docs = _coconut.TypeAliasType("_Docs", 'T.Tuple[Doc, ...]')  # type: _coconut.typing.TypeAlias  #471 (line in Coconut source)
else:  #471 (line in Coconut source)
    _Docs = _coconut_type_alias('_Docs', 'T.Tuple[Doc, ...]', _coconut.globals())  #471 (line in Coconut source)



@_coconut_tco  #474 (line in Coconut source)
def _sep_x(g: bool, ds: _Docs) -> Doc:  #474 (line in Coconut source)
    if ds:  #475 (line in Coconut source)
        return _coconut_tail_call_of(_sep1)(g, _reduce(ds[0]), 0, ds[1:])  #475 (line in Coconut source)
    return empty  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sep_x)  #474 (line in Coconut source)


def _vcat_later(ds: _Docs) -> _Later:  #478 (line in Coconut source)
    return _Later(_coconut_implicit_lambda(lambda _=None: _reduce(vcat(ds))))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_vcat_later)  #478 (line in Coconut source)


if TYPE_CHECKING:  #481 (line in Coconut source)
    @_coconut_tco  #481 (line in Coconut source)
    def _sep1(g: bool, p: Doc, k: int, ds: _Docs) -> Doc:  #481 (line in Coconut source)
        """sep of p and nest(k, d) for every d in ds."""  #481 (line in Coconut source)

        if _coconut.isinstance(p, _NoDoc):  #484 (line in Coconut source)
            _coconut_case_p_13 = p  #484 (line in Coconut source)
            return _coconut_case_p_13  #484 (line in Coconut source)
        if _coconut.isinstance(p, _Union):  #485 (line in Coconut source)
            _coconut_case_p_14 = p.wide  #485 (line in Coconut source)
            q = p.narrow  #485 (line in Coconut source)
            return _Union(  #485 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _sep1(g, _force(_coconut_case_p_14), k, ds))),  #486 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(q), False, k, _vcat_later(ds)))))  #487 (line in Coconut source)
        if _coconut.isinstance(p, _Empty):  #489 (line in Coconut source)
            return _mk_nest(k, _sep_x(g, ds))  #489 (line in Coconut source)
        if _coconut.isinstance(p, _Nest):  #490 (line in Coconut source)
            n = p.k  #490 (line in Coconut source)
            _coconut_case_p_15 = p.nested  #490 (line in Coconut source)
            return _Nest(n, _Later(_coconut_implicit_lambda(lambda _=None: _sep1(g, _force(_coconut_case_p_15), k - n, ds))))  #490 (line in Coconut source)
        if _coconut.isinstance(p, _NilAbove):  #491 (line in Coconut source)
            _coconut_case_p_16 = p.below  #491 (line in Coconut source)
            return _NilAbove(  #491 (line in Coconut source)
                _Later(  #492 (line in Coconut source)
                _coconut_implicit_lambda(lambda _=None:  #491 (line in Coconut source)
                _above_nest(_force(_coconut_case_p_16), False, k, _vcat_later(ds)))))  #492 (line in Coconut source)
        if _coconut.isinstance(p, _TextBeside):  #494 (line in Coconut source)
            s = p.details  #494 (line in Coconut source)
            size = p.size  #494 (line in Coconut source)
            _coconut_case_p_17 = p.rest  #494 (line in Coconut source)
            return _TextBeside(  #494 (line in Coconut source)
                s, size, _Later(_coconut_implicit_lambda(lambda _=None: _sep_nb(g, _force(_coconut_case_p_17), k - size, ds))))  #495 (line in Coconut source)
        if _coconut.bool():  #497 (line in Coconut source)
            _coconut_case_p_18 = _coconut_sentinel  #497 (line in Coconut source)
            return _sep1(g, _reduce(_coconut_case_p_18), k, ds)  #497 (line in Coconut source)


        raise _coconut.NotImplementedError  #481 (line in Coconut source)
else:  #481 (line in Coconut source)
    @_coconut_tco  #481 (line in Coconut source)
    @_coconut_match_params('0 g, p, k, ds', {"g": 'bool', "p": 'Doc', "k": 'int', "ds": '_Docs', "return": 'Doc'})  #481 (line in Coconut source)
    def _sep1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #481 (line in Coconut source)
        """sep of p and nest(k, d) for every d in ds."""  #481 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #481 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #481 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #481 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #481 (line in Coconut source)
        if not _coconut_match_check_9:  #484 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("p" not in _coconut_match_kwargs):  #484 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[1], _NoDoc):  #484 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[1]  #484 (line in Coconut source)
                    if not _coconut_match_kwargs:  #484 (line in Coconut source)
                        _coconut_match_check_9 = True  #484 (line in Coconut source)
            if _coconut_match_check_9:  #484 (line in Coconut source)
                p = _coconut_match_set_name_p  #484 (line in Coconut source)

                return p  #484 (line in Coconut source)

        if not _coconut_match_check_9:  #485 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #485 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #485 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #485 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[1]  #485 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #485 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #485 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_100, _Union):  #485 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_temp_100 if _coconut_type(_coconut_match_temp_100) is _Union and _coconut.len(_coconut_match_temp_100) == 2 else _coconut_match_data_fields(_coconut_match_temp_100, _Union, '_Union', 2)  #485 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_101  #485 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_102  #485 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #485 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_103[0]  #485 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_103[1]  #485 (line in Coconut source)
                        if not _coconut_match_kwargs:  #485 (line in Coconut source)
                            _coconut_match_check_9 = True  #485 (line in Coconut source)
            if _coconut_match_check_9:  #485 (line in Coconut source)
                g = _coconut_match_set_name_g  #485 (line in Coconut source)
                p = _coconut_match_set_name_p  #485 (line in Coconut source)
                q = _coconut_match_set_name_q  #485 (line in Coconut source)
                k = _coconut_match_set_name_k  #485 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #485 (line in Coconut source)

                return _Union(  #485 (line in Coconut source)
                    _Later(_coconut_implicit_lambda(lambda _=None: _sep1(g, _force(p), k, ds))),  #486 (line in Coconut source)
                    _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(q), False, k, _vcat_later(ds)))))  #487 (line in Coconut source)

        if not _coconut_match_check_9:  #489 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #489 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #489 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #489 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1]  #489 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #489 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #489 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, _Empty):  #489 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_temp_104 if _coconut_type(_coconut_match_temp_104) is _Empty and _coconut.len(_coconut_match_temp_104) == 0 else _coconut_match_data_fields(_coconut_match_temp_104, _Empty, '_Empty', 0)  #489 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_105  #489 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_106  #489 (line in Coconut source)
                    if _coconut_match_temp_107 is not None:  #489 (line in Coconut source)
                        if not _coconut_match_kwargs:  #489 (line in Coconut source)
                            _coconut_match_check_9 = True  #489 (line in Coconut source)
            if _coconut_match_check_9:  #489 (line in Coconut source)
                g = _coconut_match_set_name_g  #489 (line in Coconut source)
                k = _coconut_match_set_name_k  #489 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #489 (line in Coconut source)

                return _coconut_tail_call_of(_mk_nest)(k, _sep_x(g, ds))  #489 (line in Coconut source)

        if not _coconut_match_check_9:  #490 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #490 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #490 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #490 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1]  #490 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #490 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #490 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_108, _Nest):  #490 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_temp_108 if _coconut_type(_coconut_match_temp_108) is _Nest and _coconut.len(_coconut_match_temp_108) == 2 else _coconut_match_data_fields(_coconut_match_temp_108, _Nest, '_Nest', 2)  #490 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_109  #490 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_110  #490 (line in Coconut source)
                    if _coconut_match_temp_111 is not None:  #490 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_111[0]  #490 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_111[1]  #490 (line in Coconut source)
                        if not _coconut_match_kwargs:  #490 (line in Coconut source)
                            _coconut_match_check_9 = True  #490 (line in Coconut source)
            if _coconut_match_check_9:  #490 (line in Coconut source)
                g = _coconut_match_set_name_g  #490 (line in Coconut source)
                n = _coconut_match_set_name_n  #490 (line in Coconut source)
                p = _coconut_match_set_name_p  #490 (line in Coconut source)
                k = _coconut_match_set_name_k  #490 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #490 (line in Coconut source)

                return _Nest(n, _Later(_coconut_implicit_lambda(lambda _=None: _sep1(g, _force(p), k - n, ds))))  #490 (line in Coconut source)

        if not _coconut_match_check_9:  #491 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #491 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #491 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1]  #491 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #491 (line in Coconut source)
                _coconut_match_temp_114 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #491 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_112, _NilAbove):  #491 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_temp_112 if _coconut_type(_coconut_match_temp_112) is _NilAbove and _coconut.len(_coconut_match_temp_112) == 1 else _coconut_match_data_fields(_coconut_match_temp_112, _NilAbove, '_NilAbove', 1)  #491 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_113  #491 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_114  #491 (line in Coconut source)
                    if _coconut_match_temp_115 is not None:  #491 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_115[0]  #491 (line in Coconut source)
                        if not _coconut_match_kwargs:  #491 (line in Coconut source)
                            _coconut_match_check_9 = True  #491 (line in Coconut source)
            if _coconut_match_check_9:  #491 (line in Coconut source)
                p = _coconut_match_set_name_p  #491 (line in Coconut source)
                k = _coconut_match_set_name_k  #491 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #491 (line in Coconut source)

                return _NilAbove(  #491 (line in Coconut source)
                    _Later(  #492 (line in Coconut source)
                    _coconut_implicit_lambda(lambda _=None:  #491 (line in Coconut source)
                    _above_nest(_force(p), False, k, _vcat_later(ds)))))  #492 (line in Coconut source)

        if not _coconut_match_check_9:  #494 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #494 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #494 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #494 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1]  #494 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #494 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #494 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_116, _TextBeside):  #494 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_temp_116 if _coconut_type(_coconut_match_temp_116) is _TextBeside and _coconut.len(_coconut_match_temp_116) == 3 else _coconut_match_data_fields(_coconut_match_temp_116, _TextBeside, '_TextBeside', 3)  #494 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_117  #494 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_118  #494 (line in Coconut source)
                    if _coconut_match_temp_119 is not None:  #494 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_119[0]  #494 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_119[1]  #494 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_119[2]  #494 (line in Coconut source)
                        if not _coconut_match_kwargs:  #494 (line in Coconut source)
                            _coconut_match_check_9 = True  #494 (line in Coconut source)
            if _coconut_match_check_9:  #494 (line in Coconut source)
                g = _coconut_match_set_name_g  #494 (line in Coconut source)
                s = _coconut_match_set_name_s  #494 (line in Coconut source)
                size = _coconut_match_set_name_size  #494 (line in Coconut source)
                p = _coconut_match_set_name_p  #494 (line in Coconut source)
                k = _coconut_match_set_name_k  #494 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #494 (line in Coconut source)

                return _TextBeside(  #494 (line in Coconut source)
                    s, size, _Later(_coconut_implicit_lambda(lambda _=None: _sep_nb(g, _force(p), k - size, ds))))  #495 (line in Coconut source)

        if not _coconut_match_check_9:  #497 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #497 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #497 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #497 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #497 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #497 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #497 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_120  #497 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_122  #497 (line in Coconut source)
                _coconut_match_set_name_ds = _coconut_match_temp_123  #497 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_121, (_Beside, _Above)):  #497 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_121  #497 (line in Coconut source)
                    if not _coconut_match_kwargs:  #497 (line in Coconut source)
                        _coconut_match_check_9 = True  #497 (line in Coconut source)
            if _coconut_match_check_9:  #497 (line in Coconut source)
                g = _coconut_match_set_name_g  #497 (line in Coconut source)
                p = _coconut_match_set_name_p  #497 (line in Coconut source)
                k = _coconut_match_set_name_k  #497 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #497 (line in Coconut source)

                return _coconut_tail_call_of(_sep1)(g, _reduce(p), k, ds)  #497 (line in Coconut source)



        if _coconut_match_check_9 is False:  #481 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sep1', _coconut_match_args, _coconut_match_kwargs)  #481 (line in Coconut source)




if TYPE_CHECKING:  #500 (line in Coconut source)
    @_coconut_tco  #500 (line in Coconut source)
    def _sep_nb(g: bool, p: Doc, k: int, ds: _Docs) -> Doc:  #500 (line in Coconut source)
        """_sep1, after some text."""  #500 (line in Coconut source)

        if _coconut.isinstance(p, _Nest):  #503 (line in Coconut source)
            _coconut_case_p_19 = p.nested  #503 (line in Coconut source)
            return _sep_nb(g, _force(_coconut_case_p_19), k, ds)  #503 (line in Coconut source)
        if _coconut.isinstance(p, _Empty):  #504 (line in Coconut source)
            return _mk_union(  #504 (line in Coconut source)
                _one_liner(_nil_beside(g, _reduce(hsep(ds) if g else hcat(ds)))),  #505 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _nil_above_nest(False, k, _reduce(vcat(ds))))))  #506 (line in Coconut source)
        return _sep1(g, p, k, ds)  #508 (line in Coconut source)


else:  #500 (line in Coconut source)
    @_coconut_tco  #500 (line in Coconut source)
    @_coconut_match_params('0 g, p, k, ds', {"g": 'bool', "p": 'Doc', "k": 'int', "ds": '_Docs', "return": 'Doc'})  #500 (line in Coconut source)
    def _sep_nb(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #500 (line in Coconut source)
        """_sep1, after some text."""  #500 (line in Coconut source)
        while True:  #500 (line in Coconut source)

            _coconut_match_check_10 = False  # type: _coconut.bool  #500 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #500 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #500 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #500 (line in Coconut source)
            if not _coconut_match_check_10:  #503 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #503 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #503 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #503 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut_match_args[1]  #503 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #503 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #503 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_124, _Nest):  #503 (line in Coconut source)
                        _coconut_match_temp_127 = _coconut_match_temp_124 if _coconut_type(_coconut_match_temp_124) is _Nest and _coconut.len(_coconut_match_temp_124) == 2 else _coconut_match_data_fields(_coconut_match_temp_124, _Nest, '_Nest', 2)  #503 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_125  #503 (line in Coconut source)
                        _coconut_match_set_name_ds = _coconut_match_temp_126  #503 (line in Coconut source)
                        if _coconut_match_temp_127 is not None:  #503 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_127[1]  #503 (line in Coconut source)
                            if not _coconut_match_kwargs:  #503 (line in Coconut source)
                                _coconut_match_check_10 = True  #503 (line in Coconut source)
                if _coconut_match_check_10:  #503 (line in Coconut source)
                    g = _coconut_match_set_name_g  #503 (line in Coconut source)
                    p = _coconut_match_set_name_p  #503 (line in Coconut source)
                    k = _coconut_match_set_name_k  #503 (line in Coconut source)
                    ds = _coconut_match_set_name_ds  #503 (line in Coconut source)

                    try:  #503 (line in Coconut source)
                        _coconut_tre_check_0 = _sep_nb is _coconut_recursive_func_4  #503 (line in Coconut source)
                    except _coconut.NameError:  #503 (line in Coconut source)
                        _coconut_tre_check_0 = False  #503 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #503 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (g, _force(p), k, ds,), {}  #503 (line in Coconut source)
                        continue  #503 (line in Coconut source)
                    else:  #503 (line in Coconut source)
                        return _coconut_tail_call_of(_sep_nb)(g, _force(p), k, ds)  #503 (line in Coconut source)


            if not _coconut_match_check_10:  #504 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #504 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #504 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #504 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_args[1]  #504 (line in Coconut source)
                    _coconut_match_temp_129 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #504 (line in Coconut source)
                    _coconut_match_temp_130 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #504 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_128, _Empty):  #504 (line in Coconut source)
                        _coconut_match_temp_131 = _coconut_match_temp_128 if _coconut_type(_coconut_match_temp_128) is _Empty and _coconut.len(_coconut_match_temp_128) == 0 else _coconut_match_data_fields(_coconut_match_temp_128, _Empty, '_Empty', 0)  #504 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_129  #504 (line in Coconut source)
                        _coconut_match_set_name_ds = _coconut_match_temp_130  #504 (line in Coconut source)
                        if _coconut_match_temp_131 is not None:  #504 (line in Coconut source)
                            if not _coconut_match_kwargs:  #504 (line in Coconut source)
                                _coconut_match_check_10 = True  #504 (line in Coconut source)
                if _coconut_match_check_10:  #504 (line in Coconut source)
                    g = _coconut_match_set_name_g  #504 (line in Coconut source)
                    k = _coconut_match_set_name_k  #504 (line in Coconut source)
                    ds = _coconut_match_set_name_ds  #504 (line in Coconut source)

                    return _coconut_tail_call_of(_mk_union)(  #504 (line in Coconut source)
                        _one_liner(_nil_beside(g, _reduce(hsep(ds) if g else hcat(ds)))),  #505 (line in Coconut source)
                        _Later(_coconut_implicit_lambda(lambda _=None: _nil_above_nest(False, k, _reduce(vcat(ds))))))  #506 (line in Coconut source)

            if not _coconut_match_check_10:  #508 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #508 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #508 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #508 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #508 (line in Coconut source)
                    _coconut_match_temp_134 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #508 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #508 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_132  #508 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_133  #508 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_134  #508 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_135  #508 (line in Coconut source)
                    if not _coconut_match_kwargs:  #508 (line in Coconut source)
                        _coconut_match_check_10 = True  #508 (line in Coconut source)
                if _coconut_match_check_10:  #508 (line in Coconut source)
                    g = _coconut_match_set_name_g  #508 (line in Coconut source)
                    p = _coconut_match_set_name_p  #508 (line in Coconut source)
                    k = _coconut_match_set_name_k  #508 (line in Coconut source)
                    ds = _coconut_match_set_name_ds  #508 (line in Coconut source)

                    return _coconut_tail_call_of(_sep1)(g, p, k, ds)  #508 (line in Coconut source)



            if _coconut_match_check_10 is False:  #500 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _sep_nb', _coconut_match_args, _coconut_match_kwargs)  #500 (line in Coconut source)
            return None  #500 (line in Coconut source)

    _coconut_recursive_func_4 = _sep_nb  #500 (line in Coconut source)



@_coconut_tco  #511 (line in Coconut source)
def _fill(g: bool, ds: _Docs) -> Doc:  #511 (line in Coconut source)
    if ds:  #512 (line in Coconut source)
        return _coconut_tail_call_of(_fill1)(g, _reduce(ds[0]), 0, ds[1:])  #512 (line in Coconut source)
    return empty  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill)  #511 (line in Coconut source)


def _fill_later(g: bool, ds: _Docs) -> _Later:  #515 (line in Coconut source)
    return _Later(_coconut_implicit_lambda(lambda _=None: _fill(g, ds)))  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill_later)  #515 (line in Coconut source)


if TYPE_CHECKING:  #518 (line in Coconut source)
    @_coconut_tco  #518 (line in Coconut source)
    def _fill1(g: bool, p: Doc, k: int, ds: _Docs) -> Doc:  #518 (line in Coconut source)
        """fsep (or fcat) of p and nest(k, d) for every d in ds."""  #518 (line in Coconut source)

        if _coconut.isinstance(p, _NoDoc):  #521 (line in Coconut source)
            _coconut_case_p_20 = p  #521 (line in Coconut source)
            return _coconut_case_p_20  #521 (line in Coconut source)
        if _coconut.isinstance(p, _Union):  #522 (line in Coconut source)
            _coconut_case_p_21 = p.wide  #522 (line in Coconut source)
            q = p.narrow  #522 (line in Coconut source)
            return _Union(  #522 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _fill1(g, _force(_coconut_case_p_21), k, ds))),  #523 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(q), False, k, _fill_later(g, ds)))))  #524 (line in Coconut source)
        if _coconut.isinstance(p, _Empty):  #526 (line in Coconut source)
            return _mk_nest(k, _fill(g, ds))  #526 (line in Coconut source)
        if _coconut.isinstance(p, _Nest):  #527 (line in Coconut source)
            n = p.k  #527 (line in Coconut source)
            _coconut_case_p_22 = p.nested  #527 (line in Coconut source)
            return _Nest(n, _Later(_coconut_implicit_lambda(lambda _=None: _fill1(g, _force(_coconut_case_p_22), k - n, ds))))  #527 (line in Coconut source)
        if _coconut.isinstance(p, _NilAbove):  #528 (line in Coconut source)
            _coconut_case_p_23 = p.below  #528 (line in Coconut source)
            return _NilAbove(  #528 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(_coconut_case_p_23), False, k, _fill_later(g, ds)))))  #529 (line in Coconut source)
        if _coconut.isinstance(p, _TextBeside):  #531 (line in Coconut source)
            s = p.details  #531 (line in Coconut source)
            size = p.size  #531 (line in Coconut source)
            _coconut_case_p_24 = p.rest  #531 (line in Coconut source)
            return _TextBeside(  #531 (line in Coconut source)
                s, size, _Later(_coconut_implicit_lambda(lambda _=None: _fill_nb(g, _force(_coconut_case_p_24), k - size, ds))))  #532 (line in Coconut source)
        if _coconut.bool():  #534 (line in Coconut source)
            _coconut_case_p_25 = _coconut_sentinel  #534 (line in Coconut source)
            return _fill1(g, _reduce(_coconut_case_p_25), k, ds)  #534 (line in Coconut source)


        raise _coconut.NotImplementedError  #518 (line in Coconut source)
else:  #518 (line in Coconut source)
    @_coconut_tco  #518 (line in Coconut source)
    @_coconut_match_params('0 g, p, k, ds', {"g": 'bool', "p": 'Doc', "k": 'int', "ds": '_Docs', "return": 'Doc'})  #518 (line in Coconut source)
    def _fill1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #518 (line in Coconut source)
        """fsep (or fcat) of p and nest(k, d) for every d in ds."""  #518 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #518 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #518 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #518 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #518 (line in Coconut source)
        if not _coconut_match_check_11:  #521 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("p" not in _coconut_match_kwargs):  #521 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[1], _NoDoc):  #521 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[1]  #521 (line in Coconut source)
                    if not _coconut_match_kwargs:  #521 (line in Coconut source)
                        _coconut_match_check_11 = True  #521 (line in Coconut source)
            if _coconut_match_check_11:  #521 (line in Coconut source)
                p = _coconut_match_set_name_p  #521 (line in Coconut source)

                return p  #521 (line in Coconut source)

        if not _coconut_match_check_11:  #522 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #522 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #522 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #522 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[1]  #522 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #522 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #522 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_136, _Union):  #522 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_temp_136 if _coconut_type(_coconut_match_temp_136) is _Union and _coconut.len(_coconut_match_temp_136) == 2 else _coconut_match_data_fields(_coconut_match_temp_136, _Union, '_Union', 2)  #522 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_137  #522 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_138  #522 (line in Coconut source)
                    if _coconut_match_temp_139 is not None:  #522 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_139[0]  #522 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_139[1]  #522 (line in Coconut source)
                        if not _coconut_match_kwargs:  #522 (line in Coconut source)
                            _coconut_match_check_11 = True  #522 (line in Coconut source)
            if _coconut_match_check_11:  #522 (line in Coconut source)
                g = _coconut_match_set_name_g  #522 (line in Coconut source)
                p = _coconut_match_set_name_p  #522 (line in Coconut source)
                q = _coconut_match_set_name_q  #522 (line in Coconut source)
                k = _coconut_match_set_name_k  #522 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #522 (line in Coconut source)

                return _Union(  #522 (line in Coconut source)
                    _Later(_coconut_implicit_lambda(lambda _=None: _fill1(g, _force(p), k, ds))),  #523 (line in Coconut source)
                    _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(q), False, k, _fill_later(g, ds)))))  #524 (line in Coconut source)

        if not _coconut_match_check_11:  #526 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #526 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #526 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #526 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[1]  #526 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #526 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #526 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_140, _Empty):  #526 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_match_temp_140 if _coconut_type(_coconut_match_temp_140) is _Empty and _coconut.len(_coconut_match_temp_140) == 0 else _coconut_match_data_fields(_coconut_match_temp_140, _Empty, '_Empty', 0)  #526 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_141  #526 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_142  #526 (line in Coconut source)
                    if _coconut_match_temp_143 is not None:  #526 (line in Coconut source)
                        if not _coconut_match_kwargs:  #526 (line in Coconut source)
                            _coconut_match_check_11 = True  #526 (line in Coconut source)
            if _coconut_match_check_11:  #526 (line in Coconut source)
                g = _coconut_match_set_name_g  #526 (line in Coconut source)
                k = _coconut_match_set_name_k  #526 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #526 (line in Coconut source)

                return _coconut_tail_call_of(_mk_nest)(k, _fill(g, ds))  #526 (line in Coconut source)

        if not _coconut_match_check_11:  #527 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #527 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #527 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #527 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_match_args[1]  #527 (line in Coconut source)
                _coconut_match_temp_145 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #527 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #527 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_144, _Nest):  #527 (line in Coconut source)
                    _coconut_match_temp_147 = _coconut_match_temp_144 if _coconut_type(_coconut_match_temp_144) is _Nest and _coconut.len(_coconut_match_temp_144) == 2 else _coconut_match_data_fields(_coconut_match_temp_144, _Nest, '_Nest', 2)  #527 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_145  #527 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_146  #527 (line in Coconut source)
                    if _coconut_match_temp_147 is not None:  #527 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_147[0]  #527 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_147[1]  #527 (line in Coconut source)
                        if not _coconut_match_kwargs:  #527 (line in Coconut source)
                            _coconut_match_check_11 = True  #527 (line in Coconut source)
            if _coconut_match_check_11:  #527 (line in Coconut source)
                g = _coconut_match_set_name_g  #527 (line in Coconut source)
                n = _coconut_match_set_name_n  #527 (line in Coconut source)
                p = _coconut_match_set_name_p  #527 (line in Coconut source)
                k = _coconut_match_set_name_k  #527 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #527 (line in Coconut source)

                return _Nest(n, _Later(_coconut_implicit_lambda(lambda _=None: _fill1(g, _force(p), k - n, ds))))  #527 (line in Coconut source)

        if not _coconut_match_check_11:  #528 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #528 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #528 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #528 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[1]  #528 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #528 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #528 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_148, _NilAbove):  #528 (line in Coconut source)
                    _coconut_match_temp_151 = _coconut_match_temp_148 if _coconut_type(_coconut_match_temp_148) is _NilAbove and _coconut.len(_coconut_match_temp_148) == 1 else _coconut_match_data_fields(_coconut_match_temp_148, _NilAbove, '_NilAbove', 1)  #528 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_149  #528 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_150  #528 (line in Coconut source)
                    if _coconut_match_temp_151 is not None:  #528 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_151[0]  #528 (line in Coconut source)
                        if not _coconut_match_kwargs:  #528 (line in Coconut source)
                            _coconut_match_check_11 = True  #528 (line in Coconut source)
            if _coconut_match_check_11:  #528 (line in Coconut source)
                g = _coconut_match_set_name_g  #528 (line in Coconut source)
                p = _coconut_match_set_name_p  #528 (line in Coconut source)
                k = _coconut_match_set_name_k  #528 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #528 (line in Coconut source)

                return _NilAbove(  #528 (line in Coconut source)
                    _Later(_coconut_implicit_lambda(lambda _=None: _above_nest(_force(p), False, k, _fill_later(g, ds)))))  #529 (line in Coconut source)

        if not _coconut_match_check_11:  #531 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #531 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #531 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #531 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[1]  #531 (line in Coconut source)
                _coconut_match_temp_153 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #531 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #531 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_152, _TextBeside):  #531 (line in Coconut source)
                    _coconut_match_temp_155 = _coconut_match_temp_152 if _coconut_type(_coconut_match_temp_152) is _TextBeside and _coconut.len(_coconut_match_temp_152) == 3 else _coconut_match_data_fields(_coconut_match_temp_152, _TextBeside, '_TextBeside', 3)  #531 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_153  #531 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_154  #531 (line in Coconut source)
                    if _coconut_match_temp_155 is not None:  #531 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_155[0]  #531 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_155[1]  #531 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_155[2]  #531 (line in Coconut source)
                        if not _coconut_match_kwargs:  #531 (line in Coconut source)
                            _coconut_match_check_11 = True  #531 (line in Coconut source)
            if _coconut_match_check_11:  #531 (line in Coconut source)
                g = _coconut_match_set_name_g  #531 (line in Coconut source)
                s = _coconut_match_set_name_s  #531 (line in Coconut source)
                size = _coconut_match_set_name_size  #531 (line in Coconut source)
                p = _coconut_match_set_name_p  #531 (line in Coconut source)
                k = _coconut_match_set_name_k  #531 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #531 (line in Coconut source)

                return _TextBeside(  #531 (line in Coconut source)
                    s, size, _Later(_coconut_implicit_lambda(lambda _=None: _fill_nb(g, _force(p), k - size, ds))))  #532 (line in Coconut source)

        if not _coconut_match_check_11:  #534 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #534 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #534 (line in Coconut source)
                _coconut_match_temp_156 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #534 (line in Coconut source)
                _coconut_match_temp_157 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #534 (line in Coconut source)
                _coconut_match_temp_158 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #534 (line in Coconut source)
                _coconut_match_temp_159 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #534 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_156  #534 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_158  #534 (line in Coconut source)
                _coconut_match_set_name_ds = _coconut_match_temp_159  #534 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_157, (_Beside, _Above)):  #534 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_157  #534 (line in Coconut source)
                    if not _coconut_match_kwargs:  #534 (line in Coconut source)
                        _coconut_match_check_11 = True  #534 (line in Coconut source)
            if _coconut_match_check_11:  #534 (line in Coconut source)
                g = _coconut_match_set_name_g  #534 (line in Coconut source)
                p = _coconut_match_set_name_p  #534 (line in Coconut source)
                k = _coconut_match_set_name_k  #534 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #534 (line in Coconut source)

                return _coconut_tail_call_of(_fill1)(g, _reduce(p), k, ds)  #534 (line in Coconut source)



        if _coconut_match_check_11 is False:  #518 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fill1', _coconut_match_args, _coconut_match_kwargs)  #518 (line in Coconut source)




if TYPE_CHECKING:  #537 (line in Coconut source)
    @_coconut_tco  #537 (line in Coconut source)
    def _fill_nb(g: bool, p: Doc, k: int, ds: _Docs) -> Doc:  #537 (line in Coconut source)
        """_fill1, after some text."""  #537 (line in Coconut source)

        if _coconut.isinstance(p, _Nest):  #540 (line in Coconut source)
            _coconut_case_p_26 = p.nested  #540 (line in Coconut source)
            return _fill_nb(g, _force(_coconut_case_p_26), k, ds)  #540 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ds,)))  #541 (line in Coconut source)
        _coconut_case_item_0 = ds  #541 (line in Coconut source)
        if _coconut.isinstance(p, _Empty) and _coconut.bool():  #541 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #541 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 0  #541 (line in Coconut source)
            _coconut_case_p_27 = p  #541 (line in Coconut source)
            return _coconut_case_p_27  #541 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ds,)))  #542 (line in Coconut source)
        _coconut_case_item_1 = ds  #542 (line in Coconut source)
        if _coconut.isinstance(p, _Empty) and _coconut.bool():  #542 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #542 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #542 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #542 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _Empty)  #542 (line in Coconut source)
            _coconut_case_p_28 = p  #542 (line in Coconut source)
            _coconut_case_ds_0 = _coconut.tuple(_coconut_case_item_1)[1:]  #542 (line in Coconut source)
            return _fill_nb(g, _coconut_case_p_28, k, _coconut_case_ds_0)  #542 (line in Coconut source)
        if _coconut.isinstance(p, _Empty):  #543 (line in Coconut source)
            _coconut_case_ds_1 = _coconut_sentinel  #543 (line in Coconut source)
            return _mk_union(  #543 (line in Coconut source)
                _nil_beside(  #544 (line in Coconut source)
                    g,  #545 (line in Coconut source)
                    _fill1(  #546 (line in Coconut source)
                        g, _elide_nest(_one_liner(_reduce(_coconut_case_ds_1[0]))), k - 1 if g else k, _coconut_case_ds_1[1:])),  #547 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _nil_above_nest(False, k, _fill(g, _coconut_case_ds_1)))))  #550 (line in Coconut source)
        return _fill1(g, p, k, ds)  #552 (line in Coconut source)


else:  #537 (line in Coconut source)
    @_coconut_tco  #537 (line in Coconut source)
    @_coconut_match_params('0 g, p, k, ds', {"g": 'bool', "p": 'Doc', "k": 'int', "ds": '_Docs', "return": 'Doc'})  #537 (line in Coconut source)
    def _fill_nb(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #537 (line in Coconut source)
        """_fill1, after some text."""  #537 (line in Coconut source)
        while True:  #537 (line in Coconut source)

            _coconut_match_check_12 = False  # type: _coconut.bool  #537 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #537 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #537 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #537 (line in Coconut source)
            if not _coconut_match_check_12:  #540 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #540 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #540 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #540 (line in Coconut source)
                    _coconut_match_temp_160 = _coconut_match_args[1]  #540 (line in Coconut source)
                    _coconut_match_temp_161 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #540 (line in Coconut source)
                    _coconut_match_temp_162 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #540 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_160, _Nest):  #540 (line in Coconut source)
                        _coconut_match_temp_163 = _coconut_match_temp_160 if _coconut_type(_coconut_match_temp_160) is _Nest and _coconut.len(_coconut_match_temp_160) == 2 else _coconut_match_data_fields(_coconut_match_temp_160, _Nest, '_Nest', 2)  #540 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_161  #540 (line in Coconut source)
                        _coconut_match_set_name_ds = _coconut_match_temp_162  #540 (line in Coconut source)
                        if _coconut_match_temp_163 is not None:  #540 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_163[1]  #540 (line in Coconut source)
                            if not _coconut_match_kwargs:  #540 (line in Coconut source)
                                _coconut_match_check_12 = True  #540 (line in Coconut source)
                if _coconut_match_check_12:  #540 (line in Coconut source)
                    g = _coconut_match_set_name_g  #540 (line in Coconut source)
                    p = _coconut_match_set_name_p  #540 (line in Coconut source)
                    k = _coconut_match_set_name_k  #540 (line in Coconut source)
                    ds = _coconut_match_set_name_ds  #540 (line in Coconut source)

                    try:  #540 (line in Coconut source)
                        _coconut_tre_check_0 = _fill_nb is _coconut_recursive_func_5  #540 (line in Coconut source)
                    except _coconut.NameError:  #540 (line in Coconut source)
                        _coconut_tre_check_0 = False  #540 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #540 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (g, _force(p), k, ds,), {}  #540 (line in Coconut source)
                        continue  #540 (line in Coconut source)
                    else:  #540 (line in Coconut source)
                        return _coconut_tail_call_of(_fill_nb)(g, _force(p), k, ds)  #540 (line in Coconut source)


            if not _coconut_match_check_12:  #541 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #541 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("p" not in _coconut_match_kwargs):  #541 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_args[1], _Empty):  #541 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_args[1]  #541 (line in Coconut source)
                        _coconut_match_temp_164 = _coconut_match_args[3]  #541 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_164, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_164, _coconut.list) or _coconut.isinstance(_coconut_match_temp_164, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_164, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_164) == 0):  #541 (line in Coconut source)
                            if not _coconut_match_kwargs:  #541 (line in Coconut source)
                                _coconut_match_check_12 = True  #541 (line in Coconut source)
                if _coconut_match_check_12:  #541 (line in Coconut source)
                    p = _coconut_match_set_name_p  #541 (line in Coconut source)
                    if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_164, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_164, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_164, _coconut.str_like_types)):  #541 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, p `isinstance` _Empty, _, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #541 (line in Coconut source)

                    return p  #541 (line in Coconut source)

            if not _coconut_match_check_12:  #542 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #542 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("g" not in _coconut_match_kwargs) and ("p" not in _coconut_match_kwargs) and ("k" not in _coconut_match_kwargs):  #542 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #542 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_args[2]  #542 (line in Coconut source)
                    _coconut_match_temp_165 = _coconut_match_args[3]  #542 (line in Coconut source)
                    if ((_coconut.isinstance)(_coconut_match_args[1], _Empty)) and ((_coconut.isinstance(_coconut_match_temp_165, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_165, _coconut.list) or _coconut.isinstance(_coconut_match_temp_165, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_165, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_165) >= 1):  #542 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_args[1]  #542 (line in Coconut source)
                        _coconut_match_temp_166 = _coconut_match_temp_165[0]  #542 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_166, _Empty):  #542 (line in Coconut source)
                            _coconut_match_temp_167 = _coconut_match_temp_166 if _coconut_type(_coconut_match_temp_166) is _Empty and _coconut.len(_coconut_match_temp_166) == 0 else _coconut_match_data_fields(_coconut_match_temp_166, _Empty, '_Empty', 0)  #542 (line in Coconut source)
                            _coconut_match_temp_168 = _coconut.tuple(_coconut_match_temp_165)[1:]  #542 (line in Coconut source)
                            if _coconut_match_temp_167 is not None:  #542 (line in Coconut source)
                                _coconut_match_set_name_ds = _coconut_match_temp_168  #542 (line in Coconut source)
                                if not _coconut_match_kwargs:  #542 (line in Coconut source)
                                    _coconut_match_check_12 = True  #542 (line in Coconut source)
                if _coconut_match_check_12:  #542 (line in Coconut source)
                    g = _coconut_match_set_name_g  #542 (line in Coconut source)
                    p = _coconut_match_set_name_p  #542 (line in Coconut source)
                    k = _coconut_match_set_name_k  #542 (line in Coconut source)
                    ds = _coconut_match_set_name_ds  #542 (line in Coconut source)
                    if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_165, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_165, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_165, _coconut.str_like_types)):  #542 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(g, p `isinstance` _Empty, k, (_Empty(),) + ds)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #542 (line in Coconut source)

                    try:  #542 (line in Coconut source)
                        _coconut_tre_check_0 = _fill_nb is _coconut_recursive_func_5  #542 (line in Coconut source)
                    except _coconut.NameError:  #542 (line in Coconut source)
                        _coconut_tre_check_0 = False  #542 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #542 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (g, p, k, ds,), {}  #542 (line in Coconut source)
                        continue  #542 (line in Coconut source)
                    else:  #542 (line in Coconut source)
                        return _coconut_tail_call_of(_fill_nb)(g, p, k, ds)  #542 (line in Coconut source)


            if not _coconut_match_check_12:  #543 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #543 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("g" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #543 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #543 (line in Coconut source)
                    _coconut_match_temp_169 = _coconut_match_args[1]  #543 (line in Coconut source)
                    _coconut_match_temp_170 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #543 (line in Coconut source)
                    _coconut_match_temp_171 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #543 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_169, _Empty):  #543 (line in Coconut source)
                        _coconut_match_temp_172 = _coconut_match_temp_169 if _coconut_type(_coconut_match_temp_169) is _Empty and _coconut.len(_coconut_match_temp_169) == 0 else _coconut_match_data_fields(_coconut_match_temp_169, _Empty, '_Empty', 0)  #543 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_170  #543 (line in Coconut source)
                        _coconut_match_set_name_ds = _coconut_match_temp_171  #543 (line in Coconut source)
                        if _coconut_match_temp_172 is not None:  #543 (line in Coconut source)
                            if not _coconut_match_kwargs:  #543 (line in Coconut source)
                                _coconut_match_check_12 = True  #543 (line in Coconut source)
                if _coconut_match_check_12:  #543 (line in Coconut source)
                    g = _coconut_match_set_name_g  #543 (line in Coconut source)
                    k = _coconut_match_set_name_k  #543 (line in Coconut source)
                    ds = _coconut_match_set_name_ds  #543 (line in Coconut source)

                    return _coconut_tail_call_of(_mk_union)(  #543 (line in Coconut source)
                        _nil_beside(  #544 (line in Coconut source)
                            g,  #545 (line in Coconut source)
                            _fill1(  #546 (line in Coconut source)
                                g, _elide_nest(_one_liner(_reduce(ds[0]))), k - 1 if g else k, ds[1:])),  #547 (line in Coconut source)
                        _Later(_coconut_implicit_lambda(lambda _=None: _nil_above_nest(False, k, _fill(g, ds)))))  #550 (line in Coconut source)

            if not _coconut_match_check_12:  #552 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #552 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ds" in _coconut_match_kwargs)):  #552 (line in Coconut source)
                    _coconut_match_temp_173 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #552 (line in Coconut source)
                    _coconut_match_temp_174 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #552 (line in Coconut source)
                    _coconut_match_temp_175 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #552 (line in Coconut source)
                    _coconut_match_temp_176 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ds")  #552 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_173  #552 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_174  #552 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_175  #552 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_176  #552 (line in Coconut source)
                    if not _coconut_match_kwargs:  #552 (line in Coconut source)
                        _coconut_match_check_12 = True  #552 (line in Coconut source)
                if _coconut_match_check_12:  #552 (line in Coconut source)
                    g = _coconut_match_set_name_g  #552 (line in Coconut source)
                    p = _coconut_match_set_name_p  #552 (line in Coconut source)
                    k = _coconut_match_set_name_k  #552 (line in Coconut source)
                    ds = _coconut_match_set_name_ds  #552 (line in Coconut source)

                    return _coconut_tail_call_of(_fill1)(g, p, k, ds)  #552 (line in Coconut source)



            if _coconut_match_check_12 is False:  #537 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _fill_nb', _coconut_match_args, _coconut_match_kwargs)  #537 (line in Coconut source)
            return None  #537 (line in Coconut source)

    _coconut_recursive_func_5 = _fill_nb  #537 (line in Coconut source)



if TYPE_CHECKING:  #555 (line in Coconut source)
    @_coconut_tco  #555 (line in Coconut source)
    def _elide_nest(d: Doc) -> Doc:  #555 (line in Coconut source)

        if _coconut.isinstance(d, _Nest):  #557 (line in Coconut source)
            _coconut_case_d_0 = d.nested  #557 (line in Coconut source)
            return _force(_coconut_case_d_0)  #557 (line in Coconut source)
        return d  #558 (line in Coconut source)


else:  #555 (line in Coconut source)
    @_coconut_tco  #555 (line in Coconut source)
    @_coconut_match_params('0 d', {"d": 'Doc', "return": 'Doc'})  #555 (line in Coconut source)
    def _elide_nest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #555 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #555 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #555 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #555 (line in Coconut source)
        if not _coconut_match_check_13:  #557 (line in Coconut source)
            if _coconut_match_args_len == 1:  #557 (line in Coconut source)
                _coconut_match_temp_177 = _coconut_match_args[0]  #557 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_177, _Nest):  #557 (line in Coconut source)
                    _coconut_match_temp_178 = _coconut_match_temp_177 if _coconut_type(_coconut_match_temp_177) is _Nest and _coconut.len(_coconut_match_temp_177) == 2 else _coconut_match_data_fields(_coconut_match_temp_177, _Nest, '_Nest', 2)  #557 (line in Coconut source)
                    if _coconut_match_temp_178 is not None:  #557 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_178[1]  #557 (line in Coconut source)
                        if not _coconut_match_kwargs:  #557 (line in Coconut source)
                            _coconut_match_check_13 = True  #557 (line in Coconut source)
            if _coconut_match_check_13:  #557 (line in Coconut source)
                d = _coconut_match_set_name_d  #557 (line in Coconut source)

                return _coconut_tail_call_of(_force)(d)  #557 (line in Coconut source)

        if not _coconut_match_check_13:  #558 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)):  #558 (line in Coconut source)
                _coconut_match_temp_179 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #558 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_179  #558 (line in Coconut source)
                if not _coconut_match_kwargs:  #558 (line in Coconut source)
                    _coconut_match_check_13 = True  #558 (line in Coconut source)
            if _coconut_match_check_13:  #558 (line in Coconut source)
                d = _coconut_match_set_name_d  #558 (line in Coconut source)

                return d  #558 (line in Coconut source)



        if _coconut_match_check_13 is False:  #555 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _elide_nest', _coconut_match_args, _coconut_match_kwargs)  #555 (line in Coconut source)




if TYPE_CHECKING:  #561 (line in Coconut source)
    @_coconut_tco  #561 (line in Coconut source)
    def _one_liner(d: Doc) -> Doc:  #561 (line in Coconut source)
        """Only the layouts of a document that are on one line."""  #561 (line in Coconut source)

        if _coconut.isinstance(d, _NilAbove):  #564 (line in Coconut source)
            return _NoDoc()  #564 (line in Coconut source)
        if _coconut.isinstance(d, _TextBeside):  #565 (line in Coconut source)
            s = d.details  #565 (line in Coconut source)
            size = d.size  #565 (line in Coconut source)
            _coconut_case_p_29 = d.rest  #565 (line in Coconut source)
            return _TextBeside(  #565 (line in Coconut source)
                s, size, _Later(_coconut_implicit_lambda(lambda _=None: _one_liner(_force(_coconut_case_p_29)))))  #566 (line in Coconut source)
        if _coconut.isinstance(d, _Nest):  #568 (line in Coconut source)
            k = d.k  #568 (line in Coconut source)
            _coconut_case_p_30 = d.nested  #568 (line in Coconut source)
            return _Nest(k, _Later(_coconut_implicit_lambda(lambda _=None: _one_liner(_force(_coconut_case_p_30)))))  #568 (line in Coconut source)
        if _coconut.isinstance(d, _Union):  #569 (line in Coconut source)
            _coconut_case_p_31 = d.wide  #569 (line in Coconut source)
            return _one_liner(_force(_coconut_case_p_31))  #569 (line in Coconut source)
        return d  #570 (line in Coconut source)


# Choosing a layout. _best gets rid of the _Unions, by picking the first
#  layout if its first line fits. width is how much space is left, and used is
#  how much of it the text on this line so far takes up (or None at the start
#  of a line).


else:  #561 (line in Coconut source)
    @_coconut_tco  #561 (line in Coconut source)
    @_coconut_match_params('0 d', {"d": 'Doc', "return": 'Doc'})  #561 (line in Coconut source)
    def _one_liner(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #561 (line in Coconut source)
        """Only the layouts of a document that are on one line."""  #561 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #561 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #561 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #561 (line in Coconut source)
        if not _coconut_match_check_14:  #564 (line in Coconut source)
            if _coconut_match_args_len == 1:  #564 (line in Coconut source)
                _coconut_match_temp_180 = _coconut_match_args[0]  #564 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_180, _NilAbove):  #564 (line in Coconut source)
                    _coconut_match_temp_181 = _coconut_match_temp_180 if _coconut_type(_coconut_match_temp_180) is _NilAbove and _coconut.len(_coconut_match_temp_180) == 1 else _coconut_match_data_fields(_coconut_match_temp_180, _NilAbove, '_NilAbove', 1)  #564 (line in Coconut source)
                    if _coconut_match_temp_181 is not None:  #564 (line in Coconut source)
                        if not _coconut_match_kwargs:  #564 (line in Coconut source)
                            _coconut_match_check_14 = True  #564 (line in Coconut source)
            if _coconut_match_check_14:  #564 (line in Coconut source)

                return _NoDoc()  #564 (line in Coconut source)

        if not _coconut_match_check_14:  #565 (line in Coconut source)
            if _coconut_match_args_len == 1:  #565 (line in Coconut source)
                _coconut_match_temp_182 = _coconut_match_args[0]  #565 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_182, _TextBeside):  #565 (line in Coconut source)
                    _coconut_match_temp_183 = _coconut_match_temp_182 if _coconut_type(_coconut_match_temp_182) is _TextBeside and _coconut.len(_coconut_match_temp_182) == 3 else _coconut_match_data_fields(_coconut_match_temp_182, _TextBeside, '_TextBeside', 3)  #565 (line in Coconut source)
                    if _coconut_match_temp_183 is not None:  #565 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_183[0]  #565 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_183[1]  #565 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_183[2]  #565 (line in Coconut source)
                        if not _coconut_match_kwargs:  #565 (line in Coconut source)
                            _coconut_match_check_14 = True  #565 (line in Coconut source)
            if _coconut_match_check_14:  #565 (line in Coconut source)
                s = _coconut_match_set_name_s  #565 (line in Coconut source)
                size = _coconut_match_set_name_size  #565 (line in Coconut source)
                p = _coconut_match_set_name_p  #565 (line in Coconut source)

                return _TextBeside(  #565 (line in Coconut source)
                    s, size, _Later(_coconut_implicit_lambda(lambda _=None: _one_liner(_force(p)))))  #566 (line in Coconut source)

        if not _coconut_match_check_14:  #568 (line in Coconut source)
            if _coconut_match_args_len == 1:  #568 (line in Coconut source)
                _coconut_match_temp_184 = _coconut_match_args[0]  #568 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_184, _Nest):  #568 (line in Coconut source)
                    _coconut_match_temp_185 = _coconut_match_temp_184 if _coconut_type(_coconut_match_temp_184) is _Nest and _coconut.len(_coconut_match_temp_184) == 2 else _coconut_match_data_fields(_coconut_match_temp_184, _Nest, '_Nest', 2)  #568 (line in Coconut source)
                    if _coconut_match_temp_185 is not None:  #568 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_185[0]  #568 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_185[1]  #568 (line in Coconut source)
                        if not _coconut_match_kwargs:  #568 (line in Coconut source)
                            _coconut_match_check_14 = True  #568 (line in Coconut source)
            if _coconut_match_check_14:  #568 (line in Coconut source)
                k = _coconut_match_set_name_k  #568 (line in Coconut source)
                p = _coconut_match_set_name_p  #568 (line in Coconut source)

                return _Nest(k, _Later(_coconut_implicit_lambda(lambda _=None: _one_liner(_force(p)))))  #568 (line in Coconut source)

        if not _coconut_match_check_14:  #569 (line in Coconut source)
            if _coconut_match_args_len == 1:  #569 (line in Coconut source)
                _coconut_match_temp_186 = _coconut_match_args[0]  #569 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_186, _Union):  #569 (line in Coconut source)
                    _coconut_match_temp_187 = _coconut_match_temp_186 if _coconut_type(_coconut_match_temp_186) is _Union and _coconut.len(_coconut_match_temp_186) == 2 else _coconut_match_data_fields(_coconut_match_temp_186, _Union, '_Union', 2)  #569 (line in Coconut source)
                    if _coconut_match_temp_187 is not None:  #569 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_187[0]  #569 (line in Coconut source)
                        if not _coconut_match_kwargs:  #569 (line in Coconut source)
                            _coconut_match_check_14 = True  #569 (line in Coconut source)
            if _coconut_match_check_14:  #569 (line in Coconut source)
                p = _coconut_match_set_name_p  #569 (line in Coconut source)

                return _coconut_tail_call_of(_one_liner)(_force(p))  #569 (line in Coconut source)

        if not _coconut_match_check_14:  #570 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)):  #570 (line in Coconut source)
                _coconut_match_temp_188 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #570 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_188  #570 (line in Coconut source)
                if not _coconut_match_kwargs:  #570 (line in Coconut source)
                    _coconut_match_check_14 = True  #570 (line in Coconut source)
            if _coconut_match_check_14:  #570 (line in Coconut source)
                d = _coconut_match_set_name_d  #570 (line in Coconut source)

                return d  #570 (line in Coconut source)









        if _coconut_match_check_14 is False:  #561 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _one_liner', _coconut_match_args, _coconut_match_kwargs)  #561 (line in Coconut source)




if TYPE_CHECKING:  #579 (line in Coconut source)
    @_coconut_tco  #579 (line in Coconut source)
    def _best(ribbon: int, width: float, used: _coconut.typing.Optional[int], d: Doc) -> Doc:  #579 (line in Coconut source)

        if _coconut.isinstance(d, _NilAbove):  #581 (line in Coconut source)
            _coconut_case_p_32 = d.below  #581 (line in Coconut source)
            _coconut_case_r_0 = ribbon  #581 (line in Coconut source)
            _coconut_case_w_0 = width  #581 (line in Coconut source)
            return _NilAbove(  #581 (line in Coconut source)
                _Later(_coconut_implicit_lambda(lambda _=None: _best(_coconut_case_r_0, _coconut_case_w_0 - ((0 if used is None else used)), None, _force(_coconut_case_p_32)))))  #582 (line in Coconut source)
        if _coconut.isinstance(d, _TextBeside):  #584 (line in Coconut source)
            s = d.details  #584 (line in Coconut source)
            size = d.size  #584 (line in Coconut source)
            _coconut_case_p_33 = d.rest  #584 (line in Coconut source)
            _coconut_case_r_1 = ribbon  #584 (line in Coconut source)
            _coconut_case_w_1 = width  #584 (line in Coconut source)
            return _TextBeside(s, size, _Later(_coconut_implicit_lambda(lambda _=None: _best(_coconut_case_r_1, _coconut_case_w_1, ((0 if used is None else used)) + size, _force(_coconut_case_p_33)))))  #585 (line in Coconut source)
        if used is None and _coconut.isinstance(d, _Nest):  #586 (line in Coconut source)
            k = d.k  #586 (line in Coconut source)
            _coconut_case_p_34 = d.nested  #586 (line in Coconut source)
            _coconut_case_r_2 = ribbon  #586 (line in Coconut source)
            _coconut_case_w_2 = width  #586 (line in Coconut source)
            return _Nest(k, _Later(_coconut_implicit_lambda(lambda _=None: _best(_coconut_case_r_2, _coconut_case_w_2 - k, None, _force(_coconut_case_p_34)))))  #586 (line in Coconut source)
        if _coconut.isinstance(d, _Nest):  #587 (line in Coconut source)
            _coconut_case_used_0 = _coconut_sentinel  #587 (line in Coconut source)
            _coconut_case_p_35 = d.nested  #587 (line in Coconut source)
            _coconut_case_r_3 = ribbon  #587 (line in Coconut source)
            _coconut_case_w_3 = width  #587 (line in Coconut source)
            return _best(_coconut_case_r_3, _coconut_case_w_3, _coconut_case_used_0, _force(_coconut_case_p_35))  #587 (line in Coconut source)
        if _coconut.isinstance(d, _Union):  #588 (line in Coconut source)
            _coconut_case_p_36 = d.wide  #590 (line in Coconut source)
            q = d.narrow  #590 (line in Coconut source)
            _coconut_case_r_4 = ribbon  #590 (line in Coconut source)
            _coconut_case_w_4 = width  #590 (line in Coconut source)
            _coconut_where_wide_0 = _best(_coconut_case_r_4, _coconut_case_w_4, used, _force(_coconut_case_p_36))  #593 (line in Coconut source)
            return (_coconut_where_wide_0 if _fits(min(_coconut_case_w_4, _coconut_case_r_4) - ((0 if used is None else used)), _coconut_where_wide_0)  #590 (line in Coconut source)
                else _best(_coconut_case_r_4, _coconut_case_w_4, used, _force(q)))  #591 (line in Coconut source)

        return d  #594 (line in Coconut source)


else:  #579 (line in Coconut source)
    @_coconut_tco  #579 (line in Coconut source)
    @_coconut_match_params('2 ribbon, width, used, d', {"ribbon": 'int', "width": 'float', "used": '_coconut.typing.Optional[int]', "d": 'Doc', "return": 'Doc'})  #579 (line in Coconut source)
    def _best(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #579 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #579 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #579 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #579 (line in Coconut source)
        if not _coconut_match_check_15:  #581 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("r" not in _coconut_match_kwargs) and ("w" not in _coconut_match_kwargs) and ("used" not in _coconut_match_kwargs):  #581 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_args[0]  #581 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[1]  #581 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_args[2]  #581 (line in Coconut source)
                _coconut_match_temp_189 = _coconut_match_args[3]  #581 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_189, _NilAbove):  #581 (line in Coconut source)
                    _coconut_match_temp_190 = _coconut_match_temp_189 if _coconut_type(_coconut_match_temp_189) is _NilAbove and _coconut.len(_coconut_match_temp_189) == 1 else _coconut_match_data_fields(_coconut_match_temp_189, _NilAbove, '_NilAbove', 1)  #581 (line in Coconut source)
                    if _coconut_match_temp_190 is not None:  #581 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_190[0]  #581 (line in Coconut source)
                        if not _coconut_match_kwargs:  #581 (line in Coconut source)
                            _coconut_match_check_15 = True  #581 (line in Coconut source)
            if _coconut_match_check_15:  #581 (line in Coconut source)
                r = _coconut_match_set_name_r  #581 (line in Coconut source)
                w = _coconut_match_set_name_w  #581 (line in Coconut source)
                used = _coconut_match_set_name_used  #581 (line in Coconut source)
                p = _coconut_match_set_name_p  #581 (line in Coconut source)

                return _NilAbove(  #581 (line in Coconut source)
                    _Later(_coconut_implicit_lambda(lambda _=None: _best(r, w - ((0 if used is None else used)), None, _force(p)))))  #582 (line in Coconut source)

        if not _coconut_match_check_15:  #584 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("r" not in _coconut_match_kwargs) and ("w" not in _coconut_match_kwargs) and ("used" not in _coconut_match_kwargs):  #584 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_args[0]  #584 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[1]  #584 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_args[2]  #584 (line in Coconut source)
                _coconut_match_temp_191 = _coconut_match_args[3]  #584 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_191, _TextBeside):  #584 (line in Coconut source)
                    _coconut_match_temp_192 = _coconut_match_temp_191 if _coconut_type(_coconut_match_temp_191) is _TextBeside and _coconut.len(_coconut_match_temp_191) == 3 else _coconut_match_data_fields(_coconut_match_temp_191, _TextBeside, '_TextBeside', 3)  #584 (line in Coconut source)
                    if _coconut_match_temp_192 is not None:  #584 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_192[0]  #584 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_192[1]  #584 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_192[2]  #584 (line in Coconut source)
                        if not _coconut_match_kwargs:  #584 (line in Coconut source)
                            _coconut_match_check_15 = True  #584 (line in Coconut source)
            if _coconut_match_check_15:  #584 (line in Coconut source)
                r = _coconut_match_set_name_r  #584 (line in Coconut source)
                w = _coconut_match_set_name_w  #584 (line in Coconut source)
                used = _coconut_match_set_name_used  #584 (line in Coconut source)
                s = _coconut_match_set_name_s  #584 (line in Coconut source)
                size = _coconut_match_set_name_size  #584 (line in Coconut source)
                p = _coconut_match_set_name_p  #584 (line in Coconut source)

                return _TextBeside(s, size, _Later(_coconut_implicit_lambda(lambda _=None: _best(r, w, ((0 if used is None else used)) + size, _force(p)))))  #585 (line in Coconut source)

        if not _coconut_match_check_15:  #586 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("r" not in _coconut_match_kwargs) and ("w" not in _coconut_match_kwargs):  #586 (line in Coconut source)
                if _coconut_match_args[2] is None:  #586 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_args[0]  #586 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_args[1]  #586 (line in Coconut source)
                    _coconut_match_temp_193 = _coconut_match_args[3]  #586 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_193, _Nest):  #586 (line in Coconut source)
                        _coconut_match_temp_194 = _coconut_match_temp_193 if _coconut_type(_coconut_match_temp_193) is _Nest and _coconut.len(_coconut_match_temp_193) == 2 else _coconut_match_data_fields(_coconut_match_temp_193, _Nest, '_Nest', 2)  #586 (line in Coconut source)
                        if _coconut_match_temp_194 is not None:  #586 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_194[0]  #586 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_194[1]  #586 (line in Coconut source)
                            if not _coconut_match_kwargs:  #586 (line in Coconut source)
                                _coconut_match_check_15 = True  #586 (line in Coconut source)
            if _coconut_match_check_15:  #586 (line in Coconut source)
                r = _coconut_match_set_name_r  #586 (line in Coconut source)
                w = _coconut_match_set_name_w  #586 (line in Coconut source)
                k = _coconut_match_set_name_k  #586 (line in Coconut source)
                p = _coconut_match_set_name_p  #586 (line in Coconut source)

                return _Nest(k, _Later(_coconut_implicit_lambda(lambda _=None: _best(r, w - k, None, _force(p)))))  #586 (line in Coconut source)

        if not _coconut_match_check_15:  #587 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("r" not in _coconut_match_kwargs) and ("w" not in _coconut_match_kwargs) and ("used" not in _coconut_match_kwargs):  #587 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_args[0]  #587 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[1]  #587 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_args[2]  #587 (line in Coconut source)
                _coconut_match_temp_195 = _coconut_match_args[3]  #587 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_195, _Nest):  #587 (line in Coconut source)
                    _coconut_match_temp_196 = _coconut_match_temp_195 if _coconut_type(_coconut_match_temp_195) is _Nest and _coconut.len(_coconut_match_temp_195) == 2 else _coconut_match_data_fields(_coconut_match_temp_195, _Nest, '_Nest', 2)  #587 (line in Coconut source)
                    if _coconut_match_temp_196 is not None:  #587 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_196[1]  #587 (line in Coconut source)
                        if not _coconut_match_kwargs:  #587 (line in Coconut source)
                            _coconut_match_check_15 = True  #587 (line in Coconut source)
            if _coconut_match_check_15:  #587 (line in Coconut source)
                r = _coconut_match_set_name_r  #587 (line in Coconut source)
                w = _coconut_match_set_name_w  #587 (line in Coconut source)
                used = _coconut_match_set_name_used  #587 (line in Coconut source)
                p = _coconut_match_set_name_p  #587 (line in Coconut source)

                return _coconut_tail_call_of(_best)(r, w, used, _force(p))  #587 (line in Coconut source)

        if not _coconut_match_check_15:  #588 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("r" not in _coconut_match_kwargs) and ("w" not in _coconut_match_kwargs) and ("used" not in _coconut_match_kwargs):  #588 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_args[0]  #588 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[1]  #588 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_args[2]  #588 (line in Coconut source)
                _coconut_match_temp_197 = _coconut_match_args[3]  #588 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_197, _Union):  #588 (line in Coconut source)
                    _coconut_match_temp_198 = _coconut_match_temp_197 if _coconut_type(_coconut_match_temp_197) is _Union and _coconut.len(_coconut_match_temp_197) == 2 else _coconut_match_data_fields(_coconut_match_temp_197, _Union, '_Union', 2)  #588 (line in Coconut source)
                    if _coconut_match_temp_198 is not None:  #588 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_198[0]  #588 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_198[1]  #588 (line in Coconut source)
                        if not _coconut_match_kwargs:  #588 (line in Coconut source)
                            _coconut_match_check_15 = True  #588 (line in Coconut source)
            if _coconut_match_check_15:  #588 (line in Coconut source)
                r = _coconut_match_set_name_r  #588 (line in Coconut source)
                w = _coconut_match_set_name_w  #588 (line in Coconut source)
                used = _coconut_match_set_name_used  #588 (line in Coconut source)
                p = _coconut_match_set_name_p  #588 (line in Coconut source)
                q = _coconut_match_set_name_q  #588 (line in Coconut source)

                _coconut_where_wide_0 = _best(r, w, used, _force(p))  #593 (line in Coconut source)
                if _fits(min(w, r) - ((0 if used is None else used)), _coconut_where_wide_0):  #590 (line in Coconut source)
                    return _coconut_where_wide_0  #590 (line in Coconut source)
                return _coconut_tail_call_of(_best)(r, w, used, _force(q))  #591 (line in Coconut source)


        if not _coconut_match_check_15:  #594 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("d" in _coconut_match_kwargs)):  #594 (line in Coconut source)
                _coconut_match_temp_199 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("d")  #594 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_199  #594 (line in Coconut source)
                if not _coconut_match_kwargs:  #594 (line in Coconut source)
                    _coconut_match_check_15 = True  #594 (line in Coconut source)
            if _coconut_match_check_15:  #594 (line in Coconut source)
                d = _coconut_match_set_name_d  #594 (line in Coconut source)

                return d  #594 (line in Coconut source)



        if _coconut_match_check_15 is False:  #579 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _best', _coconut_match_args, _coconut_match_kwargs)  #579 (line in Coconut source)




if TYPE_CHECKING:  #597 (line in Coconut source)
    @_coconut_tco  #597 (line in Coconut source)
    def _fits(n: float, d: Doc) -> bool:  #597 (line in Coconut source)
        """Whether the first line of a document fits in n characters."""  #597 (line in Coconut source)

        if n < 0 or (_coconut.isinstance)(d, _NoDoc):  #600 (line in Coconut source)
            return False  #600 (line in Coconut source)
        if _coconut.isinstance(d, _TextBeside):  #601 (line in Coconut source)
            p = _coconut_sentinel  #601 (line in Coconut source)
            size = d.size  #601 (line in Coconut source)
            return _fits(n - size, _force(p))  #601 (line in Coconut source)
        return True  #602 (line in Coconut source)


else:  #597 (line in Coconut source)
    @_coconut_tco  #597 (line in Coconut source)
    @_coconut_match_params('0 n, d', {"n": 'float', "d": 'Doc', "return": 'bool'})  #597 (line in Coconut source)
    def _fits(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #597 (line in Coconut source)
        """Whether the first line of a document fits in n characters."""  #597 (line in Coconut source)
        while True:  #597 (line in Coconut source)

            _coconut_match_check_16 = False  # type: _coconut.bool  #597 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #597 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #597 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #597 (line in Coconut source)
            if not _coconut_match_check_16:  #600 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #600 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #600 (line in Coconut source)
                    _coconut_match_temp_200 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #600 (line in Coconut source)
                    _coconut_match_temp_201 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #600 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_200  #600 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_201  #600 (line in Coconut source)
                    if not _coconut_match_kwargs:  #600 (line in Coconut source)
                        _coconut_match_check_16 = True  #600 (line in Coconut source)
                if _coconut_match_check_16:  #600 (line in Coconut source)
                    n = _coconut_match_set_name_n  #600 (line in Coconut source)
                    d = _coconut_match_set_name_d  #600 (line in Coconut source)
                    if n < 0 or (_coconut.isinstance)(d, _NoDoc):  #600 (line in Coconut source)

                        return False  #600 (line in Coconut source)
                    else:  #600 (line in Coconut source)
                        _coconut_match_check_16 = False  #600 (line in Coconut source)

            if not _coconut_match_check_16:  #601 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #601 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #601 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[0]  #601 (line in Coconut source)
                    _coconut_match_temp_202 = _coconut_match_args[1]  #601 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_202, _TextBeside):  #601 (line in Coconut source)
                        _coconut_match_temp_203 = _coconut_match_temp_202 if _coconut_type(_coconut_match_temp_202) is _TextBeside and _coconut.len(_coconut_match_temp_202) == 3 else _coconut_match_data_fields(_coconut_match_temp_202, _TextBeside, '_TextBeside', 3)  #601 (line in Coconut source)
                        if _coconut_match_temp_203 is not None:  #601 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_203[1]  #601 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_203[2]  #601 (line in Coconut source)
                            if not _coconut_match_kwargs:  #601 (line in Coconut source)
                                _coconut_match_check_16 = True  #601 (line in Coconut source)
                if _coconut_match_check_16:  #601 (line in Coconut source)
                    n = _coconut_match_set_name_n  #601 (line in Coconut source)
                    size = _coconut_match_set_name_size  #601 (line in Coconut source)
                    p = _coconut_match_set_name_p  #601 (line in Coconut source)

                    try:  #601 (line in Coconut source)
                        _coconut_tre_check_0 = _fits is _coconut_recursive_func_6  #601 (line in Coconut source)
                    except _coconut.NameError:  #601 (line in Coconut source)
                        _coconut_tre_check_0 = False  #601 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #601 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (n - size, _force(p),), {}  #601 (line in Coconut source)
                        continue  #601 (line in Coconut source)
                    else:  #601 (line in Coconut source)
                        return _coconut_tail_call_of(_fits)(n - size, _force(p))  #601 (line in Coconut source)


            if not _coconut_match_check_16:  #602 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #602 (line in Coconut source)
                if _coconut_match_args_len == 2:  #602 (line in Coconut source)
                    if not _coconut_match_kwargs:  #602 (line in Coconut source)
                        _coconut_match_check_16 = True  #602 (line in Coconut source)
                if _coconut_match_check_16:  #602 (line in Coconut source)

                    return True  #602 (line in Coconut source)



            if _coconut_match_check_16 is False:  #597 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _fits', _coconut_match_args, _coconut_match_kwargs)  #597 (line in Coconut source)
            return None  #597 (line in Coconut source)

    _coconut_recursive_func_6 = _fits  #597 (line in Coconut source)



if TYPE_CHECKING:  #605 (line in Coconut source)
    @_coconut_tco  #605 (line in Coconut source)
    def _non_empty_set(d: Doc) -> bool:  #605 (line in Coconut source)
        """Whether a document has any layouts."""  #605 (line in Coconut source)

        if _coconut.isinstance(d, _NoDoc):  #608 (line in Coconut source)
            return False  #608 (line in Coconut source)
        if _coconut.isinstance(d, _TextBeside):  #609 (line in Coconut source)
            _coconut_case_p_37 = d.rest  #609 (line in Coconut source)
            return _non_empty_set(_force(_coconut_case_p_37))  #609 (line in Coconut source)
        if _coconut.isinstance(d, _Nest):  #610 (line in Coconut source)
            _coconut_case_p_38 = d.nested  #610 (line in Coconut source)
            return _non_empty_set(_force(_coconut_case_p_38))  #610 (line in Coconut source)
        return True  #611 (line in Coconut source)


# Rendering:


else:  #605 (line in Coconut source)
    @_coconut_tco  #605 (line in Coconut source)
    @_coconut_match_params('1 d', {"d": 'Doc', "return": 'bool'})  #605 (line in Coconut source)
    def _non_empty_set(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #605 (line in Coconut source)
        """Whether a document has any layouts."""  #605 (line in Coconut source)
        while True:  #605 (line in Coconut source)

            _coconut_match_check_17 = False  # type: _coconut.bool  #605 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #605 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #605 (line in Coconut source)
            if not _coconut_match_check_17:  #608 (line in Coconut source)
                if _coconut_match_args_len == 1:  #608 (line in Coconut source)
                    _coconut_match_temp_204 = _coconut_match_args[0]  #608 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_204, _NoDoc):  #608 (line in Coconut source)
                        _coconut_match_temp_205 = _coconut_match_temp_204 if _coconut_type(_coconut_match_temp_204) is _NoDoc and _coconut.len(_coconut_match_temp_204) == 0 else _coconut_match_data_fields(_coconut_match_temp_204, _NoDoc, '_NoDoc', 0)  #608 (line in Coconut source)
                        if _coconut_match_temp_205 is not None:  #608 (line in Coconut source)
                            if not _coconut_match_kwargs:  #608 (line in Coconut source)
                                _coconut_match_check_17 = True  #608 (line in Coconut source)
                if _coconut_match_check_17:  #608 (line in Coconut source)

                    return False  #608 (line in Coconut source)

            if not _coconut_match_check_17:  #609 (line in Coconut source)
                if _coconut_match_args_len == 1:  #609 (line in Coconut source)
                    _coconut_match_temp_206 = _coconut_match_args[0]  #609 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_206, _TextBeside):  #609 (line in Coconut source)
                        _coconut_match_temp_207 = _coconut_match_temp_206 if _coconut_type(_coconut_match_temp_206) is _TextBeside and _coconut.len(_coconut_match_temp_206) == 3 else _coconut_match_data_fields(_coconut_match_temp_206, _TextBeside, '_TextBeside', 3)  #609 (line in Coconut source)
                        if _coconut_match_temp_207 is not None:  #609 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_207[2]  #609 (line in Coconut source)
                            if not _coconut_match_kwargs:  #609 (line in Coconut source)
                                _coconut_match_check_17 = True  #609 (line in Coconut source)
                if _coconut_match_check_17:  #609 (line in Coconut source)
                    p = _coconut_match_set_name_p  #609 (line in Coconut source)

                    try:  #609 (line in Coconut source)
                        _coconut_tre_check_0 = _non_empty_set is _coconut_recursive_func_7  #609 (line in Coconut source)
                    except _coconut.NameError:  #609 (line in Coconut source)
                        _coconut_tre_check_0 = False  #609 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #609 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (_force(p),), {}  #609 (line in Coconut source)
                        continue  #609 (line in Coconut source)
                    else:  #609 (line in Coconut source)
                        return _coconut_tail_call_of(_non_empty_set)(_force(p))  #609 (line in Coconut source)


            if not _coconut_match_check_17:  #610 (line in Coconut source)
                if _coconut_match_args_len == 1:  #610 (line in Coconut source)
                    _coconut_match_temp_208 = _coconut_match_args[0]  #610 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_208, _Nest):  #610 (line in Coconut source)
                        _coconut_match_temp_209 = _coconut_match_temp_208 if _coconut_type(_coconut_match_temp_208) is _Nest and _coconut.len(_coconut_match_temp_208) == 2 else _coconut_match_data_fields(_coconut_match_temp_208, _Nest, '_Nest', 2)  #610 (line in Coconut source)
                        if _coconut_match_temp_209 is not None:  #610 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_209[1]  #610 (line in Coconut source)
                            if not _coconut_match_kwargs:  #610 (line in Coconut source)
                                _coconut_match_check_17 = True  #610 (line in Coconut source)
                if _coconut_match_check_17:  #610 (line in Coconut source)
                    p = _coconut_match_set_name_p  #610 (line in Coconut source)

                    try:  #610 (line in Coconut source)
                        _coconut_tre_check_0 = _non_empty_set is _coconut_recursive_func_7  #610 (line in Coconut source)
                    except _coconut.NameError:  #610 (line in Coconut source)
                        _coconut_tre_check_0 = False  #610 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #610 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (_force(p),), {}  #610 (line in Coconut source)
                        continue  #610 (line in Coconut source)
                    else:  #610 (line in Coconut source)
                        return _coconut_tail_call_of(_non_empty_set)(_force(p))  #610 (line in Coconut source)


            if not _coconut_match_check_17:  #611 (line in Coconut source)
                if _coconut_match_args_len == 1:  #611 (line in Coconut source)
                    if not _coconut_match_kwargs:  #611 (line in Coconut source)
                        _coconut_match_check_17 = True  #611 (line in Coconut source)
                if _coconut_match_check_17:  #611 (line in Coconut source)

                    return True  #611 (line in Coconut source)






            if _coconut_match_check_17 is False:  #605 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _non_empty_set', _coconut_match_args, _coconut_match_kwargs)  #605 (line in Coconut source)
            return None  #605 (line in Coconut source)

    _coconut_recursive_func_7 = _non_empty_set  #605 (line in Coconut source)



@deriving(Enum, Bounded, Read)  #617 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Mode'))  #618 (line in Coconut source)
class _coconut_union_Mode(_coconut.union_base):  #618 (line in Coconut source)
    """
    data Mode = PageMode | ZigZagMode | LeftMode | OneLineMode
    -- how to lay out a document: PageMode is the normal way, ZigZagMode moves
    --  text that's indented too far back to the left, between lines of
    --  slashes, LeftMode leaves out all indentation, and OneLineMode puts
    --  everything on one line
    """  #625 (line in Coconut source)
    __slots__ = ()  #618 (line in Coconut source)
    if TYPE_CHECKING:  #618 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PageMode], _coconut.typing.Type[ZigZagMode], _coconut.typing.Type[LeftMode], _coconut.typing.Type[OneLineMode]], ...]]'  #618 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Mode]]'  #618 (line in Coconut source)
    else:  #618 (line in Coconut source)
        _coconut_union_variants = ('PageMode', 'ZigZagMode', 'LeftMode', 'OneLineMode')  #618 (line in Coconut source)
class PageMode(_coconut_union_Mode, _coconut.collections.namedtuple("PageMode", ()), _coconut.union_variant):  #626 (line in Coconut source)
    __slots__ = ()  #626 (line in Coconut source)
    _coconut_is_data = True  #626 (line in Coconut source)
    __match_args__ = ()  #626 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #626 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #626 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #626 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #626 (line in Coconut source)
    def __eq__(self, other):  #626 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #626 (line in Coconut source)
    def __hash__(self):  #626 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #626 (line in Coconut source)
    if not TYPE_CHECKING:  #626 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #626 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #626 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #626 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #626 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #626 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #626 (line in Coconut source)

class ZigZagMode(_coconut_union_Mode, _coconut.collections.namedtuple("ZigZagMode", ()), _coconut.union_variant):  #627 (line in Coconut source)
    __slots__ = ()  #627 (line in Coconut source)
    _coconut_is_data = True  #627 (line in Coconut source)
    __match_args__ = ()  #627 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #627 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #627 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #627 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #627 (line in Coconut source)
    def __eq__(self, other):  #627 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #627 (line in Coconut source)
    def __hash__(self):  #627 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #627 (line in Coconut source)
    if not TYPE_CHECKING:  #627 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #627 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #627 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #627 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #627 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #627 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #627 (line in Coconut source)

class LeftMode(_coconut_union_Mode, _coconut.collections.namedtuple("LeftMode", ()), _coconut.union_variant):  #628 (line in Coconut source)
    __slots__ = ()  #628 (line in Coconut source)
    _coconut_is_data = True  #628 (line in Coconut source)
    __match_args__ = ()  #628 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #628 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #628 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #628 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #628 (line in Coconut source)
    def __eq__(self, other):  #628 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #628 (line in Coconut source)
    def __hash__(self):  #628 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #628 (line in Coconut source)
    if not TYPE_CHECKING:  #628 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #628 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #628 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #628 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #628 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #628 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #628 (line in Coconut source)

class OneLineMode(_coconut_union_Mode, _coconut.collections.namedtuple("OneLineMode", ()), _coconut.union_variant):  #629 (line in Coconut source)
    __slots__ = ()  #629 (line in Coconut source)
    _coconut_is_data = True  #629 (line in Coconut source)
    __match_args__ = ()  #629 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #629 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #629 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #629 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #629 (line in Coconut source)
    def __eq__(self, other):  #629 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #629 (line in Coconut source)
    def __hash__(self):  #629 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #629 (line in Coconut source)
    if not TYPE_CHECKING:  #629 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #629 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #629 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #629 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #629 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #629 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #629 (line in Coconut source)



if TYPE_CHECKING:  #618 (line in Coconut source)
    Mode: _coconut.typing.TypeAlias = PageMode | ZigZagMode | LeftMode | OneLineMode  #618 (line in Coconut source)
else:  #618 (line in Coconut source)
    _coconut_union_Mode.__union_variants__ = (PageMode, ZigZagMode, LeftMode, OneLineMode)  #618 (line in Coconut source)
    _coconut_union_Mode.__union__ = _coconut_union_Mode  #618 (line in Coconut source)
    Mode = _coconut_union_Mode  #618 (line in Coconut source)

class Style(_coconut.NamedTuple("Style", [("mode", 'Mode'), ("lineLength", 'int'), ("ribbonsPerLine", 'float')])):  #632 (line in Coconut source)
    """
    data Style = Style {mode :: Mode, lineLength :: Int, ribbonsPerLine :: Float}
    -- ribbonsPerLine is the ratio of lineLength to how much of it can be text
    --  rather than indentation
    """  #637 (line in Coconut source)


    __slots__ = ()  #632 (line in Coconut source)
    _coconut_is_data = True  #632 (line in Coconut source)
    __match_args__ = ('mode', 'lineLength', 'ribbonsPerLine')  #632 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #632 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #632 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #632 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #632 (line in Coconut source)
    def __eq__(self, other):  #632 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #632 (line in Coconut source)
    def __hash__(self):  #632 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #632 (line in Coconut source)
    if not TYPE_CHECKING:  #632 (line in Coconut source)
        mode: Mode  #632 (line in Coconut source)
        lineLength: int  #632 (line in Coconut source)
        ribbonsPerLine: float  #632 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #632 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #632 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #632 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #632 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #632 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mode, lineLength, ribbonsPerLine,) = _coconut.data_field_getters(3)  #632 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #632 (line in Coconut source)
    def __new__(cls, mode: Mode=PageMode(), lineLength: int=100, ribbonsPerLine: float=1.5):  #632 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (mode, lineLength, ribbonsPerLine))  #632 (line in Coconut source)
    if not TYPE_CHECKING:  #632 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #632 (line in Coconut source)
        _field_defaults = {"mode": __new__.__defaults__[0], "lineLength": __new__.__defaults__[1], "ribbonsPerLine": __new__.__defaults__[2]}  #632 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mode', 'lineLength', 'ribbonsPerLine'))  #632 (line in Coconut source)

mode = ((lambda _coconut_obj: _coconut_obj.mode) if TYPE_CHECKING else _coconut.operator.attrgetter("mode"))  #640 (line in Coconut source)
lineLength = ((lambda _coconut_obj: _coconut_obj.lineLength) if TYPE_CHECKING else _coconut.operator.attrgetter("lineLength"))  #641 (line in Coconut source)
ribbonsPerLine = ((lambda _coconut_obj: _coconut_obj.ribbonsPerLine) if TYPE_CHECKING else _coconut.operator.attrgetter("ribbonsPerLine"))  #642 (line in Coconut source)

#: style :: Style
#: -- PageMode, with lines of 100 characters and 1.5 ribbons on each
style: Style = Style()  #646 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #646 (line in Coconut source)


if TYPE_CHECKING:  # a linked list, (last piece, the ones before it) or None  #649 (line in Coconut source)
    _Pieces = _coconut.TypeAliasType("_Pieces", 'T.Any')  # type: _coconut.typing.TypeAlias  # a linked list, (last piece, the ones before it) or None  #649 (line in Coconut source)
else:  # a linked list, (last piece, the ones before it) or None  #649 (line in Coconut source)
    _Pieces = _coconut_type_alias('_Pieces', 'T.Any', _coconut.globals())  # a linked list, (last piece, the ones before it) or None  #649 (line in Coconut source)



@_coconut_tco  #652 (line in Coconut source)
def _lay_easily(newline: TextDetails, one_line: bool, d: Doc, done: _Pieces) -> _Pieces:  #652 (line in Coconut source)
    """Adds the pieces of a document's simplest layout, without any indentation, to done."""  #653 (line in Coconut source)
    while True:  #652 (line in Coconut source)
        _coconut_case_match_to_0 = d  #653 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #655 (line in Coconut source)
        if TYPE_CHECKING:  #655 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #655 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #655 (line in Coconut source)
            _coconut_match_set_name_q = _coconut.unmatched  #655 (line in Coconut source)
            p = _coconut.unmatched  #655 (line in Coconut source)
            q = _coconut.unmatched  #655 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Union):  #655 (line in Coconut source)
            _coconut_match_temp_210 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Union and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Union, '_Union', 2)  #655 (line in Coconut source)
            if _coconut_match_temp_210 is not None:  #655 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_210[0]  #655 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_210[1]  #655 (line in Coconut source)
                _coconut_case_match_check_0 = True  #655 (line in Coconut source)
        if _coconut_case_match_check_0:  #655 (line in Coconut source)
            p = _coconut_match_set_name_p  #655 (line in Coconut source)
            q = _coconut_match_set_name_q  #655 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #655 (line in Coconut source)
            # (on one line, the last layout is the one with the fewest spaces in it)
            choice = q if one_line or not _non_empty_set(_force(p)) else p  #657 (line in Coconut source)
            try:  #658 (line in Coconut source)
                _coconut_tre_check_0 = _lay_easily is _coconut_recursive_func_8  #658 (line in Coconut source)
            except _coconut.NameError:  #658 (line in Coconut source)
                _coconut_tre_check_0 = False  #658 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #658 (line in Coconut source)
                (newline, one_line, d, done,) = (newline, one_line, _force(choice), done,)  #658 (line in Coconut source)
                continue  #658 (line in Coconut source)
            else:  #658 (line in Coconut source)
                return _coconut_tail_call_of(_lay_easily)(newline, one_line, _force(choice), done)  #658 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #659 (line in Coconut source)
            if TYPE_CHECKING:  #659 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #659 (line in Coconut source)
                _coconut_match_set_name_p = _coconut.unmatched  #659 (line in Coconut source)
                p = _coconut.unmatched  #659 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Nest):  #659 (line in Coconut source)
                _coconut_match_temp_211 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Nest and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Nest, '_Nest', 2)  #659 (line in Coconut source)
                if _coconut_match_temp_211 is not None:  #659 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_211[1]  #659 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #659 (line in Coconut source)
            if _coconut_case_match_check_0:  #659 (line in Coconut source)
                p = _coconut_match_set_name_p  #659 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #659 (line in Coconut source)
                try:  #660 (line in Coconut source)
                    _coconut_tre_check_0 = _lay_easily is _coconut_recursive_func_8  #660 (line in Coconut source)
                except _coconut.NameError:  #660 (line in Coconut source)
                    _coconut_tre_check_0 = False  #660 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #660 (line in Coconut source)
                    (newline, one_line, d, done,) = (newline, one_line, _force(p), done,)  #660 (line in Coconut source)
                    continue  #660 (line in Coconut source)
                else:  #660 (line in Coconut source)
                    return _coconut_tail_call_of(_lay_easily)(newline, one_line, _force(p), done)  #660 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #661 (line in Coconut source)
            if TYPE_CHECKING:  #661 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #661 (line in Coconut source)
                _coconut_match_set_name_p = _coconut.unmatched  #661 (line in Coconut source)
                p = _coconut.unmatched  #661 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _NilAbove):  #661 (line in Coconut source)
                _coconut_match_temp_212 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _NilAbove and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _NilAbove, '_NilAbove', 1)  #661 (line in Coconut source)
                if _coconut_match_temp_212 is not None:  #661 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_212[0]  #661 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #661 (line in Coconut source)
            if _coconut_case_match_check_0:  #661 (line in Coconut source)
                p = _coconut_match_set_name_p  #661 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #661 (line in Coconut source)
                try:  #662 (line in Coconut source)
                    _coconut_tre_check_0 = _lay_easily is _coconut_recursive_func_8  #662 (line in Coconut source)
                except _coconut.NameError:  #662 (line in Coconut source)
                    _coconut_tre_check_0 = False  #662 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #662 (line in Coconut source)
                    (newline, one_line, d, done,) = (newline, one_line, _force(p), (newline, done),)  #662 (line in Coconut source)
                    continue  #662 (line in Coconut source)
                else:  #662 (line in Coconut source)
                    return _coconut_tail_call_of(_lay_easily)(newline, one_line, _force(p), (newline, done))  #662 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #663 (line in Coconut source)
            if TYPE_CHECKING:  #663 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #663 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #663 (line in Coconut source)
                _coconut_match_set_name_p = _coconut.unmatched  #663 (line in Coconut source)
                s = _coconut.unmatched  #663 (line in Coconut source)
                p = _coconut.unmatched  #663 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _TextBeside):  #663 (line in Coconut source)
                _coconut_match_temp_213 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _TextBeside and _coconut.len(_coconut_case_match_to_0) == 3 else _coconut_match_data_fields(_coconut_case_match_to_0, _TextBeside, '_TextBeside', 3)  #663 (line in Coconut source)
                if _coconut_match_temp_213 is not None:  #663 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_213[0]  #663 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_213[2]  #663 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #663 (line in Coconut source)
            if _coconut_case_match_check_0:  #663 (line in Coconut source)
                s = _coconut_match_set_name_s  #663 (line in Coconut source)
                p = _coconut_match_set_name_p  #663 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #663 (line in Coconut source)
                try:  #664 (line in Coconut source)
                    _coconut_tre_check_0 = _lay_easily is _coconut_recursive_func_8  #664 (line in Coconut source)
                except _coconut.NameError:  #664 (line in Coconut source)
                    _coconut_tre_check_0 = False  #664 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #664 (line in Coconut source)
                    (newline, one_line, d, done,) = (newline, one_line, _force(p), (s, done),)  #664 (line in Coconut source)
                    continue  #664 (line in Coconut source)
                else:  #664 (line in Coconut source)
                    return _coconut_tail_call_of(_lay_easily)(newline, one_line, _force(p), (s, done))  #664 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #665 (line in Coconut source)
            return done  #666 (line in Coconut source)
        return None  #652 (line in Coconut source)

_coconut_recursive_func_8 = _lay_easily  #652 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lay_easily)  #652 (line in Coconut source)


_newline = Chr("\n")  #669 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def _lay(zigzag: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])], k: int, starting: bool, d: Doc, done: _Pieces) -> _Pieces:  #672 (line in Coconut source)
    """
    Adds the pieces of a document that _best has chosen a layout for to
    done. k is the indentation at the start of a line, and otherwise the
    column. zigzag is when to shift the text to the left, and how far.
    """  #677 (line in Coconut source)
    while True:  #672 (line in Coconut source)
        _coconut_case_match_to_1 = d  #677 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #679 (line in Coconut source)
        if TYPE_CHECKING:  #679 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #679 (line in Coconut source)
            _coconut_match_set_name_k1 = _coconut.unmatched  #679 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #679 (line in Coconut source)
            k1 = _coconut.unmatched  #679 (line in Coconut source)
            p = _coconut.unmatched  #679 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Nest):  #679 (line in Coconut source)
            _coconut_match_temp_214 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Nest and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Nest, '_Nest', 2)  #679 (line in Coconut source)
            if _coconut_match_temp_214 is not None:  #679 (line in Coconut source)
                _coconut_match_set_name_k1 = _coconut_match_temp_214[0]  #679 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_214[1]  #679 (line in Coconut source)
                _coconut_case_match_check_1 = True  #679 (line in Coconut source)
        if _coconut_case_match_check_1:  #679 (line in Coconut source)
            k1 = _coconut_match_set_name_k1  #679 (line in Coconut source)
            p = _coconut_match_set_name_p  #679 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #679 (line in Coconut source)
            try:  #680 (line in Coconut source)
                _coconut_tre_check_0 = _lay is _coconut_recursive_func_9  #680 (line in Coconut source)
            except _coconut.NameError:  #680 (line in Coconut source)
                _coconut_tre_check_0 = False  #680 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #680 (line in Coconut source)
                (zigzag, k, starting, d, done,) = (zigzag, k + k1 if starting else k, starting, _force(p), done,)  #680 (line in Coconut source)
                continue  #680 (line in Coconut source)
            else:  #680 (line in Coconut source)
                return _coconut_tail_call_of(_lay)(zigzag, k + k1 if starting else k, starting, _force(p), done)  #680 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #681 (line in Coconut source)
            if TYPE_CHECKING:  #681 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #681 (line in Coconut source)
                _coconut_match_set_name_p = _coconut.unmatched  #681 (line in Coconut source)
                p = _coconut.unmatched  #681 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _NilAbove):  #681 (line in Coconut source)
                _coconut_match_temp_215 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _NilAbove and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _NilAbove, '_NilAbove', 1)  #681 (line in Coconut source)
                if _coconut_match_temp_215 is not None:  #681 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_215[0]  #681 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #681 (line in Coconut source)
            if _coconut_case_match_check_1:  #681 (line in Coconut source)
                p = _coconut_match_set_name_p  #681 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #681 (line in Coconut source)
                try:  #682 (line in Coconut source)
                    _coconut_tre_check_0 = _lay is _coconut_recursive_func_9  #682 (line in Coconut source)
                except _coconut.NameError:  #682 (line in Coconut source)
                    _coconut_tre_check_0 = False  #682 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #682 (line in Coconut source)
                    (zigzag, k, starting, d, done,) = (zigzag, k, True, _force(p), (_newline, done),)  #682 (line in Coconut source)
                    continue  #682 (line in Coconut source)
                else:  #682 (line in Coconut source)
                    return _coconut_tail_call_of(_lay)(zigzag, k, True, _force(p), (_newline, done))  #682 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #683 (line in Coconut source)
            if not TYPE_CHECKING:  #683 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, _TextBeside)  #683 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #683 (line in Coconut source)
                if TYPE_CHECKING:  #683 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #683 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut.unmatched  #683 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut.unmatched  #683 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut.unmatched  #683 (line in Coconut source)
                    s = _coconut.unmatched  #683 (line in Coconut source)
                    size = _coconut.unmatched  #683 (line in Coconut source)
                    p = _coconut.unmatched  #683 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _TextBeside)):  #683 (line in Coconut source)
                    _coconut_match_temp_216 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _TextBeside and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _TextBeside, '_TextBeside', 3)  #683 (line in Coconut source)
                    if _coconut_match_temp_216 is not None:  #683 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_216[0]  #683 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_216[1]  #683 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_216[2]  #683 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #683 (line in Coconut source)
                if _coconut_case_match_check_1:  #683 (line in Coconut source)
                    s = _coconut_match_set_name_s  #683 (line in Coconut source)
                    size = _coconut_match_set_name_size  #683 (line in Coconut source)
                    p = _coconut_match_set_name_p  #683 (line in Coconut source)
                if _coconut_case_match_check_1 and not (not starting):  #683 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #683 (line in Coconut source)
                    if not TYPE_CHECKING:  #683 (line in Coconut source)
                        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, _TextBeside)  #683 (line in Coconut source)

            if _coconut_case_match_check_1 is True:  #683 (line in Coconut source)
                if TYPE_CHECKING:  #683 (line in Coconut source)
                    assert not starting  #683 (line in Coconut source)
                try:  #684 (line in Coconut source)
                    _coconut_tre_check_0 = _lay is _coconut_recursive_func_9  #684 (line in Coconut source)
                except _coconut.NameError:  #684 (line in Coconut source)
                    _coconut_tre_check_0 = False  #684 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #684 (line in Coconut source)
                    (zigzag, k, starting, d, done,) = (zigzag, k + size, False, _force(p), (s, done),)  #684 (line in Coconut source)
                    continue  #684 (line in Coconut source)
                else:  #684 (line in Coconut source)
                    return _coconut_tail_call_of(_lay)(zigzag, k + size, False, _force(p), (s, done))  #684 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #685 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #685 (line in Coconut source)
                if TYPE_CHECKING:  #685 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #685 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut.unmatched  #685 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut.unmatched  #685 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut.unmatched  #685 (line in Coconut source)
                    s = _coconut.unmatched  #685 (line in Coconut source)
                    size = _coconut.unmatched  #685 (line in Coconut source)
                    p = _coconut.unmatched  #685 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _TextBeside)):  #685 (line in Coconut source)
                    _coconut_match_temp_217 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _TextBeside and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _TextBeside, '_TextBeside', 3)  #685 (line in Coconut source)
                    if _coconut_match_temp_217 is not None:  #685 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_217[0]  #685 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_217[1]  #685 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_217[2]  #685 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #685 (line in Coconut source)
                if _coconut_case_match_check_1:  #685 (line in Coconut source)
                    s = _coconut_match_set_name_s  #685 (line in Coconut source)
                    size = _coconut_match_set_name_size  #685 (line in Coconut source)
                    p = _coconut_match_set_name_p  #685 (line in Coconut source)
                if _coconut_case_match_check_1 and not (zigzag is not None and k >= zigzag[0]):  #685 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #685 (line in Coconut source)
                    if not TYPE_CHECKING:  #685 (line in Coconut source)
                        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, _TextBeside)  #685 (line in Coconut source)

            if _coconut_case_match_check_1 is True:  #685 (line in Coconut source)
                if TYPE_CHECKING:  #685 (line in Coconut source)
                    assert zigzag is not None and k >= zigzag[0]  #685 (line in Coconut source)
                try:  #686 (line in Coconut source)
                    _coconut_tre_check_0 = _lay is _coconut_recursive_func_9  #686 (line in Coconut source)
                except _coconut.NameError:  #686 (line in Coconut source)
                    _coconut_tre_check_0 = False  #686 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #686 (line in Coconut source)
                    (zigzag, k, starting, d, done,) = (  #686 (line in Coconut source)
                        zigzag,  #687 (line in Coconut source)
                        k - zigzag[1] + size,  #688 (line in Coconut source)
                        False,  #689 (line in Coconut source)
                        _force(p),  #690 (line in Coconut source)
                        _zigzag("/", zigzag[1], k - zigzag[1], s, done),)  #691 (line in Coconut source)
                    continue  #686 (line in Coconut source)
                else:  #686 (line in Coconut source)
                    return _coconut_tail_call_of(_lay)(  #686 (line in Coconut source)
                        zigzag,  #687 (line in Coconut source)
                        k - zigzag[1] + size,  #688 (line in Coconut source)
                        False,  #689 (line in Coconut source)
                        _force(p),  #690 (line in Coconut source)
                        _zigzag("/", zigzag[1], k - zigzag[1], s, done))  #691 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #693 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #693 (line in Coconut source)
                if TYPE_CHECKING:  #693 (line in Coconut source)
                    s = size = p = _coconut_sentinel  #693 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #693 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut.unmatched  #693 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut.unmatched  #693 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut.unmatched  #693 (line in Coconut source)
                    s = _coconut.unmatched  #693 (line in Coconut source)
                    size = _coconut.unmatched  #693 (line in Coconut source)
                    p = _coconut.unmatched  #693 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _TextBeside)):  #693 (line in Coconut source)
                    _coconut_match_temp_218 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _TextBeside and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _TextBeside, '_TextBeside', 3)  #693 (line in Coconut source)
                    if _coconut_match_temp_218 is not None:  #693 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_218[0]  #693 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_218[1]  #693 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_218[2]  #693 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #693 (line in Coconut source)
                if _coconut_case_match_check_1:  #693 (line in Coconut source)
                    s = _coconut_match_set_name_s  #693 (line in Coconut source)
                    size = _coconut_match_set_name_size  #693 (line in Coconut source)
                    p = _coconut_match_set_name_p  #693 (line in Coconut source)
                if _coconut_case_match_check_1 and not (zigzag is not None and k < 0):  #693 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #693 (line in Coconut source)
                    if not TYPE_CHECKING:  #693 (line in Coconut source)
                        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, _TextBeside)  #693 (line in Coconut source)

            if _coconut_case_match_check_1 is True:  #693 (line in Coconut source)
                if TYPE_CHECKING:  #693 (line in Coconut source)
                    assert zigzag is not None and k < 0  #693 (line in Coconut source)
                try:  #694 (line in Coconut source)
                    _coconut_tre_check_0 = _lay is _coconut_recursive_func_9  #694 (line in Coconut source)
                except _coconut.NameError:  #694 (line in Coconut source)
                    _coconut_tre_check_0 = False  #694 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #694 (line in Coconut source)
                    (zigzag, k, starting, d, done,) = (  #694 (line in Coconut source)
                        zigzag,  #695 (line in Coconut source)
                        k + zigzag[1] + size,  #696 (line in Coconut source)
                        False,  #697 (line in Coconut source)
                        _force(p),  #698 (line in Coconut source)
                        _zigzag("\\", zigzag[1], k + zigzag[1], s, done),)  #699 (line in Coconut source)
                    continue  #694 (line in Coconut source)
                else:  #694 (line in Coconut source)
                    return _coconut_tail_call_of(_lay)(  #694 (line in Coconut source)
                        zigzag,  #695 (line in Coconut source)
                        k + zigzag[1] + size,  #696 (line in Coconut source)
                        False,  #697 (line in Coconut source)
                        _force(p),  #698 (line in Coconut source)
                        _zigzag("\\", zigzag[1], k + zigzag[1], s, done))  #699 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #701 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #701 (line in Coconut source)
                if TYPE_CHECKING:  #701 (line in Coconut source)
                    s = size = p = _coconut_sentinel  #701 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #701 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut.unmatched  #701 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut.unmatched  #701 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut.unmatched  #701 (line in Coconut source)
                    s = _coconut.unmatched  #701 (line in Coconut source)
                    size = _coconut.unmatched  #701 (line in Coconut source)
                    p = _coconut.unmatched  #701 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _TextBeside)):  #701 (line in Coconut source)
                    _coconut_match_temp_219 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _TextBeside and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _TextBeside, '_TextBeside', 3)  #701 (line in Coconut source)
                    if _coconut_match_temp_219 is not None:  #701 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_219[0]  #701 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_219[1]  #701 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_219[2]  #701 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #701 (line in Coconut source)
                if _coconut_case_match_check_1:  #701 (line in Coconut source)
                    s = _coconut_match_set_name_s  #701 (line in Coconut source)
                    size = _coconut_match_set_name_size  #701 (line in Coconut source)
                    p = _coconut_match_set_name_p  #701 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #701 (line in Coconut source)
                try:  #702 (line in Coconut source)
                    _coconut_tre_check_0 = _lay is _coconut_recursive_func_9  #702 (line in Coconut source)
                except _coconut.NameError:  #702 (line in Coconut source)
                    _coconut_tre_check_0 = False  #702 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #702 (line in Coconut source)
                    (zigzag, k, starting, d, done,) = (zigzag, k + size, False, _force(p), (s, (Str(" " * k), done)),)  #702 (line in Coconut source)
                    continue  #702 (line in Coconut source)
                else:  #702 (line in Coconut source)
                    return _coconut_tail_call_of(_lay)(zigzag, k + size, False, _force(p), (s, (Str(" " * k), done)))  #702 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #703 (line in Coconut source)
            if TYPE_CHECKING:  #703 (line in Coconut source)
                s = size = p = _coconut_sentinel  #703 (line in Coconut source)
            return done  #704 (line in Coconut source)
        return None  #672 (line in Coconut source)

_coconut_recursive_func_9 = _lay  #672 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lay)  #672 (line in Coconut source)


def _zigzag(slash: str, shift: int, k: int, s: TextDetails, done: _Pieces) -> _Pieces:  #707 (line in Coconut source)
    return (s, (Str(" " * k), (_newline, (Str(slash * shift), (_newline, done)))))  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zigzag)  #707 (line in Coconut source)


if TYPE_CHECKING:  #711 (line in Coconut source)
    @_coconut_tco  #711 (line in Coconut source)
    def _pieces(m: Mode, line: int, ribbons: float, d: Doc) -> _Pieces:  #711 (line in Coconut source)
        """The pieces of a document's layout, last to first."""  #711 (line in Coconut source)

        if _coconut.isinstance(m, OneLineMode):  #714 (line in Coconut source)
            return _lay_easily(Chr(" "), True, _reduce(d), None)  #714 (line in Coconut source)
        if _coconut.isinstance(m, LeftMode):  #715 (line in Coconut source)
            return _lay_easily(_newline, False, _reduce(d), None)  #715 (line in Coconut source)
        _coconut_where_ribbon_0 = round(line / ribbons)  #719 (line in Coconut source)
        _coconut_where_zigzag_0 = (  #720 (line in Coconut source)
            (line - _coconut_where_ribbon_0, (line - _coconut_where_ribbon_0) // 2) if (_coconut.isinstance)(m, ZigZagMode) else None)  #721 (line in Coconut source)
        _coconut_where_width_0 = line if _coconut_where_zigzag_0 is None else float("inf")  #723 (line in Coconut source)


        return _lay(  #716 (line in Coconut source)
            _coconut_where_zigzag_0, 0, True, _best(_coconut_where_ribbon_0, _coconut_where_width_0, None, _reduce(d)), None)  #717 (line in Coconut source)

else:  #711 (line in Coconut source)
    @_coconut_tco  #711 (line in Coconut source)
    @_coconut_match_params('0 m, line, ribbons, d', {"m": 'Mode', "line": 'int', "ribbons": 'float', "d": 'Doc', "return": '_Pieces'})  #711 (line in Coconut source)
    def _pieces(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #711 (line in Coconut source)
        """The pieces of a document's layout, last to first."""  #711 (line in Coconut source)

        _coconut_match_check_18 = False  # type: _coconut.bool  #711 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #711 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #711 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #711 (line in Coconut source)
        if not _coconut_match_check_18:  #714 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #714 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("d" in _coconut_match_kwargs)):  #714 (line in Coconut source)
                _coconut_match_temp_220 = _coconut_match_args[0]  #714 (line in Coconut source)
                _coconut_match_temp_221 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("d")  #714 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_220, OneLineMode):  #714 (line in Coconut source)
                    _coconut_match_temp_222 = _coconut_match_data_fields(_coconut_match_temp_220, OneLineMode, 'OneLineMode', 0)  #714 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_221  #714 (line in Coconut source)
                    if _coconut_match_temp_222 is not None:  #714 (line in Coconut source)
                        if not _coconut_match_kwargs:  #714 (line in Coconut source)
                            _coconut_match_check_18 = True  #714 (line in Coconut source)
            if _coconut_match_check_18:  #714 (line in Coconut source)
                d = _coconut_match_set_name_d  #714 (line in Coconut source)

                return _coconut_tail_call_of(_lay_easily)(Chr(" "), True, _reduce(d), None)  #714 (line in Coconut source)

        if not _coconut_match_check_18:  #715 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #715 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("d" in _coconut_match_kwargs)):  #715 (line in Coconut source)
                _coconut_match_temp_223 = _coconut_match_args[0]  #715 (line in Coconut source)
                _coconut_match_temp_224 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("d")  #715 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_223, LeftMode):  #715 (line in Coconut source)
                    _coconut_match_temp_225 = _coconut_match_data_fields(_coconut_match_temp_223, LeftMode, 'LeftMode', 0)  #715 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_224  #715 (line in Coconut source)
                    if _coconut_match_temp_225 is not None:  #715 (line in Coconut source)
                        if not _coconut_match_kwargs:  #715 (line in Coconut source)
                            _coconut_match_check_18 = True  #715 (line in Coconut source)
            if _coconut_match_check_18:  #715 (line in Coconut source)
                d = _coconut_match_set_name_d  #715 (line in Coconut source)

                return _coconut_tail_call_of(_lay_easily)(_newline, False, _reduce(d), None)  #715 (line in Coconut source)

        if not _coconut_match_check_18:  #716 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #716 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ribbons" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("d" in _coconut_match_kwargs)):  #716 (line in Coconut source)
                _coconut_match_temp_226 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #716 (line in Coconut source)
                _coconut_match_temp_227 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #716 (line in Coconut source)
                _coconut_match_temp_228 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ribbons")  #716 (line in Coconut source)
                _coconut_match_temp_229 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("d")  #716 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_226  #716 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_227  #716 (line in Coconut source)
                _coconut_match_set_name_ribbons = _coconut_match_temp_228  #716 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_229  #716 (line in Coconut source)
                if not _coconut_match_kwargs:  #716 (line in Coconut source)
                    _coconut_match_check_18 = True  #716 (line in Coconut source)
            if _coconut_match_check_18:  #716 (line in Coconut source)
                m = _coconut_match_set_name_m  #716 (line in Coconut source)
                line = _coconut_match_set_name_line  #716 (line in Coconut source)
                ribbons = _coconut_match_set_name_ribbons  #716 (line in Coconut source)
                d = _coconut_match_set_name_d  #716 (line in Coconut source)

                _coconut_where_ribbon_0 = round(line / ribbons)  #719 (line in Coconut source)
                _coconut_where_zigzag_0 = ((line - _coconut_where_ribbon_0, (line - _coconut_where_ribbon_0) // 2) if (_coconut.isinstance)(m, ZigZagMode) else None)  #721 (line in Coconut source)
                _coconut_where_width_0 = line if _coconut_where_zigzag_0 is None else float("inf")  #723 (line in Coconut source)


                return _coconut_tail_call_of(_lay)(  #716 (line in Coconut source)
                    _coconut_where_zigzag_0, 0, True, _best(_coconut_where_ribbon_0, _coconut_where_width_0, None, _reduce(d)), None)  #717 (line in Coconut source)


        if _coconut_match_check_18 is False:  #711 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pieces', _coconut_match_args, _coconut_match_kwargs)  #711 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #726 (line in Coconut source)

def fullRender(  #726 (line in Coconut source)
    mode: Mode,  #727 (line in Coconut source)
    lineLength: int,  #728 (line in Coconut source)
    ribbonsPerLine: float,  #729 (line in Coconut source)
    txt: _coconut.typing.Callable[[TextDetails, _coconut_typevar_A_0], _coconut_typevar_A_0],  #730 (line in Coconut source)
    end: _coconut_typevar_A_0,  #731 (line in Coconut source)
    d: Doc) -> _coconut_typevar_A_0:  #732 (line in Coconut source)
    """
    fullRender :: Mode -> Int -> Float -> (TextDetails -> a -> a) -> a -> Doc -> a
    -- a right fold with txt over the pieces of the output, starting from end
    """  #737 (line in Coconut source)
    return reduce(  #738 (line in Coconut source)
        lambda acc, piece: txt(piece, acc),  #739 (line in Coconut source)
        unfold(ident, _pieces(mode, lineLength, ribbonsPerLine, d)),  #740 (line in Coconut source)
        end)  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullRender)  #726 (line in Coconut source)


def renderStyle(style: Style, d: Doc) -> str:  #745 (line in Coconut source)
    """
    renderStyle :: Style -> Doc -> String
    """  #748 (line in Coconut source)
    _coconut_where_pieces_0 = _pieces(style.mode, style.lineLength, style.ribbonsPerLine, d)  #750 (line in Coconut source)


    return "".join([piece[0] for piece in list(unfold(ident, _coconut_where_pieces_0))[::-1]])  #749 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderStyle)  #745 (line in Coconut source)


@_coconut_tco  #753 (line in Coconut source)
def render(d: Doc) -> str:  #753 (line in Coconut source)
    """
    render :: Doc -> String
    -- renderStyle(style, d)
    """  #757 (line in Coconut source)
    return _coconut_tail_call_of(renderStyle)(style, d)  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(render)  #753 (line in Coconut source)


def first(p: Doc, q: Doc) -> Doc:  #761 (line in Coconut source)
    """
    first :: Doc -> Doc -> Doc
    -- p, if it has any layouts, or else q
    """  #765 (line in Coconut source)
    return p if _non_empty_set(_reduce(p)) else q  #766 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(first)  #761 (line in Coconut source)


__all__ = [  #769 (line in Coconut source)
    "Doc",  #770 (line in Coconut source)
    "TextDetails",  #771 (line in Coconut source)
    "Chr",  #772 (line in Coconut source)
    "Str",  #773 (line in Coconut source)
    "PStr",  #774 (line in Coconut source)
    "char",  #775 (line in Coconut source)
    "text",  #776 (line in Coconut source)
    "ptext",  #777 (line in Coconut source)
    "sizedText",  #778 (line in Coconut source)
    "zeroWidthText",  #779 (line in Coconut source)
    "int_",  #780 (line in Coconut source)
    "integer",  #781 (line in Coconut source)
    "float_",  #782 (line in Coconut source)
    "double",  #783 (line in Coconut source)
    "rational",  #784 (line in Coconut source)
    "semi",  #785 (line in Coconut source)
    "comma",  #786 (line in Coconut source)
    "colon",  #787 (line in Coconut source)
    "space",  #788 (line in Coconut source)
    "equals",  #789 (line in Coconut source)
    "lparen",  #790 (line in Coconut source)
    "rparen",  #791 (line in Coconut source)
    "lbrack",  #792 (line in Coconut source)
    "rbrack",  #793 (line in Coconut source)
    "lbrace",  #794 (line in Coconut source)
    "rbrace",  #795 (line in Coconut source)
    "parens",  #796 (line in Coconut source)
    "brackets",  #797 (line in Coconut source)
    "braces",  #798 (line in Coconut source)
    "quotes",  #799 (line in Coconut source)
    "doubleQuotes",  #800 (line in Coconut source)
    "maybeParens",  #801 (line in Coconut source)
    "maybeBrackets",  #802 (line in Coconut source)
    "maybeBraces",  #803 (line in Coconut source)
    "maybeQuotes",  #804 (line in Coconut source)
    "maybeDoubleQuotes",  #805 (line in Coconut source)
    "empty", "_coconut_op_U3c_U3e", "_coconut_op_U3c_U2b_U3e",  #806 (line in Coconut source)
    "hcat",  #809 (line in Coconut source)
    "hsep", "_coconut_op_U24_U24", "_coconut_op_U24_U2b_U24",  #810 (line in Coconut source)
    "vcat",  #813 (line in Coconut source)
    "sep",  #814 (line in Coconut source)
    "cat",  #815 (line in Coconut source)
    "fsep",  #816 (line in Coconut source)
    "fcat",  #817 (line in Coconut source)
    "nest",  #818 (line in Coconut source)
    "hang",  #819 (line in Coconut source)
    "punctuate",  #820 (line in Coconut source)
    "isEmpty",  #821 (line in Coconut source)
    "first",  #822 (line in Coconut source)
    "reduceDoc",  #823 (line in Coconut source)
    "render",  #824 (line in Coconut source)
    "Style",  #825 (line in Coconut source)
    "mode",  #826 (line in Coconut source)
    "lineLength",  #827 (line in Coconut source)
    "ribbonsPerLine",  #828 (line in Coconut source)
    "style",  #829 (line in Coconut source)
    "renderStyle",  #830 (line in Coconut source)
    "Mode",  #831 (line in Coconut source)
    "PageMode",  #832 (line in Coconut source)
    "ZigZagMode",  #833 (line in Coconut source)
    "LeftMode",  #834 (line in Coconut source)
    "OneLineMode",  #835 (line in Coconut source)
    "fullRender"]  #836 (line in Coconut source)
