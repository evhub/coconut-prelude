#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4b62eeaf

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../../../../prelude-source/Data/GraphViz/Attributes/Colors/Brewer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Attributes.Colors.Brewer: the colors of ColorBrewer's palettes,
which have numbers from 1.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.base.deriving import Ord  #6 (line in Coconut source)
from prelude.base.deriving import Read  #6 (line in Coconut source)
from prelude.base.deriving import deriving  #6 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Accent  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Blues  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Brbg  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import BrewerName  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import BScheme  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Bugn  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Bupu  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Dark2  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Gnbu  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Greens  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Greys  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Oranges  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Orrd  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Paired  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Pastel1  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Pastel2  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Piyg  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Prgn  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Pubu  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Pubugn  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Puor  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Purd  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Purples  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Rdbu  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Rdgy  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Rdpu  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Rdylbu  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Rdylgn  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Reds  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Set1  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Set2  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Set3  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Spectral  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Ylgn  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Ylgnbu  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Ylorbr  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Ylorrd  # NOQA (re-exported)  #7 (line in Coconut source)


@deriving(Ord, Read)  #48 (line in Coconut source)
class BC(_coconut.NamedTuple("BC", [("scheme", 'BScheme'), ("number", 'int')])):  #49 (line in Coconut source)
    """
    data BrewerColor = BC BrewerScheme Word8
    -- a color of a palette, starting at 1
    """  #53 (line in Coconut source)


    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('scheme', 'number')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        scheme: BScheme  #49 (line in Coconut source)
        number: int  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (scheme, number,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('scheme', 'number'))  #49 (line in Coconut source)

__all__ = [  #56 (line in Coconut source)
    "Accent",  #57 (line in Coconut source)
    "Blues",  #58 (line in Coconut source)
    "Brbg",  #59 (line in Coconut source)
    "BrewerName",  #60 (line in Coconut source)
    "BScheme",  #61 (line in Coconut source)
    "Bugn",  #62 (line in Coconut source)
    "Bupu",  #63 (line in Coconut source)
    "Dark2",  #64 (line in Coconut source)
    "Gnbu",  #65 (line in Coconut source)
    "Greens",  #66 (line in Coconut source)
    "Greys",  #67 (line in Coconut source)
    "Oranges",  #68 (line in Coconut source)
    "Orrd",  #69 (line in Coconut source)
    "Paired",  #70 (line in Coconut source)
    "Pastel1",  #71 (line in Coconut source)
    "Pastel2",  #72 (line in Coconut source)
    "Piyg",  #73 (line in Coconut source)
    "Prgn",  #74 (line in Coconut source)
    "Pubu",  #75 (line in Coconut source)
    "Pubugn",  #76 (line in Coconut source)
    "Puor",  #77 (line in Coconut source)
    "Purd",  #78 (line in Coconut source)
    "Purples",  #79 (line in Coconut source)
    "Rdbu",  #80 (line in Coconut source)
    "Rdgy",  #81 (line in Coconut source)
    "Rdpu",  #82 (line in Coconut source)
    "Rdylbu",  #83 (line in Coconut source)
    "Rdylgn",  #84 (line in Coconut source)
    "Reds",  #85 (line in Coconut source)
    "Set1",  #86 (line in Coconut source)
    "Set2",  #87 (line in Coconut source)
    "Set3",  #88 (line in Coconut source)
    "Spectral",  #89 (line in Coconut source)
    "Ylgn",  #90 (line in Coconut source)
    "Ylgnbu",  #91 (line in Coconut source)
    "Ylorbr",  #92 (line in Coconut source)
    "Ylorrd",  #93 (line in Coconut source)
    "BC"]  #94 (line in Coconut source)
