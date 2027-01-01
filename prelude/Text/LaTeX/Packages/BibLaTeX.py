#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa077285c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Packages/BibLaTeX.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""
Text.LaTeX.Packages.BibLaTeX (the HaTeX package): references, which are in a
file for BibTeX (see prelude.Text.BibTeX).

    usepackage(["backend=biber"], biblatex) <> addbibresource("papers.bib")

With documentWithDOIReferences, a document can cite papers by their DOIs, and
the file of those that it needs is made for it:

    @do
    async def body() -> ReferenceQueryT[LaTeXT[IO], Unit]:
        await fromLaTeX("As we know from ")
        await textc(citeDOI("10.1000/182", "J Doe et al. 1950: Foo"))
        return fromLaTeX(printbibliography)

    documentWithDOIReferences(masterBibFile("library.bib"), body())
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import hashlib  #19 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.builder import Rope  #22 (line in Coconut source)
from prelude.base.classes import fmap  #23 (line in Coconut source)
from prelude.base.classes import lift  #23 (line in Coconut source)
from prelude.base.classes import asActionOf  #23 (line in Coconut source)
from prelude.base.classes import liftIO  #23 (line in Coconut source)
from prelude.base.classes import pure  #23 (line in Coconut source)
from prelude.base.do_notation import do  #24 (line in Coconut source)
from prelude.base.foldable import traverse  #25 (line in Coconut source)
from prelude.base.io import writeFile  #26 (line in Coconut source)
from prelude.base.types import Either  #27 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Left  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import Right  #27 (line in Coconut source)
from prelude.base.types import Unit  #27 (line in Coconut source)
from prelude.base.types import error  #27 (line in Coconut source)
from prelude.Control.Monad.Newtype import TransNewtype  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  #29 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #29 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import tell  #29 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #30 (line in Coconut source)
import prelude.Text.BibTeX.Format as _Format  #31 (line in Coconut source)
import prelude.Text.BibTeX.Parse as _Parse  #32 (line in Coconut source)
from prelude.Text.BibTeX.Entry import Entry  #33 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inline  #34 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import comm0  #34 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import raw  #34 (line in Coconut source)
from prelude.Text.LaTeX.Base.Commands import document  #35 (line in Coconut source)
from prelude.Text.LaTeX.Base.Commands import footnote  #35 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import FixArg  #36 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #36 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeXC  #36 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComm  #36 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXEmpty  #36 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXRaw  #36 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import joined  #36 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import liftListL  #36 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import toLaTeXC  #36 (line in Coconut source)
from prelude.Text.LaTeX.Base.Writer import LaTeXT  #47 (line in Coconut source)
from prelude.Text.LaTeX.Base.Writer import asLaTeXT  #47 (line in Coconut source)
from prelude.Text.LaTeX.Base.Writer import textell  #47 (line in Coconut source)
from prelude.Text.Parsec import parseFromFile  #48 (line in Coconut source)


#: biblatex :: PackageName
biblatex = "biblatex"  #52 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def addbibresource(path: str) -> LaTeX:  #55 (line in Coconut source)
    """
    addbibresource :: LaTeXC l => FilePath -> l
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("addbibresource", (FixArg(TeXRaw(path)),))  #59 (line in Coconut source)


#: printbibliography :: LaTeXC l => l
if not TYPE_CHECKING: _coconut_lazy_annotate_def(addbibresource)  #55 (line in Coconut source)


printbibliography = comm0("printbibliography")  #63 (line in Coconut source)


# Citing papers by their DOIs:


#: type PlainDOI = String
if TYPE_CHECKING:  #70 (line in Coconut source)
    PlainDOI = _coconut.TypeAliasType("PlainDOI", 'str')  # type: _coconut.typing.TypeAlias  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    PlainDOI = _coconut_type_alias('PlainDOI', 'str', _coconut.globals())  #70 (line in Coconut source)



class DOIReference(_coconut.NamedTuple("DOIReference", [("doi", 'str'), ("synopsis", 'LaTeX')])):  #73 (line in Coconut source)
    """
    data DOIReference = DOIReference {_referenceDOI :: PlainDOI, _referenceSynopsis :: LaTeX}
    -- two are equal if their DOIs are
    """  #77 (line in Coconut source)

    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('doi', 'synopsis')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        doi: str  #73 (line in Coconut source)
        synopsis: LaTeX  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (doi, synopsis,) = _coconut.data_field_getters(2)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #79 (line in Coconut source)
        return ((_coconut.isinstance)(other, DOIReference) and self.doi == other.doi)  #80 (line in Coconut source)


    def __hash__(self) -> int:  #83 (line in Coconut source)
        return hash(self.doi)  #83 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('doi', 'synopsis'))  #83 (line in Coconut source)

class _coconut_union_CitationFlavour(_coconut.union_base):  #86 (line in Coconut source)
    """
    data CitationFlavour = Flavour_cite | Flavour_textcite | Flavour_Textcite
    """  #89 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Flavour_cite], _coconut.typing.Type[Flavour_textcite], _coconut.typing.Type[Flavour_Textcite]], ...]]'  #86 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CitationFlavour]]'  #86 (line in Coconut source)
    else:  #86 (line in Coconut source)
        _coconut_union_variants = ('Flavour_cite', 'Flavour_textcite', 'Flavour_Textcite')  #86 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CitationFlavour = _coconut.class_named(_coconut_py_str('CitationFlavour'))(_coconut_union_CitationFlavour)  #86 (line in Coconut source)
class Flavour_cite(_coconut_union_CitationFlavour, _coconut.collections.namedtuple("Flavour_cite", ()), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ()  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)

class Flavour_textcite(_coconut_union_CitationFlavour, _coconut.collections.namedtuple("Flavour_textcite", ()), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ()  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

class Flavour_Textcite(_coconut_union_CitationFlavour, _coconut.collections.namedtuple("Flavour_Textcite", ()), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ()  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)



#: What a reference is replaced by
if TYPE_CHECKING:  #86 (line in Coconut source)
    CitationFlavour: _coconut.typing.TypeAlias = Flavour_cite | Flavour_textcite | Flavour_Textcite  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    _coconut_union_CitationFlavour.__union_variants__ = (Flavour_cite, Flavour_textcite, Flavour_Textcite)  #86 (line in Coconut source)
    _coconut_union_CitationFlavour.__union__ = _coconut_union_CitationFlavour  #86 (line in Coconut source)
    CitationFlavour = _coconut_union_CitationFlavour  #86 (line in Coconut source)

if TYPE_CHECKING:  #96 (line in Coconut source)
    _Citing = _coconut.TypeAliasType("_Citing", '_coconut.typing.Callable[[DOIReference, CitationFlavour], LaTeXT[T.Any, Unit]]')  # type: _coconut.typing.TypeAlias  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    _Citing = _coconut_type_alias('_Citing', '_coconut.typing.Callable[[DOIReference, CitationFlavour], LaTeXT[T.Any, Unit]]', _coconut.globals())  #96 (line in Coconut source)



class _Part(_coconut.NamedTuple("_Part", [("references", '_coconut.typing.Sequence[DOIReference]'), ("written", '_coconut.typing.Callable[[_Citing], LaTeXT[T.Any, Unit]]')])):  #99 (line in Coconut source)
    """Part of a document, which is written once it's known what's cited where."""  #100 (line in Coconut source)


    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('references', 'written')  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        references: _coconut.typing.Sequence[DOIReference]  #99 (line in Coconut source)
        written: _coconut.typing.Callable[[_Citing], LaTeXT[T.Any, Unit]]  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (references, written,) = _coconut.data_field_getters(2)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('references', 'written'))  #99 (line in Coconut source)

class _Parts(Rope):  #103 (line in Coconut source)
    """A document, in parts."""  #104 (line in Coconut source)
    _empty = _Part((), const(textell(TeXEmpty())))  #105 (line in Coconut source)


if TYPE_CHECKING:  #108 (line in Coconut source)
    def _parts_of(w: T.Any) -> _coconut.typing.Sequence[_Part]:  #108 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_Parts, _coconut.typing.cast(_Parts, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.is_instance(w, _coconut_case_instance_0):  #110 (line in Coconut source)
            _coconut_case_w_0 = w  #110 (line in Coconut source)
            return list(_coconut_case_w_0.chunks())  #110 (line in Coconut source)
        return []  #111 (line in Coconut source)


else:  #108 (line in Coconut source)
    @_coconut_match_params('0 w', {"w": 'T.Any', "return": '_coconut.typing.Sequence[_Part]'})  #108 (line in Coconut source)
    def _parts_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #108 (line in Coconut source)
        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #110 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, _Parts):  #110 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_0  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                w = _coconut_match_set_name_w  #110 (line in Coconut source)

                return list(w.chunks())  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)

                return []  #111 (line in Coconut source)



        if _coconut_match_check_0 is False:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts_of', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)




@_coconut_tco  #114 (line in Coconut source)
def _all_of(parts: _coconut.typing.Sequence[_Part], citing: _Citing) -> LaTeXT[T.Any, Unit]:  #114 (line in Coconut source)
    return _coconut_tail_call_of(asLaTeXT(traverse(_coconut.operator.methodcaller("written", citing), parts)).__fmap__)(const(()))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #114 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #119 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #119 (line in Coconut source)
if TYPE_CHECKING:  #119 (line in Coconut source)
    class _coconut_data_fields_ReferenceQueryT(_coconut.typing.Tuple['WriterT[_Parts, _coconut_typevar_M_0, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #119 (line in Coconut source)
        __match_args__ = ('runReferenceQueryT',)  #119 (line in Coconut source)
        def __new__(cls,  #119 (line in Coconut source)
            runReferenceQueryT: 'WriterT[_Parts, _coconut_typevar_M_0, _coconut_typevar_A_0]'):  #120 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #119 (line in Coconut source)
        @_coconut.property  #119 (line in Coconut source)
        def runReferenceQueryT(self) -> 'WriterT[_Parts, _coconut_typevar_M_0, _coconut_typevar_A_0]':  #119 (line in Coconut source)
            raise _coconut.NotImplementedError()  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    class _coconut_data_fields_ReferenceQueryT(_coconut.NamedTuple("ReferenceQueryT", [("runReferenceQueryT", 'WriterT[_Parts, _coconut_typevar_M_0, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #119 (line in Coconut source)
        __slots__ = ()  #119 (line in Coconut source)
class ReferenceQueryT(_coconut_data_fields_ReferenceQueryT[_coconut_typevar_M_0, _coconut_typevar_A_0],  #119 (line in Coconut source)
    LaTeXC, TransNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #121 (line in Coconut source)
    """
    newtype ReferenceQueryT r m a = ReferenceQueryT {runReferenceQueryT :: m ([r], a, (r -> CitationFlavour -> m ()) -> m ())}
    -- an action that writes a document with citations, in the monad m, which is a
    --  LaTeXT: a MonadTrans, MonadIO, and LaTeXC
    """  #126 (line in Coconut source)

    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('runReferenceQueryT',)  #119 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #119 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #119 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        runReferenceQueryT: WriterT[_Parts, _coconut_typevar_M_0, _coconut_typevar_A_0]  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runReferenceQueryT,) = _coconut.data_field_getters(1)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #119 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #119 (line in Coconut source)
        __iter_getitem__ = None  #119 (line in Coconut source)

    @staticmethod  #128 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def __fromLaTeX__(l: LaTeX) -> ReferenceQueryT[T.Any, Unit]:  #129 (line in Coconut source)
        return _coconut_tail_call_of(_wrote)(  #129 (line in Coconut source)
            _Part((), const(textell(l))))  #130 (line in Coconut source)


    @staticmethod  #133 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def __fromString__(s: str) -> ReferenceQueryT[T.Any, Unit]:  #134 (line in Coconut source)
        return _coconut_tail_call_of(ReferenceQueryT.__fromLaTeX__)(toLaTeXC(s))  #135 (line in Coconut source)


    @staticmethod  #137 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def __liftListL__(  #138 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut.typing.Sequence[LaTeX]], LaTeX],  #139 (line in Coconut source)
        ls: _coconut.typing.Sequence[T.Any]  #140 (line in Coconut source)
        ) -> ReferenceQueryT[T.Any, Unit]:  #141 (line in Coconut source)
        return _coconut_tail_call_of(traverse(_parts, ls).__bind__)(  #141 (line in Coconut source)
            lambda pieces: _wrote(  #142 (line in Coconut source)
                _Part(  #143 (line in Coconut source)
                    [r for parts in pieces for part in parts for r in part.references],  #144 (line in Coconut source)
                    lambda citing: liftListL(func, map(_coconut_complex_partial(_all_of, {1: citing}, 2, ()), pieces)))))  #145 (line in Coconut source)


    @_coconut_tco  #150 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> ReferenceQueryT[_coconut_typevar_M_0, T.Any]:  #150 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(const(_as_query(other)))  #151 (line in Coconut source)


    @staticmethod  #153 (line in Coconut source)
    def __mempty__() -> ReferenceQueryT[T.Any, Unit]:  #154 (line in Coconut source)
        return _null  #154 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runReferenceQueryT',))  #154 (line in Coconut source)

def _wrote(part: _Part) -> ReferenceQueryT[T.Any, Unit]:  #157 (line in Coconut source)
    return ReferenceQueryT(  #157 (line in Coconut source)
        tell(_Parts(part)))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrote)  #157 (line in Coconut source)


_null: ReferenceQueryT[T.Any, Unit] = ReferenceQueryT(  #162 (line in Coconut source)
    WriterT(pure(((), _Parts(_Parts._empty)))))  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _as_query(m: T.Any) -> ReferenceQueryT[T.Any, T.Any]:  #167 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(T.cast(T.Any, toLaTeXC(m)), _null)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_query)  #167 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _parts(m: T.Any) -> ReferenceQueryT[T.Any, _coconut.typing.Sequence[_Part]]:  #172 (line in Coconut source)
    """What an action would have written."""  #173 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(  #174 (line in Coconut source)
        lift(fmap(_coconut_base_compose(_coconut.operator.itemgetter((1)), (_parts_of, 0, False)), runWriterT(_as_query(m).runReferenceQueryT))),  #175 (line in Coconut source)
        _null)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #172 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def citeDOI(doi: str, synopsis: Inline) -> ReferenceQueryT[T.Any, Unit]:  #180 (line in Coconut source)
    """
    citeDOI :: PlainDOI -> String -> ReferenceQueryT DOIReference m ()
    -- the second is for if the paper isn't found, such as "J Doe et al. 1950: Investigation of Foo"
    """  #184 (line in Coconut source)
    _coconut_where_ref_0 = DOIReference(doi, toLaTeXC(synopsis))  #186 (line in Coconut source)


    return _coconut_tail_call_of(_wrote)(_Part([_coconut_where_ref_0,], lambda citing: citing(_coconut_where_ref_0, Flavour_cite())))  #185 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(citeDOI)  #180 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _flavored(  #189 (line in Coconut source)
    flavour: CitationFlavour,  #190 (line in Coconut source)
    m: ReferenceQueryT[T.Any, Unit]  #191 (line in Coconut source)
    ) -> ReferenceQueryT[T.Any, Unit]:  #192 (line in Coconut source)
    return _coconut_tail_call_of(_parts(m).__bind__)(  #192 (line in Coconut source)
        lambda parts: _wrote(  #193 (line in Coconut source)
            _Part(  #194 (line in Coconut source)
                [r for part in parts for r in part.references],  #195 (line in Coconut source)
                lambda citing: _all_of(parts, lambda ref, _: citing(ref, flavour)))))  #196 (line in Coconut source)


#: textc :: ReferenceQueryT DOIReference m () -> ReferenceQueryT DOIReference m ()
#: -- for a citation that's part of a sentence: \textcite
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flavored)  #189 (line in Coconut source)


textc = _coconut_partial(_flavored, Flavour_textcite())  #204 (line in Coconut source)

#: textC :: ReferenceQueryT DOIReference m () -> ReferenceQueryT DOIReference m ()
#: -- one that starts a sentence: \Textcite
textC = _coconut_partial(_flavored, Flavour_Textcite())  #208 (line in Coconut source)


@do  #211 (line in Coconut source)
@_coconut_lazy_annotated  #212 (line in Coconut source)
async def applyDOIReferenceResolves(  #212 (line in Coconut source)
    resolver: _coconut.typing.Callable[[DOIReference], T.Any],  #213 (line in Coconut source)
    content: ReferenceQueryT[T.Any, Unit]  #214 (line in Coconut source)
    ) -> LaTeXT[T.Any, (_coconut.typing.Tuple[T.Dict[DOIReference, Entry], LaTeXT[T.Any, Unit]])]:  #215 (line in Coconut source)
    """
    applyDOIReferenceResolves :: (MonadIO m, LaTeXC (m ())) => (DOIReference -> m (Maybe BibTeX.T)) ->
        ReferenceQueryT DOIReference m () -> m (Map DOIReference BibTeX.T, m ())
    -- the references that the resolver finds, and the document with its citations
    """  #220 (line in Coconut source)
    _, written = await asLaTeXT(runWriterT(_as_query(content).runReferenceQueryT))  #221 (line in Coconut source)
    parts = _parts_of(written)  #222 (line in Coconut source)
    references = list({r: None for part in parts for r in part.references})  #223 (line in Coconut source)
    resolved = await asLaTeXT(traverse(resolver, references))  #224 (line in Coconut source)
    found = {r: mx.x for r, mx in zip(references, resolved) if (isinstance)(mx, Just)}  #225 (line in Coconut source)
    return pure((found, _all_of(parts, _coconut_partial(_cited, found))))  #226 (line in Coconut source)



@_coconut_tco  #229 (line in Coconut source)
def _cited(  #229 (line in Coconut source)
    found: T.Dict[DOIReference, Entry],  #230 (line in Coconut source)
    ref: DOIReference,  #231 (line in Coconut source)
    flavour: CitationFlavour  #232 (line in Coconut source)
    ) -> LaTeXT[T.Any, Unit]:  #233 (line in Coconut source)
    return _coconut_tail_call_of(textell)(  #233 (line in Coconut source)
        TeXComm(  #234 (line in Coconut source)
            type(flavour).__name__.removeprefix("Flavour_"),  #235 (line in Coconut source)
            (FixArg(raw(found[ref].identifier)),)  #236 (line in Coconut source)
        ) if ref in found else footnote(  #237 (line in Coconut source)
            joined([ref.synopsis, TeXRaw(". DOI:"), toLaTeXC(ref.doi)])))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cited)  #229 (line in Coconut source)


@do  #243 (line in Coconut source)
@_coconut_lazy_annotated  #244 (line in Coconut source)
async def documentWithDOIReferences(  #244 (line in Coconut source)
    resolver: _coconut.typing.Callable[[DOIReference], T.Any],  #245 (line in Coconut source)
    content: ReferenceQueryT[T.Any, Unit]  #246 (line in Coconut source)
    ) -> LaTeXT[T.Any, Unit]:  #247 (line in Coconut source)
    """
    documentWithDOIReferences :: (MonadIO m, LaTeXC (m ())) => (DOIReference -> m (Maybe BibTeX.T)) ->
        ReferenceQueryT DOIReference m () -> m ()
    -- a whole document, whose references are looked up with the resolver, and written
    --  to a file whose name is their hash
    """  #253 (line in Coconut source)
    found, body = await applyDOIReferenceResolves(resolver, content)  #254 (line in Coconut source)
    entries = "".join(  #255 (line in Coconut source)
        [_Format.entry(found[r]) + "\n" for r in sorted(found, key=((lambda _coconut_obj: _coconut_obj.doi) if TYPE_CHECKING else _coconut.operator.attrgetter("doi")))])  #256 (line in Coconut source)
    name = hashlib.sha256(entries.encode("utf-8")).hexdigest()[:16] + ".bib"  #258 (line in Coconut source)
    await liftIO(writeFile(name, entries))  #259 (line in Coconut source)
    await addbibresource(name)  #260 (line in Coconut source)
    return document(body)  #261 (line in Coconut source)



if TYPE_CHECKING:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    def _with_doi(doi: str, parsed: Either[T.Any, _coconut.typing.Sequence[Entry]]) -> Maybe[Entry]:  #264 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #264 (line in Coconut source)
            if _coconut.isinstance(parsed, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(parsed, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #264 (line in Coconut source)
                pass  #264 (line in Coconut source)
            else:  #264 (line in Coconut source)
                _coconut.match_must_be_total(parsed)  #264 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        if _coconut.isinstance(parsed, Right):  #266 (line in Coconut source)
            entries = _coconut.data_fields_tuple(_coconut.fields_of(Right)(parsed))[0]  #266 (line in Coconut source)
            return listToMaybe([  #266 (line in Coconut source)
                entry for entry in entries  #267 (line in Coconut source)
                if ("doi", doi.lower()) in [  #268 (line in Coconut source)
                    (name, value.lower()) for name, value in entry.fields]])  #269 (line in Coconut source)
        if _coconut.isinstance(parsed, Left):  #272 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(parsed))[0]  #272 (line in Coconut source)
            return error(str(err))  #272 (line in Coconut source)


        raise _coconut.NotImplementedError  #264 (line in Coconut source)
else:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    @_coconut_match_params('2 doi, parsed', {"doi": 'str', "parsed": 'Either[T.Any, _coconut.typing.Sequence[Entry]]', "return": 'Maybe[Entry]'})  #264 (line in Coconut source)
    def _with_doi(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #264 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #264 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #264 (line in Coconut source)
        if not _coconut_match_check_1:  #266 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("doi" not in _coconut_match_kwargs):  #266 (line in Coconut source)
                _coconut_match_set_name_doi = _coconut_match_args[0]  #266 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #266 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #266 (line in Coconut source)
                        _coconut_match_set_name_entries = _coconut_match_temp_2[0]  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_1 = True  #266 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #266 (line in Coconut source)
                        _coconut_match_check_1 = None  #266 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Right, 'Right', 1, ())  #266 (line in Coconut source)
            if _coconut_match_check_1:  #266 (line in Coconut source)
                doi = _coconut_match_set_name_doi  #266 (line in Coconut source)
                entries = _coconut_match_set_name_entries  #266 (line in Coconut source)

                return _coconut_tail_call_of(listToMaybe)([  #266 (line in Coconut source)
                    entry for entry in entries  #267 (line in Coconut source)
                    if ("doi", doi.lower()) in [  #268 (line in Coconut source)
                        (name, value.lower()) for name, value in entry.fields]])  #269 (line in Coconut source)

        if not _coconut_match_check_1:  #272 (line in Coconut source)
            if _coconut_match_args_len == 2:  #272 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #272 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #272 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_4[0]  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_1 = True  #272 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #272 (line in Coconut source)
                        _coconut_match_check_1 = None  #272 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Left, 'Left', 1, ())  #272 (line in Coconut source)
            if _coconut_match_check_1:  #272 (line in Coconut source)
                err = _coconut_match_set_name_err  #272 (line in Coconut source)

                return _coconut_tail_call_of(error)(str(err))  #272 (line in Coconut source)



        if not _coconut_match_check_1:  #264 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_doi', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #264 (line in Coconut source)




def masterBibFile(path: str) -> (_coconut.typing.Callable[[DOIReference], T.Any]):  #275 (line in Coconut source)
    """
    masterBibFile :: MonadIO m => FilePath -> (DOIReference -> m (Maybe BibTeX.T))
    -- a resolver that looks for the doi fields of a file's references
    """  #279 (line in Coconut source)
    return lambda ref: liftIO(parseFromFile(_Parse.file, path).__fmap__(_coconut_partial(_with_doi, ref.doi)))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(masterBibFile)  #275 (line in Coconut source)


__all__ = [  #283 (line in Coconut source)
    "addbibresource",  #284 (line in Coconut source)
    "applyDOIReferenceResolves",  #285 (line in Coconut source)
    "biblatex",  #286 (line in Coconut source)
    "CitationFlavour",  #287 (line in Coconut source)
    "citeDOI",  #288 (line in Coconut source)
    "documentWithDOIReferences",  #289 (line in Coconut source)
    "DOIReference",  #290 (line in Coconut source)
    "Flavour_cite",  #291 (line in Coconut source)
    "Flavour_Textcite",  #292 (line in Coconut source)
    "Flavour_textcite",  #293 (line in Coconut source)
    "masterBibFile",  #294 (line in Coconut source)
    "PlainDOI",  #295 (line in Coconut source)
    "printbibliography",  #296 (line in Coconut source)
    "ReferenceQueryT",  #297 (line in Coconut source)
    "textC",  #298 (line in Coconut source)
    "textc"]  #299 (line in Coconut source)
