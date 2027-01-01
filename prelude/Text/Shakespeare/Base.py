#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x67f7d888

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Text/Shakespeare/Base.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Shakespeare.Base (the shakespeare package): what the template languages
share, which is the small expressions inside them, such as the name person in
#{name person}.

Haskell compiles a template along with the code around it, so an expression
can use any name that the code can. Here a template is a string that's read
when the program runs, and is given its names:

    hamlet("<p>#{greeting name}", greeting=greeting, name="Ann")
    hamlet("<p>#{greeting name}", locals(), globals())

An expression's names are looked up in those, and then in prelude.Prelude. A
name that's in neither is taken for a field, so #{name person} works for
anything with a name attribute, as if name were a Haskell record's field
(#{person.name} always does). Functions are applied as in Haskell: to one
argument, to all of them, or to some of them now and the others later. A name
may have a prime, which is an underscore in Python: x' is x_. (Python's locals()
has only the function's own names, and not those of a function around it.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)
import unicodedata  #23 (line in Coconut source)
from collections import ChainMap  #24 (line in Coconut source)
from fractions import Fraction  #25 (line in Coconut source)
from importlib import import_module  #26 (line in Coconut source)

from prelude.base.classes import mappend  #28 (line in Coconut source)
from prelude.base.classes import pure  #28 (line in Coconut source)
from prelude.base.do_notation import do  #29 (line in Coconut source)
from prelude.base.io import IO  #30 (line in Coconut source)
from prelude.base.types import Either  #31 (line in Coconut source)
from prelude.base.types import Just  #31 (line in Coconut source)
from prelude.base.types import Left  #31 (line in Coconut source)
from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import Nothing  #31 (line in Coconut source)
from prelude.base.types import nothing  #31 (line in Coconut source)
from prelude.base.types import Right  #31 (line in Coconut source)
from prelude.base.types import Unit  #31 (line in Coconut source)
from prelude.base.types import error  #31 (line in Coconut source)
from prelude.Data.Function import apply  #42 (line in Coconut source)
from prelude.Data.List import at  #43 (line in Coconut source)
from prelude.Data.List import chain  #43 (line in Coconut source)
from prelude.Data.List import cons  #43 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #44 (line in Coconut source)
from prelude.Text.Parsec import alphaNum  #44 (line in Coconut source)
from prelude.Text.Parsec import between  #44 (line in Coconut source)
from prelude.Text.Parsec import char  #44 (line in Coconut source)
from prelude.Text.Parsec import choice  #44 (line in Coconut source)
from prelude.Text.Parsec import digit  #44 (line in Coconut source)
from prelude.Text.Parsec import eof  #44 (line in Coconut source)
from prelude.Text.Parsec import lazy  #44 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #44 (line in Coconut source)
from prelude.Text.Parsec import lower  #44 (line in Coconut source)
from prelude.Text.Parsec import many  #44 (line in Coconut source)
from prelude.Text.Parsec import many1  #44 (line in Coconut source)
from prelude.Text.Parsec import noneOf  #44 (line in Coconut source)
from prelude.Text.Parsec import oneOf  #44 (line in Coconut source)
from prelude.Text.Parsec import option  #44 (line in Coconut source)
from prelude.Text.Parsec import parserFail  #44 (line in Coconut source)
from prelude.Text.Parsec import parserZero  #44 (line in Coconut source)
from prelude.Text.Parsec import satisfy  #44 (line in Coconut source)
from prelude.Text.Parsec import sepBy  #44 (line in Coconut source)
from prelude.Text.Parsec import sepBy1  #44 (line in Coconut source)
from prelude.Text.Parsec import skipMany  #44 (line in Coconut source)
from prelude.Text.Parsec import try_  #44 (line in Coconut source)
from prelude.Text.Parsec import upper  #44 (line in Coconut source)
from prelude.Text.Parsec import _coconut_op_U3c_U3f_U3e  #44 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #70 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #70 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #70 (line in Coconut source)
from prelude.base.operators import _coconut_op_U24_U3e  #70 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3e_U3e_U3e_U3d  #70 (line in Coconut source)
from prelude.util import of  #77 (line in Coconut source)


#: newtype Ident = Ident String
#: -- just a str here
if TYPE_CHECKING:  #82 (line in Coconut source)
    Ident = _coconut.TypeAliasType("Ident", 'str')  # type: _coconut.typing.TypeAlias  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    Ident = _coconut_type_alias('Ident', 'str', _coconut.globals())  #82 (line in Coconut source)



class _coconut_union_Deref(_coconut.union_base):  #85 (line in Coconut source)
    """
    data Deref = DerefIdent Ident | DerefBranch Deref Deref | ...
    -- an expression in a template; DerefBranch(f, x) is f applied to x
    """  #89 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DerefModulesIdent], _coconut.typing.Type[DerefIdent], _coconut.typing.Type[DerefIntegral], _coconut.typing.Type[DerefRational], _coconut.typing.Type[DerefString], _coconut.typing.Type[DerefBranch], _coconut.typing.Type[DerefList], _coconut.typing.Type[DerefTuple], _coconut.typing.Type[DerefGetField]], ...]]'  #85 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Deref]]'  #85 (line in Coconut source)
    else:  #85 (line in Coconut source)
        _coconut_union_variants = ('DerefModulesIdent', 'DerefIdent', 'DerefIntegral', 'DerefRational', 'DerefString', 'DerefBranch', 'DerefList', 'DerefTuple', 'DerefGetField')  #85 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Deref = _coconut.class_named(_coconut_py_str('Deref'))(_coconut_union_Deref)  #85 (line in Coconut source)
class DerefModulesIdent(_coconut_union_Deref, _coconut.NamedTuple("DerefModulesIdent", [("modules", '_coconut.typing.Sequence[str]'), ("name", 'Ident')]), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('modules', 'name')  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        modules: _coconut.typing.Sequence[str]  #90 (line in Coconut source)
        name: Ident  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (modules, name,) = _coconut.data_field_getters(2)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('modules', 'name'))  #90 (line in Coconut source)
class DerefIdent(_coconut_union_Deref, _coconut.NamedTuple("DerefIdent", [("name", 'Ident')]), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('name',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        name: Ident  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #91 (line in Coconut source)
class DerefIntegral(_coconut_union_Deref, _coconut.NamedTuple("DerefIntegral", [("value", 'int')]), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('value',)  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        value: int  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #92 (line in Coconut source)
class DerefRational(_coconut_union_Deref, _coconut.NamedTuple("DerefRational", [("value", 'Fraction')]), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('value',)  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        value: Fraction  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #93 (line in Coconut source)
class DerefString(_coconut_union_Deref, _coconut.NamedTuple("DerefString", [("value", 'str')]), _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('value',)  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        value: str  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #94 (line in Coconut source)
class DerefBranch(_coconut_union_Deref, _coconut.NamedTuple("DerefBranch", [("func", 'Deref'), ("arg", 'Deref')]), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('func', 'arg')  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        func: Deref  #95 (line in Coconut source)
        arg: Deref  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, arg,) = _coconut.data_field_getters(2)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'arg'))  #95 (line in Coconut source)
class DerefList(_coconut_union_Deref, _coconut.NamedTuple("DerefList", [("items", '_coconut.typing.Sequence[Deref]')]), _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('items',)  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        items: _coconut.typing.Sequence[Deref]  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #96 (line in Coconut source)
class DerefTuple(_coconut_union_Deref, _coconut.NamedTuple("DerefTuple", [("items", '_coconut.typing.Sequence[Deref]')]), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('items',)  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        items: _coconut.typing.Sequence[Deref]  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #97 (line in Coconut source)
class DerefGetField(_coconut_union_Deref, _coconut.NamedTuple("DerefGetField", [("record", 'Deref'), ("field", 'str')]), _coconut.union_variant):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('record', 'field')  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        record: Deref  #98 (line in Coconut source)
        field: str  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (record, field,) = _coconut.data_field_getters(2)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('record', 'field'))  #98 (line in Coconut source)


# What expressions mean:


if TYPE_CHECKING:  #85 (line in Coconut source)
    Deref: _coconut.typing.TypeAlias = DerefModulesIdent | DerefIdent | DerefIntegral | DerefRational | DerefString | DerefBranch | DerefList | DerefTuple | DerefGetField  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    _coconut_union_Deref.__union_variants__ = (DerefModulesIdent, DerefIdent, DerefIntegral, DerefRational, DerefString, DerefBranch, DerefList, DerefTuple, DerefGetField)  #85 (line in Coconut source)
    _coconut_union_Deref.__union__ = _coconut_union_Deref  #85 (line in Coconut source)
    Deref = _coconut_union_Deref  #85 (line in Coconut source)

if TYPE_CHECKING:  #104 (line in Coconut source)
    Scope = _coconut.TypeAliasType("Scope", 'T.Mapping[str, T.Any]')  # type: _coconut.typing.TypeAlias  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    Scope = _coconut_type_alias('Scope', 'T.Mapping[str, T.Any]', _coconut.globals())  #104 (line in Coconut source)



@_coconut_tco  #107 (line in Coconut source)
def make_scope(scopes: T.Tuple[Scope, ...], names: Scope) -> Scope:  #107 (line in Coconut source)
    """The names that a template was given, in the order that they're looked up."""  #108 (line in Coconut source)
    return _coconut_tail_call_of(ChainMap)(T.cast(T.Any, names), *T.cast(T.Any, scopes))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(make_scope)  #107 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def extended(scope: Scope, names: Scope) -> Scope:  #112 (line in Coconut source)
    """A scope with more names in it."""  #113 (line in Coconut source)
    if not names:  #116 (line in Coconut source)
        return scope  #116 (line in Coconut source)
    if (isinstance)(scope, ChainMap):  #118 (line in Coconut source)
        return _coconut_tail_call_of(scope.new_child)(T.cast(T.Any, names))  #117 (line in Coconut source)
    return _coconut_tail_call_of(ChainMap)(T.cast(T.Any, names), T.cast(T.Any, scope))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extended)  #112 (line in Coconut source)


_BUILT_IN: Scope = {  #123 (line in Coconut source)
    "True": True,  #124 (line in Coconut source)
    "False": False,  #125 (line in Coconut source)
    "+": (_coconut.operator.add),  #126 (line in Coconut source)
    "-": (_coconut_minus),  #127 (line in Coconut source)
    "*": (_coconut.operator.mul),  #128 (line in Coconut source)
    "/": (_coconut.operator.truediv),  #129 (line in Coconut source)
    "^": (_coconut.operator.pow),  #130 (line in Coconut source)
    "==": (_coconut.operator.eq),  #131 (line in Coconut source)
    "/=": (_coconut.operator.ne),  #132 (line in Coconut source)
    "<": (_coconut.operator.lt),  #133 (line in Coconut source)
    "<=": (_coconut.operator.le),  #134 (line in Coconut source)
    ">": (_coconut.operator.gt),  #135 (line in Coconut source)
    ">=": (_coconut.operator.ge),  #136 (line in Coconut source)
    "&&": (_coconut_bool_and),  #137 (line in Coconut source)
    "||": (_coconut_bool_or),  #138 (line in Coconut source)
    "++": chain,  #139 (line in Coconut source)
    "<>": mappend,  #140 (line in Coconut source)
    ":": cons,  #141 (line in Coconut source)
    "!!": at,  #142 (line in Coconut source)
    "$": apply,  #143 (line in Coconut source)
    ".": (_coconut_back_compose)}  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


def lookup_name(scope: Scope, name: str) -> Maybe[T.Any]:  #148 (line in Coconut source)
    """What a name stands for, if it's in the scope or the Prelude."""  #149 (line in Coconut source)
    return next((  #150 (line in Coconut source)
            Just(names[python_name])  #152 (line in Coconut source)
            for names in (scope, _BUILT_IN, vars(import_module("prelude.Prelude")))  #153 (line in Coconut source)
            for python_name in _python_names(name)  #154 (line in Coconut source)
            if python_name in names),  #155 (line in Coconut source)
        nothing)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup_name)  #148 (line in Coconut source)


def _python_names(name: str) -> _coconut.typing.Sequence[str]:  #161 (line in Coconut source)
    return (name, name.replace("'", "_")) if "'" in name else (name, name + "_")  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python_names)  #161 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def lookup_module(scope: Scope, modules: _coconut.typing.Sequence[str], name: str) -> T.Any:  #165 (line in Coconut source)
    """
    What a name after a module's (Data.List.reverse) stands for. The module
    is one that's in the scope, or else the prelude's.
    """  #169 (line in Coconut source)
    _coconut_case_match_to_0 = lookup_name(scope, modules[0]) if modules[0] in scope else nothing  #170 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #171 (line in Coconut source)
    if TYPE_CHECKING:  #171 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #171 (line in Coconut source)
        _coconut_match_set_name_module = _coconut_sentinel  #171 (line in Coconut source)
        module = _coconut_sentinel  #171 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #171 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #171 (line in Coconut source)
            _coconut_match_set_name_module = _coconut_match_temp_0[0]  #171 (line in Coconut source)
            _coconut_case_match_check_0 = True  #171 (line in Coconut source)
    if _coconut_case_match_check_0:  #171 (line in Coconut source)
        module = _coconut_match_set_name_module  #171 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #171 (line in Coconut source)
        return _coconut_tail_call_of(_attribute)(reduce(_attribute, modules[1:], module), name)  #172 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #173 (line in Coconut source)
        if TYPE_CHECKING:  #173 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #173 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #173 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #173 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #173 (line in Coconut source)
                _coconut_case_match_check_0 = True  #173 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #173 (line in Coconut source)
            return _coconut_tail_call_of(_attribute)(import_module(".".join(("prelude", *modules))), name)  #174 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #170 (line in Coconut source)
        if TYPE_CHECKING:  #170 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #170 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #170 (line in Coconut source)
                _coconut.match_already_handled()  #170 (line in Coconut source)
            else:  #170 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #170 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #170 (line in Coconut source)

    raise _coconut_MatchError('match lookup_name(scope, modules[0]) if modules[0] in scope else nothing:', _coconut_case_match_to_0)  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup_module)  #165 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _attribute(x: T.Any, name: str) -> T.Any:  #177 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := next(  #178 (line in Coconut source)
        (getattr(x, n) for n in _python_names(name) if (hasattr)(x, n)), None)) is None:  #179 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"{name} isn't in {getattr(x, '__name__', x)}")  #181 (line in Coconut source)
    return __coconut_none_coalesce_0__  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attribute)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def as_value(x: T.Any) -> T.Any:  #184 (line in Coconut source)
    """
    A name's value, where a constructor without any fields, which is a class
    in Python, is the only value it has: Nothing is Nothing().
    """  #188 (line in Coconut source)
    if (_coconut.isinstance)(x, type) and _coconut.issubclass(x, tuple) and getattr(x, "_fields", 1) == ():  #191 (line in Coconut source)
        return _coconut_tail_call_of(x)()  #191 (line in Coconut source)
    return x  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(as_value)  #184 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def derefValue(scope: Scope, deref: Deref) -> T.Any:  #198 (line in Coconut source)
        """
    The value of an expression, where Haskell's derefToExp gives its code.
    """  #198 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #198 (line in Coconut source)
            if _coconut.isinstance(deref, DerefIdent) or _coconut.isinstance(deref, DerefModulesIdent) or _coconut.isinstance(deref, DerefIntegral) or _coconut.isinstance(deref, DerefRational) or _coconut.isinstance(deref, DerefString) or _coconut.isinstance(deref, DerefList) or _coconut.isinstance(deref, DerefTuple) or _coconut.isinstance(deref, DerefGetField) or _coconut.isinstance(deref, DerefBranch):  #198 (line in Coconut source)
                pass  #198 (line in Coconut source)
            else:  #198 (line in Coconut source)
                _coconut.match_must_be_total(deref)  #198 (line in Coconut source)
        if _coconut.isinstance(deref, DerefIdent):  #203 (line in Coconut source)
            _coconut_case_name_0 = deref.name  #203 (line in Coconut source)
            _coconut_case_match_to_1 = lookup_name(scope, _coconut_case_name_0)  #204 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #205 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #205 (line in Coconut source)
                value = _coconut_sentinel  #205 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #205 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #205 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_2[0]  #205 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #205 (line in Coconut source)
            if _coconut_case_match_check_1:  #205 (line in Coconut source)
                value = _coconut_match_set_name_value  #205 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #205 (line in Coconut source)
                return as_value(value)  #205 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #206 (line in Coconut source)
                if TYPE_CHECKING:  #206 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #206 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #206 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #206 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #206 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #206 (line in Coconut source)
                    return _not_in_scope(_coconut_case_name_0)  #206 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #204 (line in Coconut source)
                if TYPE_CHECKING:  #204 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #204 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #204 (line in Coconut source)
                        _coconut.match_already_handled()  #204 (line in Coconut source)
                    else:  #204 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #204 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #204 (line in Coconut source)

            raise _coconut_MatchError('match lookup_name(scope, name):', _coconut_case_match_to_1)  #204 (line in Coconut source)

        if _coconut.isinstance(deref, DerefModulesIdent):  #207 (line in Coconut source)
            modules = deref.modules  #207 (line in Coconut source)
            _coconut_case_name_1 = deref.name  #207 (line in Coconut source)
            return as_value(lookup_module(scope, modules, _coconut_case_name_1))  #208 (line in Coconut source)
        if _coconut.isinstance(deref, DerefIntegral):  #209 (line in Coconut source)
            n = deref.value  #209 (line in Coconut source)
            return n  #209 (line in Coconut source)
        if _coconut.isinstance(deref, DerefRational):  #210 (line in Coconut source)
            _coconut_case_x_0 = deref.value  #210 (line in Coconut source)
            return float(_coconut_case_x_0)  #210 (line in Coconut source)
        if _coconut.isinstance(deref, DerefString):  #211 (line in Coconut source)
            s = deref.value  #211 (line in Coconut source)
            return s  #211 (line in Coconut source)
        if _coconut.isinstance(deref, DerefList):  #212 (line in Coconut source)
            _coconut_case_items_0 = deref.items  #212 (line in Coconut source)
            return [derefValue(scope, x) for x in _coconut_case_items_0]  #212 (line in Coconut source)
        if _coconut.isinstance(deref, DerefTuple):  #213 (line in Coconut source)
            _coconut_case_items_1 = deref.items  #213 (line in Coconut source)
            return tuple((derefValue(scope, x) for x in _coconut_case_items_1))  #213 (line in Coconut source)
        if _coconut.isinstance(deref, DerefGetField):  #214 (line in Coconut source)
            record = deref.record  #214 (line in Coconut source)
            field = deref.field  #214 (line in Coconut source)
            return _attribute(derefValue(scope, record), field)  #215 (line in Coconut source)
        if _coconut.isinstance(deref, DerefBranch):  #216 (line in Coconut source)
            _coconut_case_deref_0 = deref  #216 (line in Coconut source)
            _coconut_where_func_0, _coconut_where_args_0 = _spine(_coconut_case_deref_0, ())  #220 (line in Coconut source)


            return _applied(  #217 (line in Coconut source)
                scope, _coconut_where_func_0, [derefValue(scope, arg) for arg in _coconut_where_args_0])  #218 (line in Coconut source)

        raise _coconut.NotImplementedError  #198 (line in Coconut source)
else:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    @_coconut_match_params('0 scope, deref', {"scope": 'Scope', "deref": 'Deref', "return": 'T.Any'})  #198 (line in Coconut source)
    def derefValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)
        """
    The value of an expression, where Haskell's derefToExp gives its code.
    """  #198 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #198 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
        if not _coconut_match_check_0:  #203 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #203 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #203 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, DerefIdent):  #203 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is DerefIdent and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, DerefIdent, 'DerefIdent', 1)  #203 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #203 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_0 = True  #203 (line in Coconut source)
            if _coconut_match_check_0:  #203 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #203 (line in Coconut source)
                name = _coconut_match_set_name_name  #203 (line in Coconut source)

                _coconut_case_match_to_1 = lookup_name(scope, name)  #204 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #205 (line in Coconut source)
                if TYPE_CHECKING:  #205 (line in Coconut source)
                    _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #205 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_sentinel  #205 (line in Coconut source)
                    value = _coconut_sentinel  #205 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #205 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #205 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_2[0]  #205 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #205 (line in Coconut source)
                if _coconut_case_match_check_1:  #205 (line in Coconut source)
                    value = _coconut_match_set_name_value  #205 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #205 (line in Coconut source)
                    return _coconut_tail_call_of(as_value)(value)  #205 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #206 (line in Coconut source)
                    if TYPE_CHECKING:  #206 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #206 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #206 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #206 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #206 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #206 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #206 (line in Coconut source)
                        return _coconut_tail_call_of(_not_in_scope)(name)  #206 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #204 (line in Coconut source)
                    if TYPE_CHECKING:  #204 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #204 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #204 (line in Coconut source)
                            _coconut.match_already_handled()  #204 (line in Coconut source)
                        else:  #204 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_1)  #204 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_1)  #204 (line in Coconut source)

                raise _coconut_MatchError('match lookup_name(scope, name):', _coconut_case_match_to_1)  #204 (line in Coconut source)


        if not _coconut_match_check_0:  #207 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #207 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #207 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #207 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, DerefModulesIdent):  #207 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is DerefModulesIdent and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, DerefModulesIdent, 'DerefModulesIdent', 2)  #207 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #207 (line in Coconut source)
                        _coconut_match_set_name_modules = _coconut_match_temp_7[0]  #207 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[1]  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_0 = True  #207 (line in Coconut source)
            if _coconut_match_check_0:  #207 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #207 (line in Coconut source)
                modules = _coconut_match_set_name_modules  #207 (line in Coconut source)
                name = _coconut_match_set_name_name  #207 (line in Coconut source)

                return _coconut_tail_call_of(as_value)(lookup_module(scope, modules, name))  #208 (line in Coconut source)

        if not _coconut_match_check_0:  #209 (line in Coconut source)
            if _coconut_match_args_len == 2:  #209 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, DerefIntegral):  #209 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is DerefIntegral and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, DerefIntegral, 'DerefIntegral', 1)  #209 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_9[0]  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_0 = True  #209 (line in Coconut source)
            if _coconut_match_check_0:  #209 (line in Coconut source)
                n = _coconut_match_set_name_n  #209 (line in Coconut source)

                return n  #209 (line in Coconut source)

        if not _coconut_match_check_0:  #210 (line in Coconut source)
            if _coconut_match_args_len == 2:  #210 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, DerefRational):  #210 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is DerefRational and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, DerefRational, 'DerefRational', 1)  #210 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #210 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_0 = True  #210 (line in Coconut source)
            if _coconut_match_check_0:  #210 (line in Coconut source)
                x = _coconut_match_set_name_x  #210 (line in Coconut source)

                return float(x)  #210 (line in Coconut source)

        if not _coconut_match_check_0:  #211 (line in Coconut source)
            if _coconut_match_args_len == 2:  #211 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, DerefString):  #211 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is DerefString and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, DerefString, 'DerefString', 1)  #211 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_13[0]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_0 = True  #211 (line in Coconut source)
            if _coconut_match_check_0:  #211 (line in Coconut source)
                s = _coconut_match_set_name_s  #211 (line in Coconut source)

                return s  #211 (line in Coconut source)

        if not _coconut_match_check_0:  #212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, DerefList):  #212 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is DerefList and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, DerefList, 'DerefList', 1)  #212 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_15[0]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_0 = True  #212 (line in Coconut source)
            if _coconut_match_check_0:  #212 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #212 (line in Coconut source)
                items = _coconut_match_set_name_items  #212 (line in Coconut source)

                return [derefValue(scope, x) for x in items]  #212 (line in Coconut source)

        if not _coconut_match_check_0:  #213 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #213 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, DerefTuple):  #213 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is DerefTuple and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, DerefTuple, 'DerefTuple', 1)  #213 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_17[0]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_0 = True  #213 (line in Coconut source)
            if _coconut_match_check_0:  #213 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #213 (line in Coconut source)
                items = _coconut_match_set_name_items  #213 (line in Coconut source)

                return tuple((derefValue(scope, x) for x in items))  #213 (line in Coconut source)

        if not _coconut_match_check_0:  #214 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #214 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #214 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, DerefGetField):  #214 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is DerefGetField and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, DerefGetField, 'DerefGetField', 2)  #214 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #214 (line in Coconut source)
                        _coconut_match_set_name_record = _coconut_match_temp_19[0]  #214 (line in Coconut source)
                        _coconut_match_set_name_field = _coconut_match_temp_19[1]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_0 = True  #214 (line in Coconut source)
            if _coconut_match_check_0:  #214 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #214 (line in Coconut source)
                record = _coconut_match_set_name_record  #214 (line in Coconut source)
                field = _coconut_match_set_name_field  #214 (line in Coconut source)

                return _coconut_tail_call_of(_attribute)(derefValue(scope, record), field)  #215 (line in Coconut source)

        if not _coconut_match_check_0:  #216 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("scope" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("deref" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("scope")  #216 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("deref")  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, DerefBranch):  #216 (line in Coconut source)
                    _coconut_match_set_name_scope = _coconut_match_temp_20  #216 (line in Coconut source)
                    _coconut_match_set_name_deref = _coconut_match_temp_21  #216 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is DerefBranch and _coconut.len(_coconut_match_temp_21) == 2 else _coconut_match_data_fields(_coconut_match_temp_21, DerefBranch, 'DerefBranch', 2)  #216 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_0 = True  #216 (line in Coconut source)
            if _coconut_match_check_0:  #216 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #216 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #216 (line in Coconut source)

                _coconut_where_func_0, _coconut_where_args_0 = _spine(deref, ())  #220 (line in Coconut source)


                return _coconut_tail_call_of(_applied)(  #217 (line in Coconut source)
                    scope, _coconut_where_func_0, [derefValue(scope, arg) for arg in _coconut_where_args_0])  #218 (line in Coconut source)


        if _coconut_match_check_0 is False:  #198 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def derefValue', _coconut_match_args, _coconut_match_kwargs)  #198 (line in Coconut source)




if TYPE_CHECKING:  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    def _spine(deref: Deref, args: T.Any) -> (_coconut.typing.Tuple[Deref, _coconut.typing.Sequence[Deref]]):  #223 (line in Coconut source)
        """The function that's applied, and the arguments it's applied to."""  #223 (line in Coconut source)

        if _coconut.isinstance(deref, DerefBranch):  #226 (line in Coconut source)
            _coconut_case_func_0 = deref.func  #226 (line in Coconut source)
            arg = deref.arg  #226 (line in Coconut source)
            return _spine(_coconut_case_func_0, (arg, *args))  #226 (line in Coconut source)
        _coconut_case_func_1 = deref  #227 (line in Coconut source)
        return (_coconut_case_func_1, args)  #227 (line in Coconut source)


else:  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    @_coconut_match_params('1 deref, args', {"deref": 'Deref', "args": 'T.Any', "return": '(_coconut.typing.Tuple[Deref, _coconut.typing.Sequence[Deref]])'})  #223 (line in Coconut source)
    def _spine(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #223 (line in Coconut source)
        """The function that's applied, and the arguments it's applied to."""  #223 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #223 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #223 (line in Coconut source)
        while True:  #223 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #223 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #223 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #223 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #223 (line in Coconut source)
            if not _coconut_match_check_1:  #226 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #226 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #226 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, DerefBranch):  #226 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is DerefBranch and _coconut.len(_coconut_match_temp_23) == 2 else _coconut_match_data_fields(_coconut_match_temp_23, DerefBranch, 'DerefBranch', 2)  #226 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_24  #226 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #226 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_25[0]  #226 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_25[1]  #226 (line in Coconut source)
                            if not _coconut_match_kwargs:  #226 (line in Coconut source)
                                _coconut_match_check_1 = True  #226 (line in Coconut source)
                if _coconut_match_check_1:  #226 (line in Coconut source)
                    func = _coconut_match_set_name_func  #226 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #226 (line in Coconut source)
                    args = _coconut_match_set_name_args  #226 (line in Coconut source)

                    try:  #226 (line in Coconut source)
                        _coconut_tre_check_0 = _spine is _coconut_recursive_func_0  #226 (line in Coconut source)
                    except _coconut.NameError:  #226 (line in Coconut source)
                        _coconut_tre_check_0 = False  #226 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #226 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(func, (arg, *args))  #226 (line in Coconut source)
                        continue  #226 (line in Coconut source)
                    else:  #226 (line in Coconut source)
                        return _coconut_tail_call_of(_spine)(func, (arg, *args))  #226 (line in Coconut source)


            if not _coconut_match_check_1:  #227 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #227 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #227 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #227 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_26  #227 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_27  #227 (line in Coconut source)
                    if not _coconut_match_kwargs:  #227 (line in Coconut source)
                        _coconut_match_check_1 = True  #227 (line in Coconut source)
                if _coconut_match_check_1:  #227 (line in Coconut source)
                    func = _coconut_match_set_name_func  #227 (line in Coconut source)
                    args = _coconut_match_set_name_args  #227 (line in Coconut source)

                    return (func, args)  #227 (line in Coconut source)



            if _coconut_match_check_1 is False:  #223 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _spine', _coconut_match_args, _coconut_match_kwargs)  #223 (line in Coconut source)
            return None  #223 (line in Coconut source)

    _coconut_recursive_func_0 = _spine  #223 (line in Coconut source)



if TYPE_CHECKING:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    def _applied(scope: Scope, func: Deref, args: _coconut.typing.Sequence[T.Any]) -> T.Any:  #230 (line in Coconut source)

        if _coconut.isinstance(func, DerefIdent):  #232 (line in Coconut source)
            name = func.name  #232 (line in Coconut source)
            _coconut_case_match_to_2 = lookup_name(scope, name)  #233 (line in Coconut source)
            _coconut_case_match_check_2 = False  # type: _coconut.bool  #234 (line in Coconut source)
            if TYPE_CHECKING:  #234 (line in Coconut source)
                _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #234 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #234 (line in Coconut source)
                _coconut_case_func_2 = _coconut_sentinel  #234 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #234 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                if _coconut_match_temp_28 is not None:  #234 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_28[0]  #234 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #234 (line in Coconut source)
            if _coconut_case_match_check_2:  #234 (line in Coconut source)
                _coconut_case_func_2 = _coconut_match_set_name_func  #234 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #234 (line in Coconut source)
                return of(_coconut_case_func_2, *args)  #234 (line in Coconut source)
            if _coconut_case_match_check_2 is False:  #235 (line in Coconut source)
                if TYPE_CHECKING:  #235 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #235 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #235 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #235 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #235 (line in Coconut source)
                    return (_rest(getattr(args[0], name), args[1:])  #236 (line in Coconut source)
                        if (hasattr)(args[0], name)  #237 (line in Coconut source)
                        else _not_in_scope(name))  #238 (line in Coconut source)
            if _coconut_case_match_check_2 is False:  #233 (line in Coconut source)
                if TYPE_CHECKING:  #233 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #233 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #233 (line in Coconut source)
                        _coconut.match_already_handled()  #233 (line in Coconut source)
                    else:  #233 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_2)  #233 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_2)  #233 (line in Coconut source)

            raise _coconut_MatchError('match lookup_name(scope, name):', _coconut_case_match_to_2)  #233 (line in Coconut source)

        return of(derefValue(scope, func), *args)  #240 (line in Coconut source)


else:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    @_coconut_match_params('0 scope, func, args', {"scope": 'Scope', "func": 'Deref', "args": '_coconut.typing.Sequence[T.Any]', "return": 'T.Any'})  #230 (line in Coconut source)
    def _applied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #230 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #230 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #230 (line in Coconut source)
        if not _coconut_match_check_2:  #232 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("scope" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #232 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #232 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, DerefIdent):  #232 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is DerefIdent and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, DerefIdent, 'DerefIdent', 1)  #232 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_31  #232 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #232 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_32[0]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_2 = True  #232 (line in Coconut source)
            if _coconut_match_check_2:  #232 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #232 (line in Coconut source)
                name = _coconut_match_set_name_name  #232 (line in Coconut source)
                args = _coconut_match_set_name_args  #232 (line in Coconut source)

                _coconut_case_match_to_2 = lookup_name(scope, name)  #233 (line in Coconut source)
                _coconut_case_match_check_2 = False  # type: _coconut.bool  #234 (line in Coconut source)
                if TYPE_CHECKING:  #234 (line in Coconut source)
                    _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #234 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #234 (line in Coconut source)
                    func = _coconut_sentinel  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #234 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #234 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_28[0]  #234 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #234 (line in Coconut source)
                if _coconut_case_match_check_2:  #234 (line in Coconut source)
                    func = _coconut_match_set_name_func  #234 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #234 (line in Coconut source)
                    return _coconut_tail_call_of(of)(func, *args)  #234 (line in Coconut source)
                if _coconut_case_match_check_2 is False:  #235 (line in Coconut source)
                    if TYPE_CHECKING:  #235 (line in Coconut source)
                        _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #235 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #235 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #235 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #235 (line in Coconut source)
                    if _coconut_case_match_check_2 is True:  #235 (line in Coconut source)
                        if (hasattr)(args[0], name):  #237 (line in Coconut source)
                            return _coconut_tail_call_of(_rest)(getattr(args[0], name), args[1:])  #236 (line in Coconut source)
                        return _coconut_tail_call_of(_not_in_scope)(name)  #238 (line in Coconut source)
                if _coconut_case_match_check_2 is False:  #233 (line in Coconut source)
                    if TYPE_CHECKING:  #233 (line in Coconut source)
                        _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #233 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #233 (line in Coconut source)
                            _coconut.match_already_handled()  #233 (line in Coconut source)
                        else:  #233 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_2)  #233 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_2)  #233 (line in Coconut source)

                raise _coconut_MatchError('match lookup_name(scope, name):', _coconut_case_match_to_2)  #233 (line in Coconut source)


        if not _coconut_match_check_2:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("scope" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("scope")  #240 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #240 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #240 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_temp_33  #240 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_34  #240 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_35  #240 (line in Coconut source)
                if not _coconut_match_kwargs:  #240 (line in Coconut source)
                    _coconut_match_check_2 = True  #240 (line in Coconut source)
            if _coconut_match_check_2:  #240 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #240 (line in Coconut source)
                func = _coconut_match_set_name_func  #240 (line in Coconut source)
                args = _coconut_match_set_name_args  #240 (line in Coconut source)

                return _coconut_tail_call_of(of)(derefValue(scope, func), *args)  #240 (line in Coconut source)



        if _coconut_match_check_2 is False:  #230 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _applied', _coconut_match_args, _coconut_match_kwargs)  #230 (line in Coconut source)




@_coconut_tco  #243 (line in Coconut source)
def _rest(func: T.Any, args: _coconut.typing.Sequence[T.Any]) -> T.Any:  #243 (line in Coconut source)
    if args:  #243 (line in Coconut source)
        return _coconut_tail_call_of(of)(func, *args)  #243 (line in Coconut source)
    return func  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rest)  #243 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _not_in_scope(name: str) -> T.Any:  #246 (line in Coconut source)
    return _coconut_tail_call_of(error)("Variable not in scope: " + name)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_in_scope)  #246 (line in Coconut source)


if TYPE_CHECKING:  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    def flattenDeref(deref: Deref) -> Maybe[_coconut.typing.Sequence[str]]:  #249 (line in Coconut source)
        """
    flattenDeref :: Deref -> Maybe [String]
    -- the names of an expression that's only names: c b a is ["a", "b", "c"]
    """  #249 (line in Coconut source)

        if _coconut.isinstance(deref, DerefIdent):  #255 (line in Coconut source)
            _coconut_case_x_1 = deref.name  #255 (line in Coconut source)
            return Just([_coconut_case_x_1,])  #255 (line in Coconut source)
        if _coconut.isinstance(deref, DerefBranch) and _coconut.isinstance(deref.func, DerefIdent) and _coconut.bool():  #256 (line in Coconut source)
            _coconut_case_x_2 = deref.func.name  #256 (line in Coconut source)
            y = deref.arg  #256 (line in Coconut source)
            return flattenDeref(y).__fmap__(_coconut_forward_compose(list, (_coconut_complex_partial(_coconut.operator.add, {1: [_coconut_case_x_2,]}, 2, ()))))  #256 (line in Coconut source)
        return nothing  #257 (line in Coconut source)


# Reading expressions:


else:  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    @_coconut_match_params('1 deref', {"deref": 'Deref', "return": 'Maybe[_coconut.typing.Sequence[str]]'})  #249 (line in Coconut source)
    def flattenDeref(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)
        """
    flattenDeref :: Deref -> Maybe [String]
    -- the names of an expression that's only names: c b a is ["a", "b", "c"]
    """  #249 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #249 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
        if not _coconut_match_check_3:  #255 (line in Coconut source)
            if _coconut_match_args_len == 1:  #255 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, DerefIdent):  #255 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is DerefIdent and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, DerefIdent, 'DerefIdent', 1)  #255 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #255 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_37[0]  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_3 = True  #255 (line in Coconut source)
            if _coconut_match_check_3:  #255 (line in Coconut source)
                x = _coconut_match_set_name_x  #255 (line in Coconut source)

                return _coconut_tail_call_of(Just)([x,])  #255 (line in Coconut source)

        if not _coconut_match_check_3:  #256 (line in Coconut source)
            if _coconut_match_args_len == 1:  #256 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #256 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, DerefBranch):  #256 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is DerefBranch and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, DerefBranch, 'DerefBranch', 2)  #256 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #256 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39[0]  #256 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_39[1]  #256 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_40, DerefIdent):  #256 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is DerefIdent and _coconut.len(_coconut_match_temp_40) == 1 else _coconut_match_data_fields(_coconut_match_temp_40, DerefIdent, 'DerefIdent', 1)  #256 (line in Coconut source)
                            if _coconut_match_temp_41 is not None:  #256 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_41[0]  #256 (line in Coconut source)
                                if not _coconut_match_kwargs:  #256 (line in Coconut source)
                                    _coconut_match_check_3 = True  #256 (line in Coconut source)
            if _coconut_match_check_3:  #256 (line in Coconut source)
                x = _coconut_match_set_name_x  #256 (line in Coconut source)
                y = _coconut_match_set_name_y  #256 (line in Coconut source)

                return _coconut_tail_call_of(flattenDeref(y).__fmap__)(_coconut_forward_compose(list, (_coconut_complex_partial(_coconut.operator.add, {1: [x,]}, 2, ()))))  #256 (line in Coconut source)

        if not _coconut_match_check_3:  #257 (line in Coconut source)
            if _coconut_match_args_len == 1:  #257 (line in Coconut source)
                if not _coconut_match_kwargs:  #257 (line in Coconut source)
                    _coconut_match_check_3 = True  #257 (line in Coconut source)
            if _coconut_match_check_3:  #257 (line in Coconut source)

                return nothing  #257 (line in Coconut source)






        if _coconut_match_check_3 is False:  #249 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def flattenDeref', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)




_blanks: Parsec[Unit] = skipMany(oneOf(" \t"))  #263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #263 (line in Coconut source)


@lazy  #266 (line in Coconut source)
@_coconut_tco  #267 (line in Coconut source)
@_coconut_lazy_annotated  #267 (line in Coconut source)
def _brackets() -> Parsec[Deref]:  #267 (line in Coconut source)
    return _coconut_tail_call_of(between(char("["), char("]"), sepBy(parseDeref, char(","))).__fmap__)(DerefList)  #268 (line in Coconut source)



@lazy  #272 (line in Coconut source)
@do  #273 (line in Coconut source)
@_coconut_lazy_annotated  #274 (line in Coconut source)
async def _tuple() -> Parsec[Deref]:  #274 (line in Coconut source)
    await char("(")  #275 (line in Coconut source)
    items = await sepBy1(parseDeref, char(","))  #276 (line in Coconut source)
    if len(items) < 2:  #277 (line in Coconut source)
        await parserZero  #278 (line in Coconut source)
    await char(")")  #279 (line in Coconut source)
    return pure(DerefTuple(items))  #280 (line in Coconut source)



@lazy  #283 (line in Coconut source)
@_coconut_tco  #284 (line in Coconut source)
@_coconut_lazy_annotated  #284 (line in Coconut source)
def _parens() -> Parsec[Deref]:  #284 (line in Coconut source)
    return _coconut_tail_call_of(between)(char("("), char(")"), parseDeref)  #284 (line in Coconut source)


#: what has to be between a function and its argument

_delim: Parsec[Unit] = (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U24_U3e)(many1(char(" ")), ())), ((_coconut_op_U24_U3e)(lookAhead(oneOf('("')), ())))  #288 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #288 (line in Coconut source)


def _is_operator_char(c: str) -> bool:  #291 (line in Coconut source)
    return (c in "!#$%&*+./<=>?@\\^|-~:"  #292 (line in Coconut source)
        if c.isascii()  #293 (line in Coconut source)
        else unicodedata.category(c)[0] in "SP")  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_operator_char)  #291 (line in Coconut source)


_operator_name: Parsec[Deref] = try_(  #298 (line in Coconut source)
    between(char("("), char(")"), many1(satisfy(_is_operator_char))).__fmap__(  #299 (line in Coconut source)
        _coconut_base_compose("".join, (DerefIdent, 0, False))))  #300 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #298 (line in Coconut source)


@do  #305 (line in Coconut source)
@_coconut_lazy_annotated  #306 (line in Coconut source)
async def _read_numeric() -> Parsec[Deref]:  #306 (line in Coconut source)
    sign = await option("", char("-"))  #307 (line in Coconut source)
    whole = await many1(digit)  #308 (line in Coconut source)
    part = await option([], (_coconut_op_U2a_U3e)(char("."), many1(digit)))  #309 (line in Coconut source)
    number = sign + "".join(whole)  #310 (line in Coconut source)
    return pure(  #311 (line in Coconut source)
        DerefRational(Fraction(number + "." + "".join(part)))  #312 (line in Coconut source)
        if part  #313 (line in Coconut source)
        else DerefIntegral(int(number)))  #314 (line in Coconut source)



_numeric = _read_numeric()  #318 (line in Coconut source)

_escapes = {"n": "\n", "r": "\r", "b": "\b", "t": "\t", "\\": "\\", '"': '"', "'": "'"}  #320 (line in Coconut source)

_string: Parsec[Deref] = (  #322 (line in Coconut source)
    between(  #323 (line in Coconut source)
        char('"'),  #324 (line in Coconut source)
        char('"'),  #325 (line in Coconut source)
        many(  #326 (line in Coconut source)
            (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)(char("\\"), oneOf("".join(_escapes)).__fmap__(_coconut_partial(_coconut.operator.getitem, _escapes)))),  #327 (line in Coconut source)
            noneOf('"\\'))))  #328 (line in Coconut source)
    .__fmap__(_coconut_base_compose("".join, (DerefString, 0, False))))  #331 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #322 (line in Coconut source)


@do  #335 (line in Coconut source)
@_coconut_lazy_annotated  #336 (line in Coconut source)
async def _read_module() -> Parsec[str]:  #336 (line in Coconut source)
    first = await upper  #337 (line in Coconut source)
    rest = await many((_coconut_op_U3c_U7c_U3e)(alphaNum, char("_")))  #338 (line in Coconut source)
    await char(".")  #339 (line in Coconut source)
    return pure(first + "".join(rest))  #340 (line in Coconut source)



@do  #343 (line in Coconut source)
@_coconut_lazy_annotated  #344 (line in Coconut source)
async def _read_ident() -> Parsec[Deref]:  #344 (line in Coconut source)
    modules = await many(_module)  #345 (line in Coconut source)
    name = "".join((await many1((_coconut_op_U3c_U7c_U3e)(alphaNum, oneOf("_'")))))  #346 (line in Coconut source)
    return pure(DerefModulesIdent(modules, name) if modules else DerefIdent(name))  #347 (line in Coconut source)



_module = try_(_read_module())  #350 (line in Coconut source)
_ident = _read_ident()  #351 (line in Coconut source)


@do  #354 (line in Coconut source)
@_coconut_lazy_annotated  #355 (line in Coconut source)
async def _read_field() -> Parsec[str]:  #355 (line in Coconut source)
    await char(".")  #356 (line in Coconut source)
    first = await ((_coconut_op_U3c_U7c_U3e)(lower, char("_")))  #357 (line in Coconut source)
    rest = await many((_coconut_op_U3c_U7c_U3e)(alphaNum, oneOf("_'")))  #358 (line in Coconut source)
    return pure(first + "".join(rest))  #359 (line in Coconut source)



_field = _read_field()  #362 (line in Coconut source)


@lazy  #365 (line in Coconut source)
@do  #366 (line in Coconut source)
@_coconut_lazy_annotated  #367 (line in Coconut source)
async def _single() -> Parsec[Deref]:  #367 (line in Coconut source)
    x = await choice(  #368 (line in Coconut source)
        [try_(_tuple), _brackets, _operator_name, _parens, _numeric, _string, _ident])  #369 (line in Coconut source)
    fields = await many(_field)  #371 (line in Coconut source)
    return pure(reduce(DerefGetField, fields, x))  #372 (line in Coconut source)



@do  #375 (line in Coconut source)
@_coconut_lazy_annotated  #376 (line in Coconut source)
async def _infix(x: Deref) -> Parsec[Deref]:  #376 (line in Coconut source)
    """The rest of an expression with an operator after x and its arguments."""  #377 (line in Coconut source)
    await _delim  #378 (line in Coconut source)
    xs = await many(try_((_coconut_op_U3e_U3e_U3e_U3d)(_single, (lambda arg: (_coconut_op_U24_U3e)(_delim, arg)))))  #379 (line in Coconut source)
    op = "".join((await ((_coconut_op_U3c_U3f_U3e)(many1(satisfy(_is_operator_char)), "operator"))))  #380 (line in Coconut source)
    if op == "$":  #381 (line in Coconut source)
        await parserFail("don't handle $")  #382 (line in Coconut source)
    ys = await many1(try_((_coconut_op_U2a_U3e)(_delim, _single)))  #383 (line in Coconut source)
    await _blanks  #384 (line in Coconut source)
    return pure(  #385 (line in Coconut source)
        DerefBranch(  #386 (line in Coconut source)
            DerefBranch(DerefIdent(op), reduce(DerefBranch, [x, *xs])),  #387 (line in Coconut source)
            reduce(DerefBranch, ys)))  #388 (line in Coconut source)



@do  #393 (line in Coconut source)
@_coconut_lazy_annotated  #394 (line in Coconut source)
async def _prefix(func: Deref) -> Parsec[Deref]:  #394 (line in Coconut source)
    """The rest of an expression that starts with func."""  #395 (line in Coconut source)
    return (  #396 (line in Coconut source)
        (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)(  #397 (line in Coconut source)
            try_((_coconut_op_U2a_U3e)(_delim, char("$"))),  #398 (line in Coconut source)
            parseDeref.__fmap__(_coconut_partial(DerefBranch, func)))), ((_coconut_op_U3e_U3e_U3e_U3d)(  #399 (line in Coconut source)
        try_((_coconut_op_U2a_U3e)(_delim, _single)), (lambda arg: _prefix(DerefBranch(func, arg)))))),  #401 (line in Coconut source)
        pure(func)))  #402 (line in Coconut source)



@lazy  #406 (line in Coconut source)
@do  #407 (line in Coconut source)
@_coconut_lazy_annotated  #408 (line in Coconut source)
async def _expression() -> Parsec[Deref]:  #408 (line in Coconut source)
    await _blanks  #409 (line in Coconut source)
    return ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #410 (line in Coconut source)
        _brackets,  #411 (line in Coconut source)
        try_(_tuple)), ((_coconut_op_U3e_U3e_U3e_U3d)(  #412 (line in Coconut source)
        _single, (lambda x: (_coconut_op_U3c_U7c_U3e)(try_(_infix(x)), ((_coconut_op_U3c_U2a)(_prefix(x), _blanks))))))))  #413 (line in Coconut source)


#: parseDeref :: UserParser a Deref

parseDeref: Parsec[Deref] = _expression  #418 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #418 (line in Coconut source)

_curly: Parsec[Deref] = between(char("{"), char("}"), parseDeref)  #420 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #420 (line in Coconut source)

# The text in braces, without reading it:
_curly_text: Parsec[str] = between(char("{"), char("}"), many1(noneOf("}"))).__fmap__(  #423 (line in Coconut source)
    lambda cs: "{" + "".join(cs) + "}")  #424 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #423 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def parseVar(c: str) -> Parsec[Either[str, Deref]]:  #428 (line in Coconut source)
    """
    parseVar :: Char -> UserParser a (Either String Deref)
    -- an expression in braces after c, or the text that was there instead: a
    --  c at the end of a line is no text, and so is a backslash after c
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(char(c), ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U24_U3e)(  #434 (line in Coconut source)
        char("\\"), Left(c))),  #435 (line in Coconut source)
        _curly.__fmap__(Right)), ((_coconut_op_U24_U3e)(((_coconut_op_U3c_U7c_U3e)((_coconut_op_U24_U3e)(  #436 (line in Coconut source)
        lookAhead(oneOf("\r\n")), ()), eof)), Left("")))),  #437 (line in Coconut source)
        pure(Left(c)))))  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseVar)  #428 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def parseUrl(c: str, d: str) -> Parsec[Either[str, (_coconut.typing.Tuple[Deref, bool])]]:  #442 (line in Coconut source)
    """
    parseUrl :: Char -> Char -> UserParser a (Either String (Deref, Bool))
    -- an expression in braces after c, and whether there was a d in between
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(char(c), ((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U24_U3e)(  #447 (line in Coconut source)
        char("\\"), Left(c))), ((_coconut_op_U3e_U3e_U3e_U3d)(  #448 (line in Coconut source)
            option("", char(d)),  #450 (line in Coconut source)
                (lambda x: (_coconut_op_U3c_U7c_U3e)(  #452 (line in Coconut source)
                _curly.__fmap__(lambda deref: Right((deref, bool(x)))),  #453 (line in Coconut source)
                pure(Left(c + x)))))))))  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrl)  #442 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def parseInt(c: str) -> Parsec[Either[str, Deref]]:  #460 (line in Coconut source)
    """
    parseInt :: Char -> UserParser a (Either String Deref)
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(char(c), ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U24_U3e)(  #464 (line in Coconut source)
        try_((_coconut_op_U2a_U3e)(char("\\"), char("{"))), Left(c + "{"))),  #465 (line in Coconut source)
        _curly.__fmap__(Right)),  #466 (line in Coconut source)
        pure(Left(c)))))  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseInt)  #460 (line in Coconut source)


@do  #471 (line in Coconut source)
@_coconut_lazy_annotated  #472 (line in Coconut source)
async def _read_under() -> Parsec[Either[str, Deref]]:  #472 (line in Coconut source)
    await char("_")  #473 (line in Coconut source)
    return (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U24_U3e)(char("\\"), Left("_"))), _curly.__fmap__(Right)), pure(Left("_")))  #474 (line in Coconut source)


#: parseHash :: UserParser a (Either String Deref)

parseHash = parseVar("#")  #478 (line in Coconut source)
#: parseAt :: UserParser a (Either String (Deref, Bool))
parseAt = parseUrl("@", "?")  #480 (line in Coconut source)
#: parseCaret :: UserParser a (Either String Deref)
parseCaret = parseInt("^")  #482 (line in Coconut source)
#: parseUnder :: UserParser a (Either String Deref)
parseUnder = _read_under()  #484 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def parseVarString(c: str) -> Parsec[Either[str, str]]:  #487 (line in Coconut source)
    """
    parseVarString :: Char -> UserParser a (Either String String)
    -- like parseVar, but what's in the braces is only text
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(char(c), ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U24_U3e)(  #492 (line in Coconut source)
        char("\\"), Left("\\" + c))),  #493 (line in Coconut source)
        _curly_text.__fmap__(lambda s: Right(c + s))),  #494 (line in Coconut source)
        pure(Left(c)))))  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseVarString)  #487 (line in Coconut source)


parseIntString = parseVarString  #499 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def parseUrlString(c: str, d: str) -> Parsec[Either[str, str]]:  #502 (line in Coconut source)
    """
    parseUrlString :: Char -> Char -> UserParser a (Either String String)
    """  #505 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(char(c), ((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U24_U3e)(  #506 (line in Coconut source)
        char("\\"), Left(c + "\\"))), ((_coconut_op_U3e_U3e_U3e_U3d)(  #507 (line in Coconut source)
            option("", char(d)),  #509 (line in Coconut source)
                (lambda x: (_coconut_op_U3c_U7c_U3e)(  #511 (line in Coconut source)
                _curly_text.__fmap__(lambda s: Right(c + x + s)),  #512 (line in Coconut source)
                pure(Left(c + x)))))))))  #513 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlString)  #502 (line in Coconut source)


def read_template(path: str) -> str:  #522 (line in Coconut source)
    """The text of a template's file, in UTF-8, with any kind of line endings."""  #523 (line in Coconut source)
    with open(path, encoding="utf-8-sig") as file:  #524 (line in Coconut source)
        return file.read()  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read_template)  #522 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def readUtf8File(path: str) -> IO[str]:  #528 (line in Coconut source)
    """
    readUtf8File :: FilePath -> IO Text
    """  #531 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(read_template, path))  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readUtf8File)  #528 (line in Coconut source)


readUtf8FileString = readUtf8File  #535 (line in Coconut source)


__all__ = [  #538 (line in Coconut source)
    "Deref",  #539 (line in Coconut source)
    "DerefModulesIdent",  #540 (line in Coconut source)
    "DerefIdent",  #541 (line in Coconut source)
    "DerefIntegral",  #542 (line in Coconut source)
    "DerefRational",  #543 (line in Coconut source)
    "DerefString",  #544 (line in Coconut source)
    "DerefBranch",  #545 (line in Coconut source)
    "DerefList",  #546 (line in Coconut source)
    "DerefTuple",  #547 (line in Coconut source)
    "DerefGetField",  #548 (line in Coconut source)
    "Ident",  #549 (line in Coconut source)
    "Scope",  #550 (line in Coconut source)
    "parseDeref",  #551 (line in Coconut source)
    "parseHash",  #552 (line in Coconut source)
    "parseVar",  #553 (line in Coconut source)
    "parseVarString",  #554 (line in Coconut source)
    "parseAt",  #555 (line in Coconut source)
    "parseUrl",  #556 (line in Coconut source)
    "parseUrlString",  #557 (line in Coconut source)
    "parseCaret",  #558 (line in Coconut source)
    "parseUnder",  #559 (line in Coconut source)
    "parseInt",  #560 (line in Coconut source)
    "parseIntString",  #561 (line in Coconut source)
    "derefValue",  #562 (line in Coconut source)
    "flattenDeref",  #563 (line in Coconut source)
    "readUtf8File",  #564 (line in Coconut source)
    "readUtf8FileString"]  #565 (line in Coconut source)
