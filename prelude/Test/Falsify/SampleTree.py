#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x53b4dbce

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Test/Falsify/SampleTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Falsify.SampleTree: the trees of random samples that falsify's generators
run on. A generator draws the sample at the root of its tree, or else splits
it into two trees for the two generators that it's made of.

    from prelude.Test.Falsify.SampleTree import SampleTree
    import prelude.Test.Falsify.SampleTree as SampleTree

Haskell's trees are infinite. Here a tree can instead describe the rest of
itself (as what grows from a seed, say), and view works out what's at its root.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



from prelude.Hedgehog.Internal.Seed import Seed  #13 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import from_ as _from  #13 (line in Coconut source)
from prelude.Hedgehog.Internal.Seed import split as _split  #14 (line in Coconut source)


class _coconut_union_Sample(_coconut.union_base):  #17 (line in Coconut source)
    """
    data Sample = NotShrunk Word64 | Shrunk Word64
    """  #20 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NotShrunk], _coconut.typing.Type[Shrunk]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Sample]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('NotShrunk', 'Shrunk')  #17 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Sample = _coconut.class_named(_coconut_py_str('Sample'))(_coconut_union_Sample)  #17 (line in Coconut source)
class NotShrunk(_coconut_union_Sample, _coconut.NamedTuple("NotShrunk", [("sample", 'int')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('sample',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        sample: int  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sample,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sample',))  #21 (line in Coconut source)
class Shrunk(_coconut_union_Sample, _coconut.NamedTuple("Shrunk", [("sample", 'int')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('sample',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        sample: int  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sample,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sample',))  #22 (line in Coconut source)


if TYPE_CHECKING:  #17 (line in Coconut source)
    Sample: _coconut.typing.TypeAlias = NotShrunk | Shrunk  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_Sample.__union_variants__ = (NotShrunk, Shrunk)  #17 (line in Coconut source)
    _coconut_union_Sample.__union__ = _coconut_union_Sample  #17 (line in Coconut source)
    Sample = _coconut_union_Sample  #17 (line in Coconut source)

def sampleValue(s: Sample) -> int:  #25 (line in Coconut source)
    """
    sampleValue :: Sample -> Word64
    """  #28 (line in Coconut source)
    return s.sample  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampleValue)  #25 (line in Coconut source)


class _coconut_union_SampleTree(_coconut.union_base):  #32 (line in Coconut source)
    """
    data SampleTree = SampleTree Sample SampleTree SampleTree | Minimal
    -- Node is Haskell's constructor, whose name is the type's; Minimal is 0
    --  everywhere, which a tree shrinks towards. The others are trees that
    --  are worked out as far as they're looked at.
    """  #38 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Node], _coconut.typing.Type[Minimal], _coconut.typing.Type[Grown], _coconut.typing.Type[Constant], _coconut.typing.Type[Mapped]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SampleTree]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('Node', 'Minimal', 'Grown', 'Constant', 'Mapped')  #32 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SampleTree = _coconut.class_named(_coconut_py_str('SampleTree'))(_coconut_union_SampleTree)  #32 (line in Coconut source)
class Node(_coconut_union_SampleTree, _coconut.NamedTuple("Node", [("sample", 'Sample'), ("left", 'SampleTree'), ("right", 'SampleTree')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('sample', 'left', 'right')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        sample: Sample  #39 (line in Coconut source)
        left: SampleTree  #39 (line in Coconut source)
        right: SampleTree  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sample, left, right,) = _coconut.data_field_getters(3)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sample', 'left', 'right'))  #39 (line in Coconut source)
class Minimal(_coconut_union_SampleTree, _coconut.collections.namedtuple("Minimal", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class Grown(_coconut_union_SampleTree, _coconut.NamedTuple("Grown", [("seed", 'Seed')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('seed',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        seed: Seed  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seed,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seed',))  #41 (line in Coconut source)
class Constant(_coconut_union_SampleTree, _coconut.NamedTuple("Constant", [("sample", 'int')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('sample',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        sample: int  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sample,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sample',))  #42 (line in Coconut source)
class Mapped(_coconut_union_SampleTree, _coconut.NamedTuple("Mapped", [("func", '_coconut.typing.Callable[[int], int]'), ("tree", 'SampleTree')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('func', 'tree')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        func: _coconut.typing.Callable[[int], int]  #43 (line in Coconut source)
        tree: SampleTree  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, tree,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'tree'))  #43 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    SampleTree: _coconut.typing.TypeAlias = Node | Minimal | Grown | Constant | Mapped  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_SampleTree.__union_variants__ = (Node, Minimal, Grown, Constant, Mapped)  #32 (line in Coconut source)
    _coconut_union_SampleTree.__union__ = _coconut_union_SampleTree  #32 (line in Coconut source)
    SampleTree = _coconut_union_SampleTree  #32 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    Inf = _coconut.TypeAliasType("Inf", '(_coconut.typing.Tuple[Sample, SampleTree, SampleTree])')  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    Inf = _coconut_type_alias('Inf', '(_coconut.typing.Tuple[Sample, SampleTree, SampleTree])', _coconut.globals())  #46 (line in Coconut source)


_nothing_left: Inf = (Shrunk(0), Minimal(), Minimal())  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    def view(tree: SampleTree) -> Inf:  #51 (line in Coconut source)
        """
    pattern Inf :: Sample -> SampleTree -> SampleTree -> SampleTree
    -- the sample at the root of a tree, and the trees below it on the left and
    --  on the right, as if it were infinite:
    --  match def (view -> (s, l, r)) = ...
    """  #51 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #51 (line in Coconut source)
            if _coconut.isinstance(tree, Node) or _coconut.isinstance(tree, Minimal) or _coconut.isinstance(tree, Grown) or _coconut.isinstance(tree, Constant) or _coconut.isinstance(tree, Mapped):  #51 (line in Coconut source)
                pass  #51 (line in Coconut source)
            else:  #51 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #51 (line in Coconut source)
        if _coconut.isinstance(tree, Node):  #59 (line in Coconut source)
            _coconut_case_s_0 = tree.sample  #59 (line in Coconut source)
            _coconut_case_l_0 = tree.left  #59 (line in Coconut source)
            _coconut_case_r_0 = tree.right  #59 (line in Coconut source)
            return (_coconut_case_s_0, _coconut_case_l_0, _coconut_case_r_0)  #59 (line in Coconut source)
        if _coconut.isinstance(tree, Minimal):  #60 (line in Coconut source)
            return _nothing_left  #60 (line in Coconut source)
        if _coconut.isinstance(tree, Grown):  #61 (line in Coconut source)
            seed = tree.seed  #61 (line in Coconut source)
            _coconut_case_l_1, _coconut_case_r_1 = _split(seed)  #62 (line in Coconut source)
            return (NotShrunk(seed.__genWord64__()[0]), Grown(_coconut_case_l_1), Grown(_coconut_case_r_1))  #63 (line in Coconut source)
        if _coconut.isinstance(tree, Constant):  #64 (line in Coconut source)
            _coconut_case_s_1 = tree.sample  #64 (line in Coconut source)
            _coconut_case_tree_0 = tree  #64 (line in Coconut source)
            return (NotShrunk(_coconut_case_s_1), _coconut_case_tree_0, _coconut_case_tree_0)  #64 (line in Coconut source)
        if _coconut.isinstance(tree, Mapped):  #65 (line in Coconut source)
            func = tree.func  #65 (line in Coconut source)
            _coconut_case_tree_1 = tree.tree  #65 (line in Coconut source)
            _coconut_case_s_2, _coconut_case_l_2, _coconut_case_r_2 = view(_coconut_case_tree_1)  #66 (line in Coconut source)
            return (_coconut_case_s_2._replace(sample=func(_coconut_case_s_2.sample)), map(func, _coconut_case_l_2), map(func, _coconut_case_r_2))  #67 (line in Coconut source)


        # Construction:


        raise _coconut.NotImplementedError  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    @_coconut_match_params('0 tree', {"tree": 'SampleTree', "return": 'Inf'})  #51 (line in Coconut source)
    def view(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
        """
    pattern Inf :: Sample -> SampleTree -> SampleTree -> SampleTree
    -- the sample at the root of a tree, and the trees below it on the left and
    --  on the right, as if it were infinite:
    --  match def (view -> (s, l, r)) = ...
    """  #51 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Node):  #59 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Node and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, Node, 'Node', 3)  #59 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #59 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_1[0]  #59 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_1[1]  #59 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_1[2]  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                s = _coconut_match_set_name_s  #59 (line in Coconut source)
                l = _coconut_match_set_name_l  #59 (line in Coconut source)
                r = _coconut_match_set_name_r  #59 (line in Coconut source)

                return (s, l, r)  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Minimal):  #60 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Minimal and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, Minimal, 'Minimal', 0)  #60 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)

                return _nothing_left  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Grown):  #61 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Grown and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Grown, 'Grown', 1)  #61 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_seed = _coconut_match_temp_5[0]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #61 (line in Coconut source)

                l, r = _split(seed)  #62 (line in Coconut source)
                return (NotShrunk(seed.__genWord64__()[0]), Grown(l), Grown(r))  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tree" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tree")  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Constant):  #64 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_temp_6  #64 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Constant and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Constant, 'Constant', 1)  #64 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_7[0]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #64 (line in Coconut source)
                s = _coconut_match_set_name_s  #64 (line in Coconut source)

                return (NotShrunk(s), tree, tree)  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Mapped):  #65 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Mapped and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Mapped, 'Mapped', 2)  #65 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #65 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_9[0]  #65 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_9[1]  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                func = _coconut_match_set_name_func  #65 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #65 (line in Coconut source)

                s, l, r = view(tree)  #66 (line in Coconut source)
                return (s._replace(sample=func(s.sample)), map(func, l), map(func, r))  #67 (line in Coconut source)






        if _coconut_match_check_0 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def view', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




def fromPRNG(seed: Seed) -> SampleTree:  #73 (line in Coconut source)
    """
    fromPRNG :: SMGen -> SampleTree
    -- from a splittable generator
    """  #77 (line in Coconut source)
    return Grown(seed)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPRNG)  #73 (line in Coconut source)


def fromSeed(n: int) -> SampleTree:  #81 (line in Coconut source)
    """
    fromSeed :: Word64 -> SampleTree
    """  #84 (line in Coconut source)
    return Grown(_from(n))  #85 (line in Coconut source)


#: minimal :: SampleTree
#: -- generators should give their simplest value for this tree
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSeed)  #81 (line in Coconut source)


minimal: SampleTree = Minimal()  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)


def constant(n: int) -> SampleTree:  #93 (line in Coconut source)
    """
    constant :: Word64 -> SampleTree
    -- the same sample everywhere
    """  #97 (line in Coconut source)
    return Constant(n)  #98 (line in Coconut source)


# Combinators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constant)  #93 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    def map(func: _coconut.typing.Callable[[int], int], tree: SampleTree) -> SampleTree:  #104 (line in Coconut source)
        """
    map :: (Word64 -> Word64) -> SampleTree -> SampleTree
    -- a tree with func applied to every sample; func(0) has to be 0
    """  #104 (line in Coconut source)

        if _coconut.isinstance(tree, Minimal):  #110 (line in Coconut source)
            return Minimal()  #110 (line in Coconut source)
        return Mapped(func, tree)  #111 (line in Coconut source)


else:  #104 (line in Coconut source)
    @_coconut_match_params('0 func, tree', {"func": '_coconut.typing.Callable[[int], int]', "tree": 'SampleTree', "return": 'SampleTree'})  #104 (line in Coconut source)
    def map(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """
    map :: (Word64 -> Word64) -> SampleTree -> SampleTree
    -- a tree with func applied to every sample; func(0) has to be 0
    """  #104 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_1:  #110 (line in Coconut source)
            if _coconut_match_args_len == 2:  #110 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Minimal):  #110 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Minimal and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, Minimal, 'Minimal', 0)  #110 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)

                return Minimal()  #110 (line in Coconut source)

        if not _coconut_match_check_1:  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tree" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #111 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tree")  #111 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  #111 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_13  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_1 = True  #111 (line in Coconut source)
            if _coconut_match_check_1:  #111 (line in Coconut source)
                func = _coconut_match_set_name_func  #111 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #111 (line in Coconut source)

                return Mapped(func, tree)  #111 (line in Coconut source)



        if _coconut_match_check_1 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\map', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




@_coconut_tco  #114 (line in Coconut source)
def mod(m: int, tree: SampleTree) -> SampleTree:  #114 (line in Coconut source)
    """
    mod :: Word64 -> SampleTree -> SampleTree
    -- every sample mod m
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(map)((_coconut_complex_partial(_coconut.operator.mod, {1: m}, 2, ())), tree)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mod)  #114 (line in Coconut source)


__all__ = [  #122 (line in Coconut source)
    "Sample",  #123 (line in Coconut source)
    "NotShrunk",  #124 (line in Coconut source)
    "Shrunk",  #125 (line in Coconut source)
    "sampleValue",  #126 (line in Coconut source)
    "SampleTree",  #127 (line in Coconut source)
    "Node",  #128 (line in Coconut source)
    "Minimal",  #129 (line in Coconut source)
    "Inf",  #130 (line in Coconut source)
    "view",  #131 (line in Coconut source)
    "fromPRNG",  #132 (line in Coconut source)
    "fromSeed",  #133 (line in Coconut source)
    "minimal",  #134 (line in Coconut source)
    "constant",  #135 (line in Coconut source)
    "map",  #136 (line in Coconut source)
    "mod"]  #137 (line in Coconut source)
